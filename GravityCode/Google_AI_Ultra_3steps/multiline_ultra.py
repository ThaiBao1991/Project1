#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Plan A：30GB + Gmail Add On → 30GB + AI Ultra → AI Ultra。

只构造 Billing 9.1.0 结算参数并拉起 Play 收银台，不自动点击购买。
"""

import argparse
import json
import sys
import threading
import time
from pathlib import Path

STAGE_INITIAL = "initial"
STAGE_ADD_ULTRA = "add-ultra"
STAGE_STRIP_BASE = "strip-base"
STAGE_AUTO = "auto"
STAGE_INSPECT = "inspect"

BASE_SKU = "g1.30gb"
GMAIL_SKU = "g1.workspace_addon"
ULTRA_SKU = "g1.ai.pro"
WITHOUT_PRORATION = 3
DEFAULT_STATE_PATH = "multiline-ultra-report/plan-a-state.json"
DEFAULT_BILLING_MODULE = "/data/local/tmp/module_910.apk"
DEFAULT_BILLING_MODULE_SOURCE = str(
    Path(__file__).resolve().parent / "modules" / "module_910.apk"
)


class OfferSelectionError(ValueError):
    """没有满足当前阶段条件的 Offer。"""


class StateError(RuntimeError):
    """订单状态或设备流程不满足继续执行的条件。"""


class UserAborted(RuntimeError):
    """用户没有确认收银台结果。"""


def _micros(value):
    try:
        return int(str(value))
    except (TypeError, ValueError):
        return None


def select_regular_offer(offers, product_id):
    """选择单阶段普通付费月付 Offer。"""
    for row in offers:
        if row.get("product") != product_id or not row.get("token"):
            continue
        phases = row.get("phases")
        if not isinstance(phases, list) or len(phases) != 1:
            continue
        recurring = phases[0]
        if recurring.get("period") == "P1M" and (_micros(recurring.get("micros")) or 0) > 0:
            return row
    raise OfferSelectionError("%s 没有单阶段普通付费 P1M Offer" % product_id)


class StateStore:
    """保存连续换购所需的最新 purchaseToken 和各商品 Offer token。"""

    VERSION = 1

    def __init__(self, path):
        self.path = Path(path)

    @staticmethod
    def empty():
        return {
            "version": StateStore.VERSION,
            "latest_token": "",
            "products": [],
            "offer_tokens": {},
            "last_stage": "",
            "history": [],
        }

    def load(self):
        if not self.path.exists():
            return self.empty()
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise StateError("无法读取订单状态：%s" % exc) from exc
        valid = (
            isinstance(data, dict)
            and data.get("version") == self.VERSION
            and isinstance(data.get("latest_token"), str)
            and isinstance(data.get("products"), list)
            and isinstance(data.get("offer_tokens"), dict)
            and isinstance(data.get("last_stage"), str)
            and isinstance(data.get("history"), list)
        )
        if not valid:
            raise StateError("订单状态格式异常；请备份状态文件后从 initial 重新执行")
        return data

    def save(self, state):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.path.with_suffix(self.path.suffix + ".tmp")
        temporary.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
        temporary.replace(self.path)

    def record(self, purchase, offer_tokens, stage):
        token = purchase.get("purchaseToken") if purchase else ""
        if not token:
            raise StateError("缺少最新 purchaseToken，停止后续阶段")
        state = self.load()
        state["latest_token"] = token
        state["products"] = list(purchase.get("products") or [])
        merged = dict(state.get("offer_tokens") or {})
        merged.update({key: value for key, value in offer_tokens.items() if value})
        state["offer_tokens"] = merged
        state["last_stage"] = stage
        state["history"].append({
            "stage": stage,
            "purchaseToken": token,
            "products": state["products"],
            "purchaseTime": purchase.get("purchaseTime", 0),
        })
        state["history"] = state["history"][-20:]
        self.save(state)
        return state


def build_launch_message(stage, offers, state):
    """生成固定 Plan A 阶段的 Frida launch 消息。"""
    saved_tokens = state.get("offer_tokens") or {}
    old_token = "" if stage == STAGE_INITIAL else state.get("latest_token") or ""
    if stage != STAGE_INITIAL and not old_token:
        raise StateError("没有上一阶段的 purchaseToken；请先完成前一阶段")

    if stage == STAGE_INITIAL:
        items = [
            {"product": BASE_SKU, "offerToken": select_regular_offer(offers, BASE_SKU)["token"], "keep": False},
            {"product": GMAIL_SKU, "offerToken": select_regular_offer(offers, GMAIL_SKU)["token"], "keep": False},
        ]
    elif stage == STAGE_ADD_ULTRA:
        base_token = saved_tokens.get(BASE_SKU)
        if not base_token:
            raise StateError("缺少 30GB 原始 Offer token；请从 initial 重新执行")
        items = [
            {"product": BASE_SKU, "offerToken": base_token, "keep": True},
            {
                "product": ULTRA_SKU,
                "offerToken": select_regular_offer(offers, ULTRA_SKU)["token"],
                "keep": False,
                "replaceFrom": GMAIL_SKU,
                "replacementMode": WITHOUT_PRORATION,
            },
        ]
    elif stage == STAGE_STRIP_BASE:
        ultra_token = saved_tokens.get(ULTRA_SKU)
        if not ultra_token:
            raise StateError("缺少 Ultra 原始 Offer token；请从 add-ultra 重新执行")
        # Ultra 已在订阅里，不能再「买」一次；用 KEEP_EXISTING 只保留 Ultra，其余项被移除
        items = [{"product": ULTRA_SKU, "offerToken": ultra_token, "keep": True}]
    else:
        raise ValueError("不支持的下单阶段：%s" % stage)

    message = {
        "action": "launch",
        "stage": stage,
        "oldToken": old_token,
        "items": items,
        "expectedProducts": [row["product"] for row in items],
    }
    return message


FRIDA_JS = r'''// Plan A：Billing 9.1.0 Item 级替换，不自动确认购买。
var dexLoader = null, ctxRef = null, clientRef = null;
var pdMap = {}, replacementParamsClass = null, billingReady = false, pending = [];
var KEEP_EXISTING = 6;
function L(value) { Java.classFactory.loader = value; }
function S(value) { send(value); }

function getActivity() {
  L(null);
  try {
    var AT = Java.use("android.app.ActivityThread");
    var Activity = Java.use("android.app.Activity");
    var activities = AT.currentActivityThread().mActivities.value;
    var iterator = activities.values().iterator();
    while (iterator.hasNext()) {
      var record = iterator.next();
      var field = record.getClass().getDeclaredField("activity");
      field.setAccessible(true);
      var activity = Java.cast(field.get(record), Activity);
      if (!activity.isFinishing() && !activity.isDestroyed()) return activity;
    }
  } catch (e) { S({ev: "error", where: "getActivity", message: String(e)}); }
  return null;
}

function queryProducts(products) {
  L(dexLoader);
  var Product = Java.use("com.android.billingclient.api.QueryProductDetailsParams$Product");
  var Params = Java.use("com.android.billingclient.api.QueryProductDetailsParams");
  var Listener = Java.use("com.android.billingclient.api.ProductDetailsResponseListener");
  var callback = Java.registerClass({
    name: "pa.Q" + Date.now(), implements: [Listener], methods: {
      onProductDetailsResponse: function(result, detailsOrResult, maybeList) {
        try {
          L(dexLoader);
          var list = maybeList || (detailsOrResult && detailsOrResult.getProductDetailsList
            ? detailsOrResult.getProductDetailsList() : detailsOrResult);
          var code = result.getResponseCode();
          if (code !== 0) {
            S({ev: "error", where: "queryProducts", code: code,
               message: String(result.getDebugMessage() || "")});
            return;
          }
          var PD = Java.use("com.android.billingclient.api.ProductDetails");
          var Offer = Java.use("com.android.billingclient.api.ProductDetails$SubscriptionOfferDetails");
          var Phase = Java.use("com.android.billingclient.api.ProductDetails$PricingPhase");
          var rows = [];
          pdMap = {};
          for (var i = 0; list && i < list.size(); i++) {
            var pd = Java.cast(list.get(i), PD);
            var productId = String(pd.getProductId());
            pdMap[productId] = pd;
            var offers = pd.getSubscriptionOfferDetails();
            if (!offers) continue;
            for (var j = 0; j < offers.size(); j++) {
              var offer = Java.cast(offers.get(j), Offer);
              var phaseList = offer.getPricingPhases().getPricingPhaseList();
              var phases = [];
              for (var k = 0; k < phaseList.size(); k++) {
                var phase = Java.cast(phaseList.get(k), Phase);
                phases.push({
                  micros: String(phase.getPriceAmountMicros()),
                  period: String(phase.getBillingPeriod()),
                  cycles: phase.getBillingCycleCount(),
                  formatted: String(phase.getFormattedPrice())
                });
              }
              rows.push({
                product: productId,
                id: String(offer.getOfferId()),
                token: String(offer.getOfferToken()),
                title: String(pd.getTitle()),
                phases: phases
              });
            }
          }
          S({ev: "offers", rows: rows});
        } catch (e) { S({ev: "error", where: "onProductDetails", message: String(e)}); }
      }
    }
  });
  var requested = Java.use("java.util.ArrayList").$new();
  for (var i = 0; i < products.length; i++) {
    requested.add(Product.newBuilder().setProductId(products[i]).setProductType("subs").build());
  }
  clientRef.queryProductDetailsAsync(Params.newBuilder().setProductList(requested).build(), callback.$new());
}

function launch(message) {
  S({ev: "launch_stage", detail: "begin"});
  L(dexLoader);
  if (!replacementParamsClass) throw new Error("Plan A 需要 Billing 9.1.0 Item 级替换 API");
  var PDP = Java.use("com.android.billingclient.api.BillingFlowParams$ProductDetailsParams");
  var BFP = Java.use("com.android.billingclient.api.BillingFlowParams");
  var list = Java.use("java.util.ArrayList").$new();
  for (var i = 0; i < message.items.length; i++) {
    var item = message.items[i];
    var pd = pdMap[item.product];
    if (!pd) throw new Error("ProductDetails 未加载：" + item.product);
    var builder = PDP.newBuilder().setProductDetails(pd);
    if (item.keep) {
      var kept = replacementParamsClass.newBuilder()
        .setOldProductId(item.product).setReplacementMode(KEEP_EXISTING).build();
      builder = builder.setSubscriptionProductReplacementParams(kept);
    } else {
      if (!item.offerToken) throw new Error("缺少 offerToken：" + item.product);
      builder = builder.setOfferToken(item.offerToken);
      if (item.replaceFrom) {
        var replacement = replacementParamsClass.newBuilder()
          .setOldProductId(item.replaceFrom).setReplacementMode(item.replacementMode).build();
        builder = builder.setSubscriptionProductReplacementParams(replacement);
      }
    }
    list.add(builder.build());
  }
  var flow = BFP.newBuilder().setProductDetailsParamsList(list);
  if (message.oldToken) {
    var SUP = Java.use("com.android.billingclient.api.BillingFlowParams$SubscriptionUpdateParams");
    var update = SUP.newBuilder().setOldPurchaseToken(message.oldToken);
    if (message.replacementMode) update = update.setSubscriptionReplacementMode(message.replacementMode);
    flow = flow.setSubscriptionUpdateParams(update.build());
  }
  S({ev: "launch_stage", detail: "params_built", items: message.items.length});
  var params = flow.build();
  var activity = getActivity();
  if (!activity) { S({ev: "error", where: "launch", message: "没有可用 Activity"}); return; }
  L(null);
  var Handler = Java.use("android.os.Handler"), Looper = Java.use("android.os.Looper");
  var Runnable = Java.use("java.lang.Runnable");
  var runner = Java.registerClass({
    name: "pa.R" + Date.now(), implements: [Runnable], methods: {
      run: function() {
        try {
          L(dexLoader);
          var Activity = Java.use("android.app.Activity");
          var result = clientRef.launchBillingFlow(Java.cast(activity, Activity), params);
          S({ev: "launched", stage: message.stage, code: result.getResponseCode(),
             message: String(result.getDebugMessage() || "")});
        } catch (e) { S({ev: "error", where: "launchBillingFlow", message: String(e)}); }
      }
    }
  });
  Handler.$new(Looper.getMainLooper()).post(runner.$new());
}

function queryPurchases() {
  L(dexLoader);
  var Params = Java.use("com.android.billingclient.api.QueryPurchasesParams");
  var Listener = Java.use("com.android.billingclient.api.PurchasesResponseListener");
  var callback = Java.registerClass({
    name: "pa.P" + Date.now(), implements: [Listener], methods: {
      onQueryPurchasesResponse: function(result, list) {
        try {
          var rows = [];
          var Purchase = Java.use("com.android.billingclient.api.Purchase");
          for (var i = 0; list && i < list.size(); i++) {
            var purchase = Java.cast(list.get(i), Purchase);
            var source = purchase.getProducts(), products = [];
            for (var j = 0; j < source.size(); j++) products.push(String(source.get(j)));
            var orderId = "";
            try { orderId = String(purchase.getOrderId() || ""); } catch (_) {}
            rows.push({
              products: products,
              purchaseToken: String(purchase.getPurchaseToken()),
              purchaseTime: Number(String(purchase.getPurchaseTime())),
              purchaseState: purchase.getPurchaseState(),
              acknowledged: purchase.isAcknowledged(),
              orderId: orderId
            });
          }
          S({ev: "purchases", code: result.getResponseCode(), rows: rows});
        } catch (e) { S({ev: "error", where: "queryPurchases", message: String(e)}); }
      }
    }
  });
  clientRef.queryPurchasesAsync(Params.newBuilder().setProductType("subs").build(), callback.$new());
}

function handle(message) {
  try {
    if (message.action === "query") queryProducts(message.products || []);
    else if (message.action === "launch") launch(message);
    else if (message.action === "verify") queryPurchases();
  } catch (e) { S({ev: "error", where: String(message.action || "command"), message: String(e)}); }
}

function commandHandler(message) {
  if (!billingReady) pending.push(message);
  else handle(message);
  recv("command", commandHandler);
}
recv("command", commandHandler);

function boot() {
  Java.perform(function() {
    try {
      L(null);
      ctxRef = Java.use("android.app.ActivityThread").currentApplication().getApplicationContext();
      var Dex = Java.use("dalvik.system.DexClassLoader");
      dexLoader = Dex.$new("/data/local/tmp/module_910.apk",
        ctxRef.getCodeCacheDir().getAbsolutePath(), null, ctxRef.getClassLoader());
      L(dexLoader);
      var BillingClient = Java.use("com.android.billingclient.api.BillingClient");
      var PurchaseListener = Java.use("com.android.billingclient.api.PurchasesUpdatedListener");
      var listener = Java.registerClass({
        name: "pa.L" + Date.now(), implements: [PurchaseListener], methods: {
          onPurchasesUpdated: function(result, purchases) {
            S({ev: "purchase_cb", code: result.getResponseCode(),
               message: String(result.getDebugMessage() || "")});
          }
        }
      });
      var builder = BillingClient.newBuilder(ctxRef).setListener(listener.$new());
      try {
        var Pending = Java.use("com.android.billingclient.api.PendingPurchasesParams");
        builder.enablePendingPurchases(Pending.newBuilder().enableOneTimeProducts().build());
      } catch (_) {
        try { builder.enablePendingPurchases(); } catch (_) {}
      }
      clientRef = builder.build();
      try {
        replacementParamsClass = Java.use("com.android.billingclient.api.BillingFlowParams$ProductDetailsParams$SubscriptionProductReplacementParams");
      } catch (_) { replacementParamsClass = null; }
      var StateListener = Java.use("com.android.billingclient.api.BillingClientStateListener");
      var stateListener = Java.registerClass({
        name: "pa.S" + Date.now(), implements: [StateListener], methods: {
          onBillingSetupFinished: function(result) {
            var code = result.getResponseCode();
            if (code !== 0) {
              S({ev: "error", where: "billingSetup", code: code,
                 message: String(result.getDebugMessage() || "")});
              return;
            }
            if (!replacementParamsClass) {
              S({ev: "error", where: "billingSetup", message: "未找到 Billing 9.1.0 Item 级替换 API"});
              return;
            }
            billingReady = true;
            S({ev: "ready"});
            for (var i = 0; i < pending.length; i++) handle(pending[i]);
            pending = [];
          },
          onBillingServiceDisconnected: function() { billingReady = false; S({ev: "disconnected"}); }
        }
      });
      clientRef.startConnection(stateListener.$new());
    } catch (e) { S({ev: "error", where: "boot", message: String(e)}); }
  });
}

var tries = 0;
var timer = setInterval(function() {
  try {
    L(null);
    var app = Java.use("android.app.ActivityThread").currentApplication();
    tries++;
    if (app || tries > 10) { clearInterval(timer); boot(); }
  } catch (_) {
    tries++;
    if (tries > 10) { clearInterval(timer); boot(); }
  }
}, 400);
setInterval(function() {}, 1000);
'''


def auto_stages():
    return [STAGE_INITIAL, STAGE_ADD_ULTRA, STAGE_STRIP_BASE]


def can_advance(launched, purchase):
    return bool(
        launched and launched.get("code") == 0 and purchase and purchase.get("purchaseToken")
    )


def select_stage_purchase(purchases, expected_products, previous_tokens=()):
    expected = set(expected_products)
    if isinstance(previous_tokens, str):
        previous_tokens = {previous_tokens}
    else:
        previous_tokens = set(previous_tokens)
    candidates = []
    for row in purchases:
        if row.get("purchaseState", 1) != 1:
            continue
        token = row.get("purchaseToken") or ""
        if not token or token in previous_tokens:
            continue
        if expected == set(row.get("products") or []):
            candidates.append(row)
    if not candidates:
        return None
    return max(candidates, key=lambda row: int(row.get("purchaseTime") or 0))


def strip_reference(state):
    """返回第三步真正作用于的那笔订阅：(latest_token, 第二步的 purchaseTime)。"""
    token = state.get("latest_token") or ""
    time_value = 0
    for row in reversed(state.get("history") or []):
        if row.get("stage") == STAGE_ADD_ULTRA:
            if row.get("purchaseToken") == token:
                try:
                    time_value = int(row.get("purchaseTime") or 0)
                except (TypeError, ValueError):
                    time_value = 0
            break
    return token, time_value


def strip_record_is_unapplied(state):
    """旧记录能否证明"第三步从未生效"：同令牌、同购买时间、商品仍是 30GB+Ultra。"""
    if state.get("last_stage") != STAGE_STRIP_BASE:
        return False
    if set(state.get("products") or []) != {BASE_SKU, ULTRA_SKU}:
        return False
    history = state.get("history") or []
    strip_rows = [row for row in history if row.get("stage") == STAGE_STRIP_BASE]
    add_rows = [row for row in history if row.get("stage") == STAGE_ADD_ULTRA]
    if not strip_rows or not add_rows:
        return False
    strip_row, add_row = strip_rows[-1], add_rows[-1]
    try:
        same_time = int(strip_row.get("purchaseTime") or 0) == int(add_row.get("purchaseTime") or 0)
    except (TypeError, ValueError):
        same_time = False
    return bool(same_time and strip_row.get("purchaseToken") == add_row.get("purchaseToken"))


def demote_unapplied_strip(store, state=None):
    """把假成功的 strip-base 记录退回第二步状态，并留下审计记录。"""
    state = state or store.load()
    add_rows = [row for row in state.get("history") or [] if row.get("stage") == STAGE_ADD_ULTRA]
    add_row = add_rows[-1] if add_rows else {}
    add_token = add_row.get("purchaseToken") or ""
    try:
        add_time = int(add_row.get("purchaseTime") or 0)
    except (TypeError, ValueError):
        add_time = 0
    kept = []
    for row in state.get("history") or []:
        if row.get("stage") == STAGE_STRIP_BASE:
            try:
                same_time = int(row.get("purchaseTime") or 0) == add_time
            except (TypeError, ValueError):
                same_time = False
            if same_time and row.get("purchaseToken") == add_token:
                continue
        kept.append(row)
    kept.append({
        "stage": "strip-retry",
        "purchaseToken": add_token,
        "products": [BASE_SKU, ULTRA_SKU],
        "purchaseTime": add_time,
        "note": "旧的 strip-base 记录未生效，已退回第二步后重新提交",
    })
    state["history"] = kept[-20:]
    state["last_stage"] = STAGE_ADD_ULTRA
    state["products"] = [BASE_SKU, ULTRA_SKU]
    if not state.get("latest_token") and add_token:
        state["latest_token"] = add_token
    store.save(state)
    return state


def select_deferred_strip_purchase(purchases, previous_token, previous_time=0):
    """认回第三步的结果：商品必须真的只剩 Ultra。

    同一 purchaseToken 优先（订阅变更通常沿用令牌）；
    Google 轮换令牌时，接受购买时间不早于第二步的 Ultra-only 记录。
    商品仍是 30GB+Ultra 的记录一律不算成功——这是原版误报的根源。
    """
    active = [row for row in purchases if row.get("purchaseState") == 1]
    ultra_only = [row for row in active if set(row.get("products") or []) == {ULTRA_SKU}]
    if not ultra_only:
        return None
    if previous_token:
        same = [row for row in ultra_only if row.get("purchaseToken") == previous_token]
        if same:
            return max(same, key=lambda row: int(row.get("purchaseTime") or 0))
    try:
        floor = int(previous_time or 0)
    except (TypeError, ValueError):
        floor = 0
    newer = [row for row in ultra_only if int(row.get("purchaseTime") or 0) >= floor]
    if not newer:
        return None
    return max(newer, key=lambda row: int(row.get("purchaseTime") or 0))


def strip_scheduled_removal(purchases):
    """30GB 仍列在订阅里、但已停止续费时，第三步按已生效处理。

    这是 Play 对 Item 级移除的正常表现：本期保留权益，到期后自动消失。
    返回一条 Ultra-only 的合成记录，供状态写入。
    """
    ultra_rows = [row for row in purchases if ULTRA_SKU in (row.get("products") or [])]
    base_rows = [row for row in purchases
                 if (row.get("docId") or "").endswith(":" + BASE_SKU)]
    if not ultra_rows or not any(row.get("autoRenewing") == 1 for row in ultra_rows):
        return None
    if not any(row.get("autoRenewing") == 0 for row in base_rows):
        return None
    token_row = next((row for row in ultra_rows if row.get("purchaseToken")), None)
    if not token_row:
        return None
    expires = max([int(row.get("validUntil") or 0) for row in base_rows] or [0])
    return {
        "products": [ULTRA_SKU],
        "purchaseToken": token_row["purchaseToken"],
        "purchaseTime": int(token_row.get("purchaseTime") or 0),
        "purchaseState": 1,
        "orderId": token_row.get("orderId", ""),
        "autoRenewing": 1,
        "scheduledRemovalFrom": expires,
    }


def select_strip_result(purchases, previous_token, previous_time=0):
    """第三步的两种成功形态：已只剩 Ultra，或 30GB 已停止续费等待到期消失。"""
    purchase = select_deferred_strip_purchase(purchases, previous_token, previous_time)
    if purchase is not None:
        return purchase
    return strip_scheduled_removal(purchases)


def library_row_to_purchase(raw):
    try:
        data = json.loads(raw)
    except (TypeError, ValueError):
        return None
    token = data.get("purchaseToken") or ""
    products = data.get("productIds") or ([data["productId"]] if data.get("productId") else [])
    if not token or not products:
        return None
    return {
        "products": products,
        "purchaseToken": token,
        "purchaseTime": data.get("purchaseTime", 0),
        "purchaseState": 1 if data.get("purchaseState") == 0 else 0,
        "orderId": data.get("orderId", ""),
    }


def query_library_purchases(device):
    """直接读取 Play library.db（含 -wal/-shm），避开 Frida Purchase 回调的类加载/超时问题。"""
    remote = "/data/local/tmp/plan_a_library_live.db"
    local = Path("multiline-ultra-report/library-live.db")
    local.parent.mkdir(parents=True, exist_ok=True)
    for suffix in ("", "-wal", "-shm"):
        old = Path(str(local) + suffix)
        if old.exists():
            try:
                old.unlink()
            except OSError:
                pass
    copy_cmd = (
        "rm -f {r} {r}-wal {r}-shm 2>/dev/null; "
        "cp /data/data/com.android.vending/databases/library.db {r} 2>/dev/null; "
        "cp /data/data/com.android.vending/databases/library.db-wal {r}-wal 2>/dev/null; "
        "cp /data/data/com.android.vending/databases/library.db-shm {r}-shm 2>/dev/null; "
        "chmod 666 {r} {r}-wal {r}-shm 2>/dev/null"
    ).format(r=remote)
    if hasattr(device, "shell_root"):
        device.shell_root(copy_cmd)
    else:
        device.sh("shell", copy_cmd)
    device.sh("pull", remote, str(local), check=True)
    for suffix in ("-wal", "-shm"):
        try:
            device.sh("pull", remote + suffix, str(local) + suffix, check=False)
        except Exception:
            pass
    return read_library_rows(local)


def read_library_rows(path):
    """读 library.db：每个 SKU 一行，连同续费标志和到期时间。

    Play 把「移除某个商品」表现为：条目仍留在订阅里，但该 SKU 的
    subs_auto_renewing 被置 0，本期到期后自然消失。
    """
    import sqlite3
    con = sqlite3.connect(str(path))
    try:
        raw_rows = con.execute(
            "select inapp_purchase_data, doc_id, subs_auto_renewing, subs_valid_until_time "
            "from ownership where doc_id like 'subs:%' and "
            "(doc_id like '%g1.%' or inapp_purchase_data like '%g1.%')"
        ).fetchall()
    finally:
        con.close()
    rows = []
    for raw, doc_id, auto_renewing, valid_until in raw_rows:
        row = library_row_to_purchase(raw)
        if not row:
            if not doc_id:
                continue
            row = {
                "products": [doc_id.rsplit(":", 1)[-1]],
                "purchaseToken": "",
                "purchaseTime": int(valid_until or 0),
                "purchaseState": 1 if auto_renewing == 1 else 0,
                "orderId": "",
            }
        row["docId"] = doc_id or ""
        row["autoRenewing"] = auto_renewing
        row["validUntil"] = valid_until
        rows.append(row)
    return rows


def products_for_query(stage):
    if stage == STAGE_INITIAL:
        return [BASE_SKU, GMAIL_SKU]
    if stage == STAGE_ADD_ULTRA:
        return [BASE_SKU, ULTRA_SKU]
    if stage == STAGE_STRIP_BASE:
        return [ULTRA_SKU]
    return [BASE_SKU, GMAIL_SKU, ULTRA_SKU]


def validate_stage_state(stage, state):
    prerequisites = {
        STAGE_ADD_ULTRA: (STAGE_INITIAL, {BASE_SKU, GMAIL_SKU}),
        STAGE_STRIP_BASE: (STAGE_ADD_ULTRA, {BASE_SKU, ULTRA_SKU}),
    }
    if stage not in prerequisites:
        return
    previous_stage, expected_products = prerequisites[stage]
    if state.get("last_stage") != previous_stage or set(state.get("products") or []) != expected_products:
        raise StateError(
            "状态与 %s 不匹配；请先完成 %s 并回查商品 %s" % (
                stage, previous_stage, sorted(expected_products),
            )
        )


class StageController:
    def __init__(self, bridge, store, confirm, verify_retries=1, retry_delay=0,
                 allow_existing_initial=False, retry_strip=True, force_restrip=False):
        self.bridge = bridge
        self.store = store
        self.confirm = confirm
        self.verify_retries = max(1, verify_retries)
        self.retry_delay = max(0, retry_delay)
        self.allow_existing_initial = allow_existing_initial
        self.retry_strip = retry_strip
        self.force_restrip = force_restrip

    def _settle_strip_state(self, stage, state):
        """第三步前置：已生效→返回结果；假成功→退回第二步后放行；待核验→只查询。

        返回 (继续用的 state, 已收尾的 purchase)。purchase 为 None 表示还要正常提交。
        """
        if stage != STAGE_STRIP_BASE:
            return state, None
        pending = self.store.path.with_suffix(".strip-pending")
        recorded = state.get("last_stage") == STAGE_STRIP_BASE
        if not (pending.exists() or recorded):
            return state, None
        token, reference_time = strip_reference(state)
        purchase = select_strip_result(self.bridge.verify(), token, reference_time)
        if purchase is not None:
            if set(state.get("products") or []) != {ULTRA_SKU} or not recorded:
                self.store.record(purchase, {}, stage)
                if purchase.get("scheduledRemovalFrom"):
                    print("   [verify] 已确认：30GB 已停止续费，将于 %s 到期后移除；Ultra 继续续费。" % (
                        time.strftime("%Y-%m-%d", time.localtime(
                            int(purchase["scheduledRemovalFrom"]) / 1000))), flush=True)
                else:
                    print("   [verify] 已确认只剩 Ultra，状态更新为 strip-base。", flush=True)
            pending.unlink(missing_ok=True)
            return None, purchase
        never_applied = strip_record_is_unapplied(state) or (
            state.get("last_stage") == STAGE_ADD_ULTRA
            and BASE_SKU in (state.get("products") or []))
        if self.force_restrip and never_applied:
            print("   [restrip] 上次提交没有生效（商品仍是 30GB+Ultra），清掉待核验标记后重新提交。",
                  flush=True)
            if state.get("last_stage") == STAGE_STRIP_BASE:
                demote_unapplied_strip(self.store, state)
                state = self.store.load()
            pending.unlink(missing_ok=True)
            return state, None
        if self.retry_strip and strip_record_is_unapplied(state):
            print("   [repair] 旧 strip-base 记录未生效（同令牌、同购买时间、商品仍是 30GB+Ultra），"
                  "退回第二步后重新提交。", flush=True)
            demote_unapplied_strip(self.store, state)
            pending.unlink(missing_ok=True)
            return self.store.load(), None
        raise StateError("第三步待核验：尚未查到同一购买令牌只含 Ultra 的有效记录。"
                         "此次仅查询；确认上次没生效后，用 06b_第三步_再提交一次.bat 重提。")

    def run(self, stage):
        state = self.store.load()
        pending = self.store.path.with_suffix(".strip-pending")
        state, settled_purchase = self._settle_strip_state(stage, state)
        if settled_purchase is not None:
            return settled_purchase
        validate_stage_state(stage, state)
        offers = self.bridge.query(products_for_query(stage))
        message = build_launch_message(stage, offers, state)
        before_purchases = self.bridge.verify()
        previous_tokens = {
            row.get("purchaseToken") for row in before_purchases if row.get("purchaseToken")
        }
        previous_tokens.add(message["oldToken"])

        if self.allow_existing_initial and stage == STAGE_INITIAL:
            existing = select_stage_purchase(
                before_purchases, message["expectedProducts"], (),
            )
            if existing:
                print("\n   [info] 检测到设备已有匹配第一步的活跃订阅：", flush=True)
                print_purchases([existing])
                try:
                    claim = input(
                        "   是否直接认领该订单并保存状态（跳过重新拉起收银台）？[Y/n] "
                    ).strip().lower()
                except EOFError:
                    claim = ""
                if claim in ("", "y", "yes"):
                    offer_tokens = {row["product"]: row["offerToken"] for row in message["items"]}
                    self.store.record(existing, offer_tokens, stage)
                    return existing

        if stage == STAGE_STRIP_BASE:
            try:
                pending.touch(exist_ok=False)
            except FileExistsError:
                raise StateError("第三步已有请求待核验，已停止重复提交。")
        try:
            launched = self.bridge.launch(message)
            if launched.get("code") != 0:
                raise StateError("拉起收银台失败：%s" % launched.get("message", launched))
            if not self.confirm(message):
                raise UserAborted("未确认购买，流程停止")
        except BaseException:
            if stage == STAGE_STRIP_BASE:
                pending.unlink(missing_ok=True)
            raise

        purchase = None
        last_purchases = []
        for attempt in range(self.verify_retries):
            print("   [verify] 第 %d/%d 次回查订单..." % (attempt + 1, self.verify_retries), flush=True)
            last_purchases = self.bridge.verify()
            if stage == STAGE_STRIP_BASE:
                purchase = select_strip_result(
                    last_purchases, message["oldToken"], strip_reference(state)[1],
                )
            else:
                purchase = select_stage_purchase(
                    last_purchases, message["expectedProducts"], previous_tokens,
                )
            if purchase or attempt + 1 >= self.verify_retries:
                break
            time.sleep(self.retry_delay)

        if not purchase and self.allow_existing_initial and stage == STAGE_INITIAL:
            purchase = select_stage_purchase(
                last_purchases, message["expectedProducts"], (),
            )
            if purchase:
                print("   [info] 未发现新 token，已自动认领设备中已存在的匹配订单。", flush=True)

        if stage == STAGE_STRIP_BASE and purchase is None:
            callback = (getattr(self.bridge, "payloads", {}) or {}).get("purchase_cb") or {}
            code = callback.get("code")
            if code is not None:
                print("   [billing] 收银台回调 code=%s %s" % (
                    code, callback.get("message", "")), flush=True)
            if code in (1, 6):
                pending.unlink(missing_ok=True)
                print("   [billing] 本次没有产生任何订阅变更（取消或被拒），标记已清；"
                      "换好支付方式后直接点 06 即可。", flush=True)
            raise StateError("第三步待核验：再次运行只查询结果。请同时核对 Play 订阅详情；"
                             "确认没生效就用 06b_第三步_再提交一次.bat 重提。")
        if not can_advance(launched, purchase):
            print("   [verify] 期望商品：%s" % sorted(message["expectedProducts"]), flush=True)
            print("   [verify] 实际读到的订阅记录：", flush=True)
            print_purchases(last_purchases)
            raise StateError("没有回查到本阶段商品完全匹配的新订单；不继续下一阶段")

        offer_tokens = {row["product"]: row["offerToken"] for row in message["items"]}
        self.store.record(purchase, offer_tokens, stage)
        if stage == STAGE_STRIP_BASE:
            pending.unlink(missing_ok=True)
        return purchase

    def run_auto(self):
        return [self.run(stage) for stage in auto_stages()]


def ensure_billing_module(device_module, remote_path, local_source):
    """Billing 9.1.0 必须从明确的本地 APK 推送，禁止回退旧版。"""
    if not local_source:
        raise StateError("必须提供 Billing 9.1.0 本地 APK")
    source = Path(local_source)
    if not source.is_file():
        raise StateError("Billing 模块本地文件不存在：%s" % source)
    device_module.sh("push", str(source), remote_path, timeout=120, check=True)


class FridaBridge:
    def __init__(self, timeout=90, frida_port=27042, billing_module=DEFAULT_BILLING_MODULE,
                 billing_module_source=DEFAULT_BILLING_MODULE_SOURCE):
        self.timeout = timeout
        self.frida_port = frida_port
        self.billing_module = billing_module
        self.billing_module_source = billing_module_source
        self.events = {}
        self.payloads = {}
        self.session = None
        self.script = None
        self.device = None

    def __enter__(self):
        import frida
        import plan_a_device as device

        self.device = device
        device.ADB = device.find_adb()
        device.pick_device()
        device.ensure_root()
        device.ensure_network()
        device.stop_frida_server()
        device.ensure_vending()
        pid = device.launch_app()
        if not pid:
            raise StateError("Google One 进程启动失败")
        try:
            device.ensure_frida_server(self.frida_port)
            ensure_billing_module(device, self.billing_module, self.billing_module_source)
            device.sh("forward", "tcp:%d" % self.frida_port, "tcp:%d" % self.frida_port)
            remote = frida.get_device_manager().add_remote_device("127.0.0.1:%d" % self.frida_port)
            self.session = remote.attach(pid)
            source = FRIDA_JS.replace(DEFAULT_BILLING_MODULE, self.billing_module)
            self.script = self.session.create_script(source)
            self.script.on("message", self._on_message)
            self.script.load()
            self._wait("ready")
            return self
        except Exception:
            device.stop_frida_server()
            raise

    def __exit__(self, exc_type, exc_value, traceback):
        if self.script:
            try:
                self.script.unload()
            except Exception:
                pass
        if self.session:
            try:
                self.session.detach()
            except Exception:
                pass
        if self.device:
            try:
                self.device.stop_frida_server()
            except Exception:
                pass

    def _on_message(self, message, _data):
        if message.get("type") != "send":
            payload = {"ev": "error", "where": "frida", "message": str(message)}
        else:
            payload = message.get("payload") or {}
        event = payload.get("ev", "")
        if not event:
            return
        if event == "launch_stage":
            print("   [launch] %s" % payload, flush=True)
        self.payloads[event] = payload
        if event in self.events:
            self.events[event].set()
        if event == "error":
            for waiter in self.events.values():
                waiter.set()

    def _wait(self, event):
        if event not in self.payloads and "error" not in self.payloads:
            waiter = self.events.setdefault(event, threading.Event())
            if not waiter.wait(self.timeout):
                raise StateError("等待 Frida 事件超时：%s" % event)
        if "error" in self.payloads:
            error = self.payloads.pop("error")
            raise StateError("%s：%s" % (error.get("where", "Frida"), error.get("message", error)))
        return self.payloads.get(event) or {}

    def query(self, products):
        print("   [host] query %s" % products, flush=True)
        self.events.setdefault("offers", threading.Event()).clear()
        self.payloads.pop("offers", None)
        self.payloads.pop("error", None)
        self.script.post({"type": "command", "action": "query", "products": products})
        rows = list(self._wait("offers").get("rows") or [])
        print("   [host] offers=%d" % len(rows), flush=True)
        return rows

    def launch(self, message):
        print("   [host] launch %s" % message.get("stage"), flush=True)
        self.events.setdefault("launched", threading.Event()).clear()
        self.payloads.pop("launched", None)
        self.payloads.pop("error", None)
        self.script.post({"type": "command", **message})
        return self._wait("launched")

    def verify(self):
        if not self.device:
            raise StateError("设备连接尚未建立")
        return query_library_purchases(self.device)


def print_offers(rows):
    for row in rows:
        phases = " → ".join(
            "%s/%s" % (phase.get("formatted"), phase.get("period"))
            for phase in row.get("phases", [])
        )
        print("%s | %s | %s\n    TOKEN=%s" % (row.get("product"), row.get("id"), phases, row.get("token")))


def print_purchases(rows):
    if not rows:
        print("没有查询到活跃订阅。")
    for row in sorted(rows, key=lambda item: int(item.get("purchaseTime") or 0), reverse=True):
        token = row.get("purchaseToken") or ""
        print("products=%s | token=%s… | time=%s | state=%s" % (
            ",".join(row.get("products") or []), token[:12], row.get("purchaseTime"), row.get("purchaseState"),
        ))


def manual_confirm(message):
    print("\n阶段：%s" % message["stage"])
    for row in message["items"]:
        print("  %s %s" % ("[保留]" if row["keep"] else "[新增/替换]", row["product"]))
    if message["stage"] == STAGE_INITIAL:
        print("第 1 步：请核对 30GB 与 Gmail Add On 的今日应付、各自优惠和后续总价。")
    elif message["stage"] == STAGE_ADD_ULTRA:
        print("第 2 步：请核对保留 30GB、替换 Gmail Add On 为 Ultra，以及 Ultra 立即生效、今日合计、首次合单扣款日期与后续总价。")
    elif message["stage"] == STAGE_STRIP_BASE:
        print("第 3 步：请核对移除 30GB 后只保留 Ultra，以及今日合计、后续价格和生效日期。完成后到 Play 订阅页核对下次付款仅 Ultra；当前周期可能仍显示组合方案。")
    else:
        raise StateError("未知确认阶段：%s" % message["stage"])
    print("脚本不会点击订阅。完成购买且结果正确后，输入 y 回查；其他输入均停止。")
    try:
        return input("确认回查？[y/N] ").strip().lower() in ("y", "yes")
    except EOFError:
        return False


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Plan A：30GB+Gmail → 30GB+AI Ultra → AI Ultra（手动确认）"
    )
    parser.add_argument("--stage", default=STAGE_INSPECT,
                        choices=[STAGE_INSPECT, STAGE_INITIAL, STAGE_ADD_ULTRA, STAGE_STRIP_BASE, STAGE_AUTO])
    parser.add_argument("--state", default=DEFAULT_STATE_PATH, help="本地订单状态 JSON")
    parser.add_argument("--timeout", type=int, default=90, help="每个 Frida 事件的等待秒数")
    parser.add_argument("--frida-port", type=int, default=27042, help="本机转发后的 Frida 端口")
    parser.add_argument("--billing-module", default=DEFAULT_BILLING_MODULE,
                        help="设备上的 Billing 9.1.0 模块路径")
    parser.add_argument("--billing-module-source", default=DEFAULT_BILLING_MODULE_SOURCE,
                        help="本地 Billing 9.1.0 APK")
    parser.add_argument("--no-retry-strip", action="store_true",
                        help="第三步旧记录未生效时不予退回重提，只做只读核验")
    parser.add_argument("--restrip", action="store_true",
                        help="清掉待核验标记，重新提交一次移除 30GB 的请求")
    return parser.parse_args(argv)


def configure_console():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv=None):
    configure_console()
    args = parse_args(argv)
    store = StateStore(args.state)
    try:
        with FridaBridge(timeout=args.timeout, frida_port=args.frida_port,
                         billing_module=args.billing_module,
                         billing_module_source=args.billing_module_source) as bridge:
            if args.stage == STAGE_INSPECT:
                print("=== ProductDetails / Offers ===")
                print_offers(bridge.query(products_for_query(STAGE_INSPECT)))
                print("\n=== Purchases ===")
                print_purchases(bridge.verify())
                return 0
            controller = StageController(
                bridge, store, manual_confirm, verify_retries=6, retry_delay=5,
                allow_existing_initial=True, retry_strip=not args.no_retry_strip,
                force_restrip=args.restrip,
            )
            if args.stage == STAGE_AUTO:
                controller.run_auto()
            else:
                controller.run(args.stage)
            print("本阶段已回查并保存。状态文件：%s" % store.path.resolve())
            return 0
    except UserAborted as exc:
        print("已停止：%s" % exc)
        return 2
    except (OfferSelectionError, StateError, RuntimeError) as exc:
        print("错误：%s" % exc)
        return 1
    except KeyboardInterrupt:
        print("用户中断。")
        return 130


if __name__ == "__main__":
    sys.exit(main())
