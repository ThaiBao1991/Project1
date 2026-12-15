#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix_Step3：修好第三步（去掉 30GB 只留 Ultra）真正能重跑。

做两件事，都可单独执行、都可回滚：

  1) 修状态文件（默认 voxi1.json）：把"假成功"的 strip-base 记录退回 add-ultra，
     让 06_第三步 能重新提交移除 30GB 的请求。原文件先备份。
  2) 修代码（multiline_ultra.py）：
     - 回查判据改成"商品必须真的只剩 g1.ai.pro"，不再把同令牌同商品的旧记录当成功；
     - 允许 Google 轮换 purchaseToken 后仍能认回结果；
     - 旧版留下的假 strip-base 记录，再次运行 06 时自动退回 add-ultra 重新提交；
     - 收银台拉起失败 / 用户没确认时清掉 .strip-pending 标记，不再永久卡死。

用法（在本文件所在目录）：
    python Fix_Step3.py               # 自动找 Downloads 里的脚本目录
    python Fix_Step3.py --dir "D:\\路径"  # 指定脚本目录
    python Fix_Step3.py --alias voxi1 # 指定状态文件别名
    python Fix_Step3.py --dry-run     # 只看会改什么，不落盘
    python Fix_Step3.py --revert      # 用最近的 .bak 还原代码和状态
"""

import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

FOLDER = "Google_AI_Ultra_三步法"
MAIN = "multiline_ultra.py"
REPORT = "multiline-ultra-report"
BASE_SKU = "g1.30gb"
GMAIL_SKU = "g1.workspace_addon"
ULTRA_SKU = "g1.ai.pro"
STAGE_INITIAL = "initial"
STAGE_ADD_ULTRA = "add-ultra"
STAGE_STRIP_BASE = "strip-base"

# ---------------------------------------------------------------- 代码补丁 ---

OLD_SELECT = '''def select_deferred_strip_purchase(purchases, previous_token):
    """Only accept an unambiguous, active Ultra-only record for this purchase."""
    if not previous_token:
        return None
    matches = [row for row in purchases
               if row.get("purchaseToken") == previous_token
               and row.get("purchaseState") == 1]
    if matches and all(set(row.get("products") or []) == {ULTRA_SKU} for row in matches):
        return matches[0]
    return None'''

NEW_SELECT = '''def strip_reference(state):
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
    return max(newer, key=lambda row: int(row.get("purchaseTime") or 0))'''

OLD_GATE = '''        state = self.store.load()
        if stage == STAGE_STRIP_BASE:
            pending = self.store.path.with_suffix(".strip-pending")
            legacy = state.get("last_stage") == STAGE_STRIP_BASE
            if pending.exists() or legacy:
                purchase = select_deferred_strip_purchase(
                    self.bridge.verify(), state.get("latest_token"))
                if purchase is None:
                    raise StateError("第三步待核验：尚未查到同一购买令牌只含 Ultra 的有效记录。此次仅查询。")
                if not legacy or set(state.get("products") or []) != {ULTRA_SKU}:
                    self.store.record(purchase, {}, stage)
                pending.unlink(missing_ok=True)
                return purchase
        validate_stage_state(stage, state)'''

NEW_GATE = '''        state = self.store.load()
        pending = self.store.path.with_suffix(".strip-pending")
        state, settled_purchase = self._settle_strip_state(stage, state)
        if settled_purchase is not None:
            return settled_purchase
        validate_stage_state(stage, state)'''

OLD_MARKER = '''        if stage == STAGE_STRIP_BASE:
            try:
                pending.touch(exist_ok=False)
            except FileExistsError:
                raise StateError("第三步已有请求待核验，已停止重复提交。")
        launched = self.bridge.launch(message)
        if launched.get("code") != 0:
            raise StateError("拉起收银台失败：%s" % launched.get("message", launched))
        if not self.confirm(message):
            raise UserAborted("未确认购买，流程停止")'''

NEW_MARKER = '''        if stage == STAGE_STRIP_BASE:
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
            raise'''

OLD_VERIFY = '''            if stage == STAGE_STRIP_BASE:
                purchase = select_deferred_strip_purchase(
                    last_purchases, message["oldToken"],
                )'''

NEW_VERIFY = '''            if stage == STAGE_STRIP_BASE:
                purchase = select_deferred_strip_purchase(
                    last_purchases, message["oldToken"], strip_reference(state)[1],
                )'''

OLD_INIT = '''    def __init__(self, bridge, store, confirm, verify_retries=1, retry_delay=0,
                 allow_existing_initial=False):'''
NEW_INIT = '''    def __init__(self, bridge, store, confirm, verify_retries=1, retry_delay=0,
                 allow_existing_initial=False, retry_strip=True):'''

OLD_INIT_BODY = '''        self.allow_existing_initial = allow_existing_initial'''
NEW_INIT_BODY = '''        self.allow_existing_initial = allow_existing_initial
        self.retry_strip = retry_strip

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
        purchase = select_deferred_strip_purchase(self.bridge.verify(), token, reference_time)
        if purchase is not None:
            if set(state.get("products") or []) != {ULTRA_SKU} or not recorded:
                self.store.record(purchase, {}, stage)
                print("   [verify] 已确认只剩 Ultra，状态更新为 strip-base。", flush=True)
            pending.unlink(missing_ok=True)
            return None, purchase
        if self.retry_strip and strip_record_is_unapplied(state):
            print("   [repair] 旧 strip-base 记录未生效（同令牌、同购买时间、商品仍是 30GB+Ultra），"
                  "退回第二步后重新提交。", flush=True)
            demote_unapplied_strip(self.store, state)
            pending.unlink(missing_ok=True)
            return self.store.load(), None
        raise StateError("第三步待核验：尚未查到同一购买令牌只含 Ultra 的有效记录。此次仅查询。")'''

OLD_ARG = '''    parser.add_argument("--billing-module-source", default=DEFAULT_BILLING_MODULE_SOURCE,
                        help="本地 Billing 9.1.0 APK")'''
NEW_ARG = '''    parser.add_argument("--billing-module-source", default=DEFAULT_BILLING_MODULE_SOURCE,
                        help="本地 Billing 9.1.0 APK")
    parser.add_argument("--no-retry-strip", action="store_true",
                        help="第三步旧记录未生效时不予退回重提，只做只读核验")'''

OLD_CTRL = '''                bridge, store, manual_confirm, verify_retries=6, retry_delay=5,
                allow_existing_initial=True,'''
NEW_CTRL = '''                bridge, store, manual_confirm, verify_retries=6, retry_delay=5,
                allow_existing_initial=True, retry_strip=not args.no_retry_strip,'''

PATCHES = [
    ("第三步结果判据", "def strip_reference(state):", OLD_SELECT, NEW_SELECT),
    ("第三步前置处理", "state, settled_purchase = self._settle_strip_state(stage, state)",
     OLD_GATE, NEW_GATE),
    ("收银台失败清理标记", "        except BaseException:\n            if stage == STAGE_STRIP_BASE:",
     OLD_MARKER, NEW_MARKER),
    ("回查传入第二步时间", "strip_reference(state)[1],", OLD_VERIFY, NEW_VERIFY),
    ("控制器签名", "allow_existing_initial=False, retry_strip=True", OLD_INIT, NEW_INIT),
    ("控制器主体", "def _settle_strip_state(self, stage, state):", OLD_INIT_BODY, NEW_INIT_BODY),
    ("命令行开关", 'parser.add_argument("--no-retry-strip"', OLD_ARG, NEW_ARG),
    ("主流程接线", "retry_strip=not args.no_retry_strip", OLD_CTRL, NEW_CTRL),
]

# ---- 第二组：显式重提开关（--restrip），用于"上次提交过但没生效"的情况 ----

P2_ARG = '''    parser.add_argument("--no-retry-strip", action="store_true",
                        help="第三步旧记录未生效时不予退回重提，只做只读核验")'''
P2_ARG_NEW = P2_ARG + '''
    parser.add_argument("--restrip", action="store_true",
                        help="清掉待核验标记，重新提交一次移除 30GB 的请求")'''

P2_CTRL = '''                allow_existing_initial=True, retry_strip=not args.no_retry_strip,'''
P2_CTRL_NEW = '''                allow_existing_initial=True, retry_strip=not args.no_retry_strip,
                force_restrip=args.restrip,'''

P2_SIG = '''                 allow_existing_initial=False, retry_strip=True):'''
P2_SIG_NEW = '''                 allow_existing_initial=False, retry_strip=True, force_restrip=False):'''

P2_BODY = '''        self.allow_existing_initial = allow_existing_initial
        self.retry_strip = retry_strip'''
P2_BODY_NEW = '''        self.allow_existing_initial = allow_existing_initial
        self.retry_strip = retry_strip
        self.force_restrip = force_restrip'''

P2_SETTLE = '''        if self.retry_strip and strip_record_is_unapplied(state):
            print("   [repair] 旧 strip-base 记录未生效（同令牌、同购买时间、商品仍是 30GB+Ultra），"
                  "退回第二步后重新提交。", flush=True)
            demote_unapplied_strip(self.store, state)
            pending.unlink(missing_ok=True)
            return self.store.load(), None
        raise StateError("第三步待核验：尚未查到同一购买令牌只含 Ultra 的有效记录。此次仅查询。")'''

P2_SETTLE_NEW = '''        never_applied = strip_record_is_unapplied(state) or (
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
                         "此次仅查询；确认上次没生效后，用 06b_第三步_再提交一次.bat 重提。")'''

P2_TIP = '''            raise StateError("第三步待核验：再次运行只查询结果。请同时核对 Play 订阅详情。")'''
P2_TIP_NEW = '''            raise StateError("第三步待核验：再次运行只查询结果。请同时核对 Play 订阅详情；"
                             "确认没生效就用 06b_第三步_再提交一次.bat 重提。")'''

PATCHES2 = [
    ("重提开关解析", 'parser.add_argument("--restrip", action="store_true",', P2_ARG, P2_ARG_NEW),
    ("重提接线", "force_restrip=args.restrip,", P2_CTRL, P2_CTRL_NEW),
    ("控制器签名(重提)", "force_restrip=False):", P2_SIG, P2_SIG_NEW),
    ("控制器属性(重提)", "self.force_restrip = force_restrip", P2_BODY, P2_BODY_NEW),
    ("前置处理(重提)", "if self.force_restrip and never_applied:", P2_SETTLE, P2_SETTLE_NEW),
    ("失败提示(重提)", "确认没生效就用", P2_TIP, P2_TIP_NEW),
]


P3_FAIL = '''        if stage == STAGE_STRIP_BASE and purchase is None:
            raise StateError("第三步待核验：再次运行只查询结果。请同时核对 Play 订阅详情；"
                             "确认没生效就用 06b_第三步_再提交一次.bat 重提。")'''

P3_FAIL_NEW = '''        if stage == STAGE_STRIP_BASE and purchase is None:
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
                             "确认没生效就用 06b_第三步_再提交一次.bat 重提。")'''

PATCHES3 = [
    ("支付失败回调", "收银台回调 code=", P3_FAIL, P3_FAIL_NEW),
]

# ---- 第四组：Play 的"移除商品"其实表现为该 SKU 停止续费，判据要认这种形态 ----

P4_QUERY_OLD = '''    import sqlite3
    con = sqlite3.connect(str(local))
    try:
        raw_rows = con.execute(
            "select inapp_purchase_data from ownership "
            "where doc_id like '%g1.%' or inapp_purchase_data like '%g1.%'"
        ).fetchall()
    finally:
        con.close()
    rows = [library_row_to_purchase(raw) for (raw,) in raw_rows]
    return [row for row in rows if row]'''

P4_QUERY_NEW = '''    return read_library_rows(local)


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
    return rows'''

P4_SELECT_NEW = '''def strip_scheduled_removal(purchases):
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


def library_row_to_purchase(raw):'''

P4_SETTLE_OLD = '''        purchase = select_deferred_strip_purchase(self.bridge.verify(), token, reference_time)'''
P4_SETTLE_NEW = '''        purchase = select_strip_result(self.bridge.verify(), token, reference_time)'''

P4_VERIFY_OLD = '''            if stage == STAGE_STRIP_BASE:
                purchase = select_deferred_strip_purchase(
                    last_purchases, message["oldToken"], strip_reference(state)[1],
                )'''
P4_VERIFY_NEW = '''            if stage == STAGE_STRIP_BASE:
                purchase = select_strip_result(
                    last_purchases, message["oldToken"], strip_reference(state)[1],
                )'''

P4_PRINT_OLD = '''            if set(state.get("products") or []) != {ULTRA_SKU} or not recorded:
                self.store.record(purchase, {}, stage)
                print("   [verify] 已确认只剩 Ultra，状态更新为 strip-base。", flush=True)'''
P4_PRINT_NEW = '''            if set(state.get("products") or []) != {ULTRA_SKU} or not recorded:
                self.store.record(purchase, {}, stage)
                if purchase.get("scheduledRemovalFrom"):
                    print("   [verify] 已确认：30GB 已停止续费，将于 %s 到期后移除；Ultra 继续续费。" % (
                        time.strftime("%Y-%m-%d", time.localtime(
                            int(purchase["scheduledRemovalFrom"]) / 1000))), flush=True)
                else:
                    print("   [verify] 已确认只剩 Ultra，状态更新为 strip-base。", flush=True)'''

PATCHES4 = [
    ("读库带续费标志", "def read_library_rows(path):", P4_QUERY_OLD, P4_QUERY_NEW),
    ("到期移除判据", "def strip_scheduled_removal(purchases):",
     "def library_row_to_purchase(raw):", P4_SELECT_NEW),
    ("前置处理认到期移除", "select_strip_result(self.bridge.verify(), token, reference_time)",
     P4_SETTLE_OLD, P4_SETTLE_NEW),
    ("回查认到期移除", "select_strip_result(\n                    last_purchases",
     P4_VERIFY_OLD, P4_VERIFY_NEW),
    ("到期移除提示", "已停止续费，将于", P4_PRINT_OLD, P4_PRINT_NEW),
]

PATCH_LAUNCHER = [
    ("启动器 RESTRIP 变量", "RESTRIP = False",
     'REPORT = BASE / "multiline-ultra-report"',
     'REPORT = BASE / "multiline-ultra-report"\nRESTRIP = False'),
    ("启动器 --restrip 参数",
     'parser.add_argument("--restrip", action="store_true", help="第三步强制重新提交")',
     '''    parser.add_argument("--stage", required=True, choices=sorted(STAGES))
    args = parser.parse_args(argv)''',
     '''    parser.add_argument("--stage", required=True, choices=sorted(STAGES))
    parser.add_argument("--restrip", action="store_true", help="第三步强制重新提交")
    args = parser.parse_args(argv)
    global RESTRIP
    RESTRIP = args.restrip'''),
    ("启动器转发 --restrip", 'extra = ["--restrip"]',
     '''    rc = run_py([MAIN, "--stage", stage, "--state", state])''',
     '''    extra = ["--restrip"] if (RESTRIP and stage == "strip-base") else []
    rc = run_py([MAIN, "--stage", stage, "--state", state] + extra)'''),
]


REQUIRE_MAIN = [
    "def strip_reference(state):",
    "def strip_record_is_unapplied(state):",
    "def demote_unapplied_strip(store, state=None):",
    "def select_deferred_strip_purchase(purchases, previous_token, previous_time=0):",
    "def _settle_strip_state(self, stage, state):",
    'parser.add_argument("--restrip"',
    "force_restrip=args.restrip,",
    "self.force_restrip = force_restrip",
    "if self.force_restrip and never_applied:",
    "收银台回调 code=",
    "def strip_scheduled_removal(purchases):",
    "def read_library_rows(path):",
    "def select_strip_result(purchases, previous_token, previous_time=0):",
]
REQUIRE_LAUNCHER = ["RESTRIP = False", 'parser.add_argument("--restrip"', 'extra = ["--restrip"]']


def _apply(result, table, label):
    applied, skipped = [], []
    for name, marker, old, new in table:
        if marker in result:
            skipped.append(name)
            continue
        count = result.count(old)
        if count == 1:
            result = result.replace(old, new)
            applied.append(name)
            continue
        if count == 0:
            skipped.append(name + "（锚点已被其它改动覆盖）")
            continue
        raise ValueError("%s锚点不唯一：%s（匹配 %d 次）" % (label, name, count))
    return result, applied, skipped


def patch_source(source):
    result = source
    applied, skipped = [], []
    for table, label in ((PATCHES, ""), (PATCHES2, ""), (PATCHES3, ""), (PATCHES4, "")):
        result, got, dropped = _apply(result, table, label)
        applied += got
        skipped += dropped
    compile(result, MAIN, "exec")
    missing = [marker for marker in REQUIRE_MAIN if marker not in result]
    if missing:
        raise ValueError("补丁后缺少关键标记：%s" % missing)
    return result, applied, skipped


def patch_launcher(source):
    result, applied, skipped = _apply(source, PATCH_LAUNCHER, "启动器")
    compile(result, "plan_a_launcher.py", "exec")
    missing = [marker for marker in REQUIRE_LAUNCHER if marker not in result]
    if missing:
        raise ValueError("启动器补丁后缺少关键标记：%s" % missing)
    return result, applied, skipped


# ------------------------------------------------------------ 状态文件修复 ---

def repair_state(state):
    """把假成功的 strip-base 退回 add-ultra。返回 (新状态, 说明列表)。"""
    notes = []
    data = json.loads(json.dumps(state))
    if data.get("last_stage") != STAGE_STRIP_BASE:
        return data, ["last_stage 已经是 %r，不需要回退" % data.get("last_stage")]
    history = data.get("history") or []
    add_rows = [row for row in history if row.get("stage") == STAGE_ADD_ULTRA]
    if not add_rows:
        raise ValueError("history 里没有 add-ultra 记录，无法安全回退")
    add_row = add_rows[-1]
    add_token = add_row.get("purchaseToken") or ""
    add_time = int(add_row.get("purchaseTime") or 0)
    products = set(data.get("products") or [])
    if products != {BASE_SKU, ULTRA_SKU}:
        raise ValueError("当前商品 %s 不是「30GB + Ultra」，先核对再动" % sorted(products))
    kept, dropped = [], 0
    for row in history:
        if row.get("stage") == STAGE_STRIP_BASE:
            same_time = int(row.get("purchaseTime") or 0) == add_time
            if same_time and row.get("purchaseToken") == add_token:
                dropped += 1
                continue
        kept.append(row)
    if dropped:
        notes.append("删掉 %d 条未生效的 strip-base 记录（同令牌、同购买时间、商品未变）" % dropped)
    else:
        notes.append("没有可删的假 strip-base 记录，仅回退 last_stage")
    data["history"] = kept[-20:]
    data["last_stage"] = STAGE_ADD_ULTRA
    data["products"] = [BASE_SKU, ULTRA_SKU]
    if add_token:
        data["latest_token"] = add_token
    notes.append("last_stage: strip-base → add-ultra")
    notes.append("latest_token 保持第二步令牌（%s…）" % add_token[:12])
    notes.append("offer_tokens 未改动")
    return data, notes


def backup(path):
    stamp = time.strftime("%Y%m%d-%H%M%S")
    target = path.with_name(path.name + ".bak-" + stamp)
    shutil.copy2(path, target)
    return target


def atomic_write(path, text):
    with tempfile.NamedTemporaryFile("w", dir=str(path.parent), delete=False,
                                     encoding="utf-8", newline="\n") as handle:
        temp = Path(handle.name)
        handle.write(text)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


# ------------------------------------------------------------------ 自检 ---

def self_test(directory, state_path):
    sys.path.insert(0, str(directory))
    try:
        import importlib
        module = importlib.import_module("multiline_ultra")
        importlib.reload(module)
        base = {"version": 1, "latest_token": "T2", "products": [BASE_SKU, ULTRA_SKU],
                "offer_tokens": {ULTRA_SKU: "OT", BASE_SKU: "BT"},
                "last_stage": STAGE_ADD_ULTRA,
                "history": [{"stage": STAGE_INITIAL, "purchaseToken": "T1",
                             "products": [BASE_SKU, GMAIL_SKU], "purchaseTime": 100},
                            {"stage": STAGE_ADD_ULTRA, "purchaseToken": "T2",
                             "products": [BASE_SKU, ULTRA_SKU], "purchaseTime": 200}]}
        module.validate_stage_state(STAGE_STRIP_BASE, base)

        unchanged = [{"products": [BASE_SKU, ULTRA_SKU], "purchaseToken": "T2",
                      "purchaseState": 1, "purchaseTime": 200}]
        assert module.select_deferred_strip_purchase(unchanged, "T2", 200) is None, "商品未变却判成功"

        stripped = [{"products": [ULTRA_SKU], "purchaseToken": "T2",
                     "purchaseState": 1, "purchaseTime": 300}]
        assert module.select_deferred_strip_purchase(stripped, "T2", 200), "同令牌已剥离却未认回"

        rotated = [{"products": [ULTRA_SKU], "purchaseToken": "T9",
                    "purchaseState": 1, "purchaseTime": 300}]
        assert module.select_deferred_strip_purchase(rotated, "T2", 200), "令牌轮换后未认回"

        stale = [{"products": [ULTRA_SKU], "purchaseToken": "T9",
                  "purchaseState": 1, "purchaseTime": 50}]
        assert module.select_deferred_strip_purchase(stale, "T2", 200) is None, "旧记录被当成新结果"

        fake = dict(base)
        fake["last_stage"] = STAGE_STRIP_BASE
        fake["history"] = base["history"] + [{"stage": STAGE_STRIP_BASE, "purchaseToken": "T2",
                                              "products": [BASE_SKU, ULTRA_SKU], "purchaseTime": 200}]
        assert module.strip_record_is_unapplied(fake), "假成功记录未被识别"

        class _Store:
            def __init__(self, state):
                self.state = state

            def load(self):
                return json.loads(json.dumps(self.state))

            def save(self, state):
                self.state = json.loads(json.dumps(state))

        store = _Store(fake)
        demoted = module.demote_unapplied_strip(store)
        assert demoted["last_stage"] == STAGE_ADD_ULTRA, "回退后阶段不对"
        assert not any(r.get("stage") == STAGE_STRIP_BASE for r in demoted["history"]), "假记录没清掉"
        module.validate_stage_state(STAGE_STRIP_BASE, demoted)

        message = module.build_launch_message(
            STAGE_STRIP_BASE,
            [{"product": ULTRA_SKU, "token": "OT", "phases": [
                {"period": "P1M", "micros": "1000000"}]}],
            demoted,
        )
        assert message["items"] == [{"product": ULTRA_SKU, "offerToken": "OT", "keep": True}]
        assert message["oldToken"] == "T2"
        return ["状态与回查判据 6 项断言通过", "回退后 build_launch_message 正常"]
    finally:
        sys.path.remove(str(directory))
        for name in list(sys.modules):
            if name in ("multiline_ultra", "plan_a_device"):
                sys.modules.pop(name, None)


# ------------------------------------------------------------------ 主流程 ---

def find_dir(explicit):
    if explicit:
        return Path(explicit).expanduser().resolve()
    here = Path(__file__).resolve().parent
    if (here / MAIN).is_file():
        return here
    guess = Path.home() / "Downloads" / FOLDER / FOLDER
    if (guess / MAIN).is_file():
        return guess
    for parent in (Path.home() / "Downloads", Path.home() / "Desktop"):
        for candidate in parent.rglob(MAIN):
            if candidate.is_file():
                return candidate.parent
    raise SystemExit("找不到 %s，请用 --dir 指定脚本目录。" % MAIN)


def detect_alias(report):
    """找出要修的状态文件：只有一个 *.json 时直接用，多个时问一句。"""
    if not report.is_dir():
        return None
    names = sorted(p.stem for p in report.glob("*.json")
                   if not p.stem.startswith("_") and not p.stem.endswith(".bak"))
    if len(names) == 1:
        return names[0]
    if not names:
        return None
    print("发现多个账号状态文件：%s" % ", ".join(names))
    try:
        answer = input("要修哪个别名？[%s] " % names[0]).strip()
    except EOFError:
        answer = ""
    return answer or names[0]


def main(argv=None):
    parser = argparse.ArgumentParser(description="修好第三步并让 06 能重新提交移除 30GB")
    parser.add_argument("--dir", help="脚本目录（默认自动查找）")
    parser.add_argument("--alias", help="状态文件别名（默认自动识别）")
    parser.add_argument("--dry-run", action="store_true", help="只报告，不写文件")
    parser.add_argument("--revert", action="store_true", help="用最近的 .bak 还原")
    parser.add_argument("--skip-self-test", action="store_true")
    args = parser.parse_args(argv)

    directory = find_dir(args.dir)
    main_py = directory / MAIN
    report = directory / REPORT
    alias = args.alias or detect_alias(report)
    state_path = report / ((alias or "voxi1") + ".json")
    print("脚本目录：%s" % directory)
    print("状态文件：%s%s" % (state_path, "" if state_path.is_file() else "（不存在）"))

    if args.revert:
        for target in (main_py, state_path):
            backups = sorted(target.parent.glob(target.name + ".bak-*"))
            if not backups:
                print("  [!] 没有备份：%s" % target.name)
                continue
            shutil.copy2(backups[-1], target)
            print("  已还原 %s ← %s" % (target.name, backups[-1].name))
        return 0

    # 1) 代码
    if not main_py.is_file():
        raise SystemExit("缺少 %s" % main_py)
    source = main_py.read_text(encoding="utf-8")
    patched, applied, skipped = patch_source(source)
    print("\n[代码] %s" % ("无变化" if patched == source else "需要更新"))
    for name in applied:
        print("   + %s" % name)
    for name in skipped:
        print("   = %s（已是最新）" % name)

    launcher_py = directory / "plan_a_launcher.py"
    launcher_src, launcher_new = "", ""
    if launcher_py.is_file():
        launcher_src = launcher_py.read_text(encoding="utf-8")
        launcher_new, l_applied, l_skipped = patch_launcher(launcher_src)
        print("\n[启动器] %s" % ("无变化" if launcher_new == launcher_src else "需要更新"))
        for name in l_applied:
            print("   + %s" % name)
        for name in l_skipped:
            print("   = %s（已是最新）" % name)
    else:
        print("\n[启动器] 找不到 plan_a_launcher.py，跳过")

    # 2) 状态
    state_text = None
    notes = []
    if state_path.is_file():
        raw = state_path.read_text(encoding="utf-8")
        state = json.loads(raw)
        repaired, notes = repair_state(state)
        state_text = json.dumps(repaired, ensure_ascii=False, indent=2) + "\n"
        print("\n[状态]")
        for note in notes:
            print("   - %s" % note)
    else:
        print("\n[状态] 没有状态文件，跳过回退（代码补丁仍会安装）")

    if args.dry_run:
        print("\n--dry-run：未写入任何文件。")
        return 0

    # 3) 落盘（先备份）
    if patched != source:
        print("\n  备份 %s → %s" % (main_py.name, backup(main_py).name))
        atomic_write(main_py, patched)
    if launcher_new and launcher_new != launcher_src:
        print("  备份 %s → %s" % (launcher_py.name, backup(launcher_py).name))
        atomic_write(launcher_py, launcher_new)
    if state_text is not None:
        print("  备份 %s → %s" % (state_path.name, backup(state_path).name))
        atomic_write(state_path, state_text)
    marker = state_path.with_suffix(".strip-pending")
    if marker.exists():
        marker.unlink()
        print("  已删除残留标记 %s" % marker.name)

    # 4) 自检
    if not args.skip_self_test:
        print("\n[自检]")
        try:
            for line in self_test(directory, state_path):
                print("   ✓ %s" % line)
        except Exception as exc:  # noqa: BLE001
            print("   [X] 自检失败：%s" % exc)
            print("       用 --revert 还原后重试。")
            return 1

    print("\n完成。现在双击 06_第三步_去掉30GB只留Ultra.bat，别名输入 %s。" % (alias or "voxi1"))
    print("收银台里应只列出 Google AI Ultra；确认后脚本才会回查。")
    print("如果这次又停在「待核验」（上次提交过但没生效），改双击 06b_第三步_再提交一次.bat。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
