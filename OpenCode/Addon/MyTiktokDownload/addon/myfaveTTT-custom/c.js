const e=new BroadcastChannel(`myfaveTTT:params-guard`);chrome.runtime.onMessage.addListener(function(t,n,r){if(n.id!==chrome.runtime.id||!t||typeof t!=`object`)return;let i=t;i.type===`myfaveTTT:params-guard:capture`&&typeof i.id==`string`&&typeof i.url==`string`&&(e.postMessage({type:i.type,id:i.id,url:i.url}),r())});function t(){return location.hostname!==`www.tiktok.com`||self!==top?!1:([`/`,`/explore`,`/foryou`].includes(location.pathname)||location.pathname.startsWith(`/@`))}t()&&(r(),n());function n(){let e=document.createElement(`aside`);e.id=`myfaveTTT-container`;let t=document.createElement(`iframe`);t.src=chrome.runtime.getURL(`rl.html`),t.name=`sidebarTTT`,t.id=`myfaveTTT`,e.appendChild(t),document.body.classList.add(`pushed-by-myfaveTTT`),document.body.prepend(e)}function r(){let e=document.createElement(`script`);e.src=chrome.runtime.getURL(`s.js`),e.type=`module`,document.head.appendChild(e)}
// Relay between page (s.js) and MV3 Service Worker (b.js) + Persistent Keep-Alive Port
let __tttKaPort = null;
let __tttKaWanted = false;
let __tttKaPingTimer = null;

function __tttEnsureKaPort(){
  if(!__tttKaWanted){
    if(__tttKaPingTimer){ clearInterval(__tttKaPingTimer); __tttKaPingTimer = null; }
    if(__tttKaPort){
      try { __tttKaPort.disconnect(); } catch(_){}
      __tttKaPort = null;
    }
    return;
  }
  if(__tttKaPort) return;
  try {
    const p = chrome.runtime.connect({ name: 'myfaveTTT_keepalive' });
    __tttKaPort = p;
    p.onMessage.addListener(function(){});
    p.onDisconnect.addListener(function(){
      if(__tttKaPort === p) __tttKaPort = null;
      if(__tttKaWanted){
        setTimeout(__tttEnsureKaPort, 1000);
      }
    });
    if(!__tttKaPingTimer){
      __tttKaPingTimer = setInterval(function(){
        if(__tttKaPort){
          try { __tttKaPort.postMessage({ type: 'ka_client_ping', ts: Date.now() }); } catch(_){}
        } else if(__tttKaWanted){
          __tttEnsureKaPort();
        }
      }, 15000);
    }
  } catch(_){}
}

window.addEventListener('message', function(evt){
  if(!evt || !evt.data || typeof evt.data !== 'object') return;
  const d = evt.data;

  if(d.type === 'myfaveTTT:keepalive_set'){
    __tttKaWanted = !!d.active;
    __tttEnsureKaPort();
    window.postMessage({ type: 'myfaveTTT:keepalive_ack', active: __tttKaWanted }, '*');
    return;
  }

  if(d.type === 'myfaveTTT:get_cookies'){
    chrome.runtime.sendMessage({ type: 'GET_TIKTOK_COOKIES' }, function(res){
      window.postMessage({ type: 'myfaveTTT:cookies_result', result: res }, '*');
    });
    return;
  }

  if(d.type === 'myfaveTTT:sw_request' && d.reqId && d.action){
    chrome.runtime.sendMessage({ type: d.action, payload: d.payload || {} }, function(res){
      const err = chrome.runtime.lastError;
      window.postMessage({
        type: 'myfaveTTT:sw_response',
        reqId: d.reqId,
        result: err ? { success: false, error: err.message } : res
      }, '*');
    });
    return;
  }

  if(d.type === 'myfaveTTT:stream_start' && d.streamId && d.url){
    try {
      const port = chrome.runtime.connect({ name: 'myfaveTTT_stream' });
      port.onMessage.addListener(function(msg){
        if(!msg || msg.streamId !== d.streamId) return;
        if(msg.type === 'stream_chunk'){
          window.postMessage({ type: 'myfaveTTT:stream_chunk', streamId: d.streamId, b64: msg.b64 }, '*');
        } else if(msg.type === 'stream_end'){
          window.postMessage({ type: 'myfaveTTT:stream_end', streamId: d.streamId, success: msg.success, error: msg.error }, '*');
          try { port.disconnect(); } catch(_){}
        }
      });
      port.postMessage({ streamId: d.streamId, url: d.url, referer: d.referer || 'https://www.tiktok.com/' });
    } catch(err){
      window.postMessage({ type: 'myfaveTTT:stream_end', streamId: d.streamId, success: false, error: String(err && err.message || err) }, '*');
    }
  }
});
