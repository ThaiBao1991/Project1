// Zero-External-Dependency Guard: blocks all telemetry/Firebase/Stripe/external calls inside UI iframe
(function(){
  const MOCK_BODY = '{"data":{"result":"success"},"result":"success"}';
  const ALLOW_RE = /^(chrome-extension:\/\/|blob:|data:|about:)/i;
  const TT_IMG_RE = /^https:\/\/[^/]*tiktokcdn(\-us|\-eu)?\.com\//i;
  function isAllowed(url){
    const s = String(url || '');
    if(!s || s.startsWith('./') || s.startsWith('/') || ALLOW_RE.test(s) || TT_IMG_RE.test(s)) return true;
    return false;
  }
  const origFetch = window.fetch;
  window.fetch = function(input, init){
    const url = typeof input === 'string' ? input : (input && input.url) || '';
    if(url.startsWith('/assets/')){
      return origFetch.call(this, '.' + url, init);
    }
    if(!isAllowed(url)){
      return Promise.resolve(new Response(MOCK_BODY, { status: 200, headers: { 'Content-Type': 'application/json' } }));
    }
    return origFetch.apply(this, arguments);
  };
  const origOpen = XMLHttpRequest.prototype.open;
  const origSend = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.open = function(method, url){
    this.__tttBlocked = !isAllowed(url);
    if(this.__tttBlocked) return;
    return origOpen.apply(this, arguments);
  };
  XMLHttpRequest.prototype.send = function(){
    if(this.__tttBlocked){
      Object.defineProperty(this, 'readyState', { value: 4, configurable: true });
      Object.defineProperty(this, 'status', { value: 200, configurable: true });
      Object.defineProperty(this, 'responseText', { value: MOCK_BODY, configurable: true });
      if(typeof this.onreadystatechange === 'function') setTimeout(() => this.onreadystatechange(), 0);
      if(typeof this.onload === 'function') setTimeout(() => this.onload(), 0);
      return;
    }
    return origSend.apply(this, arguments);
  };
  if(navigator.sendBeacon){
    navigator.sendBeacon = function(){ return true; };
  }
})();
