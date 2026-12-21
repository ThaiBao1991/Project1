const e=new BroadcastChannel(`myfaveTTT`),t=new BroadcastChannel(`myfaveTTT:params-guard`);function n(e){return window.__tttUnthrottledSleep?window.__tttUnthrottledSleep(e):new Promise(t=>{setTimeout(()=>{t(e)},e)})}function r(e){let t=5e3,n={cap:t/5,nextToBuy:`increase "likes" limit: from ${t/5} to ${t}`,lineItemDescription:`"Permanently allow downloading up to ${t} MP4s from [Likes]"`};if(e===0)return n;let r=t*e,i=r+t;return{cap:r,nextToBuy:`increase "likes" limit: from ${r} to ${i}`,lineItemDescription:`"Permanently allow downloading up to ${i} MP4s from [Likes]"`}}const i={Dt:!0,fe:'*',it:!1,z:!0,$e:!0,je:{start:0,end:0},Ct:!0,mt:!1,ht:!0,Ge:!1,Ue:!1},a={We:!1,Re:!1,get xt(){return this.We||this.Re}};function o(e,t){try{if(e===20){window.__tttIsDownloading=!0;window.__tttSyncKeepAlive&&window.__tttSyncKeepAlive();window.__renderMiniBadge&&window.__renderMiniBadge();}else if(e===10||e===18||e===54||(e===24&&String(t).startsWith('done'))||(e===41&&t&&t.subView==='done')){window.__tttIsDownloading=!1;window.__tttSyncKeepAlive&&window.__tttSyncKeepAlive();window.__renderMiniBadge&&window.__renderMiniBadge();}let el=document.getElementById('myfaveTTT');let win=(el&&el.contentWindow)||window.frames['sidebarTTT']||window.frames['sidebar']||window;win.postMessage({direction:2,type:e,payload:t},'*');}catch(_e){}}const s=o;function c(e,t){if(e===`is_resync_ready`){W.pt(`2.3.8-offline`);return;}if(e===`please_resync_this_video`&&t){M.dt(t.tempStorageKey,t.arrayBuffer);return;}}function l(t,n){e.postMessage({type:t,payload:n})}async function u(e){return(await e.keys().next()).done===!0}async function d(e,t,n=!0){try{let r=t.split(`/`),i=e;for(let e of r)i=await i.getDirectoryHandle(e,{create:n});return i}catch(e){throw D(e,`gfh23`),e}}async function f(e,t,n=!0){try{let r=t.split(`/`),i=r.pop(),a=e;for(let e of r)a=await a.getDirectoryHandle(e,{create:!0});return await a.getFileHandle(i,{create:n})}catch(e){if(e.name===`NotFoundError`&&!n)return;throw D(e,`gfh29`),e}}async function p(e,t){let n=await e.createWritable();await n.write(t),await n.close()}async function m(e,t){let n=await f(e,t,!1);if(n)return await(await n.getFile()).text()}async function h(e){return await(await e.getFile()).arrayBuffer()}async function g(e,t,n){if(n){let n=(await e.getFile()).stream(),r=await t.createWritable();await n.pipeTo(r),`${e.name}${t.name}`;return}if(!n){let n=await h(e);`${e.name}`,p(t,n).then(()=>{`${t.name}`})}}async function _(e,t){await e.removeEntry(t)}const v={O:!1};async function ee(){let e=await d(T.a,`data/.appdata`);async function t(t,n){let r=await f(e,t,!1);if(!r){`${t}`;return}`${t}${n}`,await g(r,await f(e,n),`patiently`),`${t}`,await _(e,t)}await Promise.allSettled([t(`db.js`,`db_likes.js`),t(`dba.js`,`db_authors.js`),t(`dbf.js`,`db_following.js`),t(`dbv.js`,`db_videos.js`),t(`dbvd.js`,`db_texts.js`),t(`dbb.js`,`db_bookmarked.js`)])}async function te(){v.O&&(v.O=!1,await ee())}const ne=(e,t)=>t.some(t=>e instanceof t);let re,ie;function ae(){return re||=[IDBDatabase,IDBObjectStore,IDBIndex,IDBCursor,IDBTransaction]}function oe(){return ie||=[IDBCursor.prototype.advance,IDBCursor.prototype.continue,IDBCursor.prototype.continuePrimaryKey]}const se=new WeakMap,ce=new WeakMap,le=new WeakMap;function ue(e){let t=new Promise((t,n)=>{let r=()=>{e.removeEventListener(`success`,i),e.removeEventListener(`error`,a)},i=()=>{t(ge(e.result)),r()},a=()=>{n(e.error),r()};e.addEventListener(`success`,i),e.addEventListener(`error`,a)});return le.set(t,e),t}function de(e){if(se.has(e))return;let t=new Promise((t,n)=>{let r=()=>{e.removeEventListener(`complete`,i),e.removeEventListener(`error`,a),e.removeEventListener(`abort`,a)},i=()=>{t(),r()},a=()=>{n(e.error||new DOMException(`AbortError`,`AbortError`)),r()};e.addEventListener(`complete`,i),e.addEventListener(`error`,a),e.addEventListener(`abort`,a)});se.set(e,t)}let fe={get(e,t,n){if(e instanceof IDBTransaction){if(t===`done`)return se.get(e);if(t===`store`)return n.objectStoreNames[1]?void 0:n.objectStore(n.objectStoreNames[0])}return ge(e[t])},set(e,t,n){return e[t]=n,!0},has(e,t){return e instanceof IDBTransaction&&(t===`done`||t===`store`)||t in e}};function pe(e){fe=e(fe)}function me(e){return oe().includes(e)?function(...t){return e.apply(_e(this),t),ge(this.request)}:function(...t){return ge(e.apply(_e(this),t))}}function he(e){return typeof e==`function`?me(e):(e instanceof IDBTransaction&&de(e),ne(e,ae())?new Proxy(e,fe):e)}function ge(e){if(e instanceof IDBRequest)return ue(e);if(ce.has(e))return ce.get(e);let t=he(e);return t!==e&&(ce.set(e,t),le.set(t,e)),t}const _e=e=>le.get(e);function ve(e,t,{blocked:n,upgrade:r,blocking:i,terminated:a}={}){let o=indexedDB.open(e,t),s=ge(o);return r&&o.addEventListener(`upgradeneeded`,e=>{r(ge(o.result),e.oldVersion,e.newVersion,ge(o.transaction),e)}),n&&o.addEventListener(`blocked`,e=>n(e.oldVersion,e.newVersion,e)),s.then(e=>{a&&e.addEventListener(`close`,()=>a()),i&&e.addEventListener(`versionchange`,e=>i(e.oldVersion,e.newVersion,e))}).catch(()=>{}),s}const ye=[`get`,`getKey`,`getAll`,`getAllKeys`,`count`],be=[`put`,`add`,`delete`,`clear`],xe=new Map;function Se(e,t){if(!(e instanceof IDBDatabase&&!(t in e)&&typeof t==`string`))return;if(xe.get(t))return xe.get(t);let n=t.replace(/FromIndex$/,``),r=t!==n,i=be.includes(n);if(!(n in(r?IDBIndex:IDBObjectStore).prototype)||!(i||ye.includes(n)))return;let a=async function(e,...t){let a=this.transaction(e,i?`readwrite`:`readonly`),o=a.store;return r&&(o=o.index(t.shift())),(await Promise.all([o[n](...t),i&&a.done]))[0]};return xe.set(t,a),a}pe(e=>({...e,get:(t,n,r)=>Se(t,n)||e.get(t,n,r),has:(t,n)=>!!Se(t,n)||e.has(t,n)}));const Ce=[`continue`,`continuePrimaryKey`,`advance`],we={},Te=new WeakMap,Ee=new WeakMap,De={get(e,t){if(!Ce.includes(t))return e[t];let n=we[t];return n||=we[t]=function(...e){Te.set(this,Ee.get(this)[t](...e))},n}};async function*Oe(...e){let t=this;if(t instanceof IDBCursor||(t=await t.openCursor(...e)),!t)return;t=t;let n=new Proxy(t,De);for(Ee.set(n,t),le.set(n,_e(t));t;)yield n,t=await(Te.get(n)||t.continue()),Te.delete(n)}function ke(e,t){return t===Symbol.asyncIterator&&ne(e,[IDBIndex,IDBObjectStore,IDBCursor])||t===`iterate`&&ne(e,[IDBIndex,IDBObjectStore])}pe(e=>({...e,get(t,n,r){return ke(t,n)?Oe:e.get(t,n,r)},has(t,n){return ke(t,n)||e.has(t,n)}}));const Ae=ve(`myfaveTT`,3,{upgrade(e,t,n,r){switch(t){case 0:i();case 1:a();case 2:o()}function i(){e.createObjectStore(`likesCache`),e.createObjectStore(`followingCache`)}function a(){e.createObjectStore(`misc`)}function o(){e.createObjectStore(`following`)}}}),je={async ee(e){try{return await(await Ae).get(`misc`,e)}catch(e){D(e,`Nxn397`,`silently`);return}},async J(e,t){return(await Ae).put(`misc`,t,e)}},Me={rootReadme:``,about_db:``,archiveHtml:``,appJs:``,backupsReadme:``,crswapReadme:``};function Ne(e){Object.assign(Me,e)}async function Pe(e){try{let t=Me[e];if(!t&&(await n(4e3),t=Me[e],!t)){D(Error(`hasn't received ${e}`),`Jsf340`);return}switch(e){case`rootReadme`:await p(await f(T.a,`instruction.txt`),t),_(T.a,`ReadMe.txt`).catch(()=>null);break;case`about_db`:await p(await f(T.a,`data/.appdata/How db works.txt`),t);break;case`archiveHtml`:await p(await f(T.a,`Archive.html`),t);break;case`appJs`:await p(await f(T.a,`data/.appdata/app.js`),t);break;case`backupsReadme`:await p(await f(T.a,`data/.appdata/backups/instructions.txt`),t),_(await d(T.a,`data/.appdata/backups`),`ReadMe.txt`).catch(()=>null);break;case`crswapReadme`:await p(await f(T.a,`data/.appdata/what_is_crswap？.txt`),t)}Me[e]=``}catch(e){throw e.message&&(e.message+=` @ wsa57`),e}}async function Fe(e){try{let t=await d(e,`data/.appdata`),n=await d(t,`backups`),r=await d(n,Le());if(!await u(r))return;let i=[];for await(let e of t.keys()){if(!e.endsWith(`.js`)&&!e.endsWith(`.json`))continue;let n=await f(t,e,!1),a=await f(r,e);i.push(g(n,a))}await Promise.all(i),Pe(`backupsReadme`),O.E?console.debug(`is developer himself, don't delete the oldest backup on a rolling basis`):Ie(n)}catch(e){D(e,`bu43`,`silently`)}}async function Ie(e){let t=[];for await(let n of e.keys())t.push(n);let n=t.filter(e=>/^\d{4}-\d{2}-\d{2}$/.test(e));n.length>10&&await e.removeEntry(n.sort()[0],{recursive:!0})}function Le(){let e=new Date;return`${String(e.getFullYear())}-${String(e.getMonth()+1).padStart(2,`0`)}-${String(e.getDate()).padStart(2,`0`)}`}async function Re(){try{let e=await d(T.a,`data/.appdata`);for await(let t of e.keys())t.endsWith(`.crswap`)&&await e.removeEntry(t),t===`what_is_crswap？.txt`&&await e.removeEntry(t)}catch(e){D(e,`hcf31`,`silently`)}}const y={schemaVersion:8,user:{uid:``,id:``,uniqueId:``,nickname:``},authors:{},videos:{},qualities:{},videoDescriptions:{},likes:{downloadStatus:`unset`,officialList:[],downloaded:new Set,total:0,numDisappeared:0,lastRun:{start:0,finish:0}},bookmarked:{officialList:[],downloaded:new Set,total:0,numDisappeared:0,lastRun:{start:0,finish:0}},following:{officialAuthorList:new Set,started:new Set,notInterested:new Set,authorItems:{},lastRun:{}}},ze=`背𓄹剃`,Be=`⑀⦃`;function Ve(e,t){return t instanceof Set?[...t]:typeof t==`string`?t.replaceAll("`",ze).replaceAll("${",Be):t}function He(e,t){switch(e){case`downloaded`:case`disappeared`:case`notInterested`:case`started`:case`officialAuthorList`:case`inFolder`:if(Array.isArray(t))return new Set(t)}return typeof t==`string`?t.replaceAll(Be,"${").replaceAll(ze,"`"):t}function Ue(e,t){if(t===`db`){let{schemaVersion:t,user:n,likes:r}=e;return JSON.stringify({schemaVersion:t,user:n,likes:r},Ve)}if(t===`dba`)return JSON.stringify(e.authors,Ve);if(t===`dbv`)return JSON.stringify(e.videos);if(t===`dbf`)return JSON.stringify(e.following,Ve);if(t===`dbvd`)return JSON.stringify(e.videoDescriptions,Ve);if(t===`dbb`)return JSON.stringify(e.bookmarked,Ve);if(t===`dbq`)return JSON.stringify(e.qualities);throw Error(`invalid dbName`)}function We(e){let t=JSON.parse(e,He);if(t.schemaVersion&&t.schemaVersion<4&&t.following.downloadLog)for(let[e,n]of Object.entries(t.following.downloadLog))t.following.downloadLog[e]=new Set(n);return t}function Ge(e,t){return`window.${t}=String.raw\``+e+"`;"}function Ke(e){let t=e.indexOf(`{`),n=e.lastIndexOf(`}`)-e.length+1;return e.slice(t,n)}function qe(e,t){return Ge(Ue(e,t),t)}function Je(e){if(e===``)throw Error(`file is empty`);return We(Ke(e))}const Ye=`Expected a function`,Xe=NaN,Ze=/^\s+|\s+$/g,Qe=/^[-+]0x[0-9a-f]+$/i,$e=/^0b[01]+$/i,et=/^0o[0-7]+$/i,tt=parseInt,nt=typeof global==`object`&&global&&global.Object===Object&&global,rt=typeof self==`object`&&self&&self.Object===Object&&self,it=nt||rt||Function(`return this`)(),at=Object.prototype.toString,ot=Math.max,st=Math.min,ct=function(){return it.Date.now()};function lt(e,t,n){let r,i,a,o,s,c,l=0,u=!1,d=!1,f=!0;if(typeof e!=`function`)throw TypeError(Ye);t=pt(t)||0,ut(n)&&(u=!!n.leading,d=`maxWait`in n,a=d?ot(pt(n.maxWait)||0,t):a,f=`trailing`in n?!!n.trailing:f);function p(t){let n=r,a=i;return r=i=void 0,l=t,o=e.apply(a,n),o}function m(e){return l=e,s=setTimeout(_,t),u?p(e):o}function h(e){let n=e-c,r=e-l,i=t-n;return d?st(i,a-r):i}function g(e){let n=e-c,r=e-l;return c===void 0||n>=t||n<0||d&&r>=a}function _(){let e=ct();if(g(e))return v(e);s=setTimeout(_,h(e))}function v(e){return s=void 0,f&&r?p(e):(r=i=void 0,o)}function ee(){s!==void 0&&clearTimeout(s),l=0,r=c=i=s=void 0}function te(){return s===void 0?o:v(ct())}function ne(){let e=ct(),n=g(e);if(r=arguments,i=this,c=e,n){if(s===void 0)return m(c);if(d)return s=setTimeout(_,t),p(c)}return s===void 0&&(s=setTimeout(_,t)),o}return ne.cancel=ee,ne.flush=te,ne}function b(e,t,n){let r=!0,i=!0;if(typeof e!=`function`)throw TypeError(Ye);return ut(n)&&(r=`leading`in n?!!n.leading:r,i=`trailing`in n?!!n.trailing:i),lt(e,t,{leading:r,maxWait:t,trailing:i})}function ut(e){let t=typeof e;return!!e&&(t==`object`||t==`function`)}function dt(e){return!!e&&typeof e==`object`}function ft(e){return typeof e==`symbol`||dt(e)&&at.call(e)==`[object Symbol]`}function pt(e){if(typeof e==`number`)return e;if(ft(e))return Xe;if(ut(e)){let t=typeof e.valueOf==`function`?e.valueOf():e;e=ut(t)?t+``:t}if(typeof e!=`string`)return e===0?e:+e;e=e.replace(Ze,``);let t=$e.test(e);return t||et.test(e)?tt(e.slice(2),t?2:8):Qe.test(e)?Xe:+e}function mt(e,t){return new ReadableStream({start(t){t.enqueue(e),t.close()}}).pipeThrough(t)}function ht(e){let t=mt(new TextEncoder().encode(e),new CompressionStream(`gzip`));return new Response(t).arrayBuffer()}async function gt(e){let t=mt(e,new DecompressionStream(`gzip`));return new Response(t).text()}async function _t(e){let t=new File([e],`temp.bin`,{type:`application/octet-stream`});return new Promise(function(e,n){let r=new FileReader;r.onload=function(){let t=r.result,i=`;base64,`;if(typeof t!=`string`||!t.startsWith(`data:`)||!t.includes(i)){n(Error(`FileReader did not return a Base64 data URL.`));return}e(t.slice(t.indexOf(i)+8))},r.onerror=function(){n(r.error??Error(`FileReader could not encode the data.`))},r.onabort=function(){n(new DOMException(`Base64 encoding was aborted.`,`AbortError`))},r.readAsDataURL(t)})}const vt=typeof Uint8Array>`u`?[]:new Uint8Array(256);for(let e=0;e<64;e++)vt[`ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/`.charCodeAt(e)]=e;function yt(e){let t=e.length*.75,n=e.length,r,i=0,a,o,s,c;e[e.length-1]===`=`&&(t--,e[e.length-2]===`=`&&t--);let l=new ArrayBuffer(t),u=new Uint8Array(l);for(r=0;r<n;r+=4)a=vt[e.charCodeAt(r)],o=vt[e.charCodeAt(r+1)],s=vt[e.charCodeAt(r+2)],c=vt[e.charCodeAt(r+3)],u[i++]=a<<2|o>>4,u[i++]=(o&15)<<4|s>>2,u[i++]=(s&3)<<6|c&63;return l}async function bt(e){let t=await ht(e);return typeof Uint8Array.prototype.toBase64==`function`?new Uint8Array(t).toBase64():_t(t)}async function xt(e){return gt(typeof Uint8Array.fromBase64==`function`?Uint8Array.fromBase64(e).buffer:yt(e))}function St(e,t){return t instanceof Set?[...t]:t}function Ct(e,t){switch(e){case`downloaded`:case`disappeared`:case`notInterested`:case`started`:case`officialAuthorList`:case`inFolder`:if(Array.isArray(t))return new Set(t)}return t}function wt(e,t){if(t===`db`){let{schemaVersion:t,user:n,likes:r}=e;return JSON.stringify({schemaVersion:t,user:n,likes:r},St)}if(t===`dba`)return JSON.stringify(e.authors);if(t===`dbv`)return JSON.stringify(e.videos);if(t===`dbf`)return JSON.stringify(e.following,St);if(t===`dbvd`)return JSON.stringify(e.videoDescriptions);if(t===`dbb`)return JSON.stringify(e.bookmarked,St);if(t===`dbq`)return JSON.stringify(e.qualities);throw Error(`invalid dbName`)}function Tt(e){let t=JSON.parse(e,Ct);if(t.schemaVersion&&t.schemaVersion<4&&t.following.downloadLog)for(let[e,n]of Object.entries(t.following.downloadLog))t.following.downloadLog[e]=new Set(n);return t}function Et(e,t){return`window.${t}_base64="${e}";`}function Dt(e){let t=e.indexOf(`"`),n=e.lastIndexOf(`"`);return e.slice(t+1,n)}async function Ot(e){return Tt(await xt(e))}async function kt(e,t){return Et(await bt(wt(e,t)),t)}async function x(e){if(e===``)throw Error(`file is empty`);return e.substring(0,100).includes(`String.raw`)?Je(e):await Ot(Dt(e))}const S={db:{modified:!1,writing:!1},dba:{modified:!1,writing:!1},dbv:{modified:!1,writing:!1},dbvd:{modified:!1,writing:!1},dbf:{modified:!1,writing:!1},dbb:{modified:!1,writing:!1},dbq:{modified:!1,writing:!1}};function C(e){e===`mainOrLikes`&&(S.db.modified=!0),e===`authors`&&(S.dba.modified=!0),e===`videos`&&(S.dbv.modified=!0),e===`videoDescriptions`&&(S.dbvd.modified=!0),e===`following`&&(S.dbf.modified=!0),e===`bookmarked`&&(S.dbb.modified=!0),e===`qualities`&&(S.dbq.modified=!0)}const At={db:`db_likes`,dba:`db_authors`,dbv:`db_videos`,dbvd:`db_texts`,dbf:`db_following`,dbb:`db_bookmarked`,dbq:`db_qualities`},w=e=>async(t,n)=>{if(!S[e].writing&&S[e].modified)try{S[e].writing=!0;do`${At[e]}`,S[e].modified=!1,await p(await f(n,`data/.appdata/${At[e]}.js`),await(O.u.preferences.usePlainTextDb?qe:kt)(t,e));while(S[e].modified);S[e].modified=!1}catch(t){S[e].modified=!0,D(t,`Vsg140`,`silently`)}finally{S[e].writing=!1}},jt=b(w(`db`),5e3),Mt=b(w(`dba`),5e3),Nt=b(w(`dbv`),5e3),Pt=b(w(`dbvd`),5e3),Ft=b(w(`dbf`),5e3),It=b(w(`dbb`),5e3),Lt=b(w(`dbq`),5e3);function Rt(e,t){if(O.E&&i.Ct){qt(e,t);return}Nt(e,t),Pt(e,t),jt(e,t),Mt(e,t),Ft(e,t),It(e,t),Lt(e,t)}function zt(e,t){let n,r=b(async function(i,a){if(S[e].writing||!S[e].modified)return;n!==void 0&&(clearTimeout(n),n=void 0),S[e].writing=!0,S[e].modified=!1;let o=!1;console.debug(`slowly`,`write to ${At[e]}.js`);try{await p(await f(a,`data/.appdata/${At[e]}.js`),await(O.u.preferences.usePlainTextDb?qe:kt)(i,e)),o=!0}catch(t){S[e].modified=!0,D(t,`Txk898`,`silently`)}finally{S[e].writing=!1,o&&S[e].modified&&(n=setTimeout(function(){n=void 0,r(i,a)},t))}},t);return r}const Bt=zt(`db`,4e4),Vt=zt(`dba`,45e3),Ht=zt(`dbv`,5e4),Ut=zt(`dbvd`,55e3),Wt=zt(`dbf`,6e4),Gt=zt(`dbb`,35e3),Kt=zt(`dbq`,6e4);function qt(e,t){Ht(e,t),Ut(e,t),Bt(e,t),Vt(e,t),Wt(e,t),Gt(e,t),Kt(e,t)}function Jt(e){return e.schemaVersion>=8?!1:(e.schemaVersion===1&&Yt(e),e.schemaVersion===2&&Xt(e),e.schemaVersion===3&&Zt(e),e.schemaVersion===4&&Qt(e),e.schemaVersion===5&&$t(e),e.schemaVersion===6&&en(e),e.schemaVersion===7&&tn(e),!0)}function Yt(e){e.schemaVersion=2,e.likes.total=0,e.likes.numDisappeared=0}function Xt(e){e.schemaVersion=3,e.likes.lastRun.start=e.likes.lastRun.start||e.likes.lastRun.collect||0,delete e.likes.lastRun.collect,e.likes.lastRun.finish=e.likes.lastRun.finish||e.likes.lastRun.download||0,delete e.likes.lastRun.download,Object.values(e.following.lastRun).forEach(e=>{e.start=e.start||e.scroll||0,delete e.scroll,e.finish=e.finish||e.download||0,delete e.download,e.bottom=e.bottom||e.finish||0})}function Zt(e){e.schemaVersion=4,e.following.authorItems||={},e.following.downloadLog&&(Object.entries(e.following.downloadLog).forEach(([t,n])=>{e.following.authorItems[t]={inFolder:n,disappeared:new Set}}),delete e.following.downloadLog)}function Qt(e){e.schemaVersion=5,e.videoDescriptions=Object.fromEntries(Object.entries(e.videos).map(([e,t])=>[e,t.desc])),Object.values(e.videos).forEach(e=>delete e.desc)}function $t(e){e.schemaVersion=6,C(`mainOrLikes`),C(`authors`),C(`videos`),C(`videoDescriptions`),C(`following`)}function en(e){e.schemaVersion=7,e.bookmarked=structuredClone(y.bookmarked),C(`bookmarked`)}function tn(e){e.schemaVersion=8,e.qualities={},C(`mainOrLikes`),C(`qualities`)}function nn(e,t){return t instanceof Set?[...t]:t}let rn=!1;async function an(e,t){if(!rn){rn=!0;try{let n={...e};n.user={...e.user},delete n.user.uid,await p(await f(t,`data/.appdata/facts.json`),JSON.stringify(n,nn))}catch(e){D(e,`Ttm367`,`silently`)}finally{rn=!1}}}const T=new class{constructor(){this.a=null,this.e=null}async _e(e,t){this.a=e,this.e=t,window.__tttWriteBridgeSessionMarker&&window.__tttWriteBridgeSessionMarker(e),await j._e(e),Re(),await Fe(e),Pe(`archiveHtml`),Pe(`about_db`),Pe(`appJs`),Pe(`rootReadme`),await te(),Jt(t)&&await this.m(),je.J(`archiveFolderHandle`,e)}async catchUp(){C(`videos`),await this.m()}async m(){try{if(!this.e||!this.a)return;Rt(this.e,this.a)}catch(e){D(e,`a42`)}}X(){window.__tttIsDownloading=!1;window.__tttSyncKeepAlive&&window.__tttSyncKeepAlive();window.__renderMiniBadge&&window.__renderMiniBadge();j.at(),an(this.e,this.a)}},E={f:0,de(e=``){`${e}`,this.f++,T.catchUp(),T.X(),s(45,!1),s(46,!1)},t(e,t=``){let n=e!==this.f;return n&&`${t}`,n}},on={$(){document.documentElement.style.pointerEvents=``,document.documentElement.style.overflow=``},nt(){document.documentElement.style.overflow=`hidden`,document.documentElement.style.pointerEvents=`none`,document.querySelector(`aside#myfaveTTT-container`).style.pointerEvents=`auto`}};function sn(e,t,n){o(1,{err:e,location:t,silently:n})}const cn=b(sn,500);function D(e,t,n){try{window.__tttOnErr&&window.__tttOnErr(t,e&&e.message||String(e))}catch(_){}var isAutoSkip=(typeof window!=='undefined'&&window.__tttAutoSkip!==false);var isDlOrFetchErr=['bi60','bi63','bi127','bi130','doa22','Shc782','ll107','dfo96','Mar695','Xjo996','Qot679','Ifw969','Chv322','Jsy087','ll88','Qkc489','Knl767','Zeu868','Cpq844','Vxc172','va38','Mxt490','Pas722','Yer603','Jsn482'].indexOf(t)>=0;if(isAutoSkip||isDlOrFetchErr){return;}n?cn(e,t,n):(sn(e,t,n),E.de(`because of error @ ${t}`),i.z||on.$())}const O=new class{constructor(){this.u={behavior:{hasCreatedArchiveFolder:!0,runs:1,rated:5},unlocks:{likeLevel:100,followingLevel:100,authorsBought:99999,hasWantedToGoOver50:!0,referred:[]},referrals:{hasManuallyConsumedReferrals:!0,referredBy:`self`,referred:[]},preferences:{bottomNoMoreOftenThanDays:0,rightClick:!1,downloadBestQuality:!0,allowUpgradeExistingMp4Quality:!1,skipVideosLongerThanMinutes:{liked:180,bookmarked:180,following:180}},stripe:{customerId:`pro`,subscriptionId:`unlimited`}},this.E=!1}J(e){this.u=e,e?.profile?.uid?.includes(`bt5AXaQ7rN`)&&(this.E=!0)}};function ln(){return 99999999}let k,un=Promise.resolve();function A(){return i.Ue&&O.E}function dn(e){return e.trim().length>0&&![`__proto__`,`constructor`,`prototype`].includes(e)}function fn(e){return typeof e==`object`&&!!e&&!Array.isArray(e)}function pn(e){return fn(e)&&Object.entries(e).every(function([e,t]){return dn(e)&&(typeof t==`number`?Number.isSafeInteger(t)&&t>=0:pn(t))})}async function mn(e){try{let t=await(await(await e.getDirectoryHandle(`data`,{create:!1})).getDirectoryHandle(`.appdata`,{create:!1})).getFileHandle(`counter.json`,{create:!1}),n=JSON.parse(await(await t.getFile()).text());if(!fn(n)||!Object.entries(n).every(function([e,t]){return/^\d{4}-\d{2}-\d{2}$/.test(e)&&pn(t)}))throw Error(`counter.json has an unsupported shape.`);return n}catch(e){if(e.name===`NotFoundError`)return{};throw e}}function hn(e){e.timer!==void 0&&clearTimeout(e.timer),e.timer=void 0}function gn(e){if(!A()||e.retired||e.writing||e.timer!==void 0||e.revision===e.writtenRevision)return;let t=Math.max(0,e.lastAttempt+6e4-Date.now());t===0?_n(e):e.timer=setTimeout(function(){e.timer=void 0,_n(e)},t)}function _n(e){if(e.writing)return e.writing;if(!A()||e.retired||e.revision===e.writtenRevision)return Promise.resolve();hn(e);let t=e.revision,n=JSON.stringify(e.data,null,2);return e.lastAttempt=Date.now(),e.writing=Promise.resolve().then(async function(){try{await p(await(await(await e.root.getDirectoryHandle(`data`,{create:!0})).getDirectoryHandle(`.appdata`,{create:!0})).getFileHandle(`counter.json`,{create:!0}),n),e.writtenRevision=t}catch(e){console.warn(`Could not write counter.json; local counts remain pending.`,e)}finally{e.writing=void 0,gn(e)}}),e.writing}async function vn(e){for(hn(e);A()&&!e.retired&&e.revision!==e.writtenRevision;){let t=e.writtenRevision;if(await _n(e),hn(e),e.writtenRevision===t)break}gn(e)}function yn(e,t=!1){return un=un.then(async function(){if(t&&k)return;let n=k;if(k=void 0,n&&(await vn(n),n.retired=!0,hn(n)),A())try{let t=await mn(e);if(!A())return;k={root:e,data:t,revision:0,writtenRevision:0,lastAttempt:-1/0,retired:!1}}catch(e){console.warn(`Could not load counter.json; local counting is disabled for this archive session.`,e)}}),un}function bn(...e){let t=k;if(A()&&t)try{if(e.length===0||!e.every(dn))throw Error(`A counter needs a nonempty event path without reserved property names.`);let n=new Date,r=`${n.getFullYear()}-${String(n.getMonth()+1).padStart(2,`0`)}-${String(n.getDate()).padStart(2,`0`)}`,i=t.data[r]??{},a=i;for(let t of e.slice(0,-1)){let e=Object.hasOwn(a,t)?a[t]:void 0;if(typeof e==`number`)throw Error(`Counter path collides with an existing number: ${t}`);let n=e??{};a[t]=n,a=n}let o=e[e.length-1],s=Object.hasOwn(a,o)?a[o]:void 0;if(s!==void 0&&typeof s!=`number`)throw Error(`Counter path collides with an existing group: ${o}`);let c=(s??0)+1;if(!Number.isSafeInteger(c))throw Error(`Counter exceeds the safe integer range.`);a[o]=c,t.data[r]=i,t.revision++,e.join(` > `),gn(t)}catch(e){console.warn(`Could not increment local counter.`,e)}}async function xn(){k&&await vn(k)}const j={_e:yn,ct(e){return yn(e,!0)},get q(){return A()&&k!==void 0},ne:bn,at:xn};let Sn=0;const Cn=new Map;let wn=0;function Tn(e){let t=``;for(let n=e;n>0;n=Math.floor((n-1)/26))t=String.fromCharCode(97+(n-1)%26)+t;return t}async function En(e){Sn++;try{return await e()}finally{Sn--}}function Dn(e){let t=Cn.get(e);if(t)return Cn.delete(e),clearTimeout(t.timer),t}function On(e,t){let n=Dn(e);n&&n.reject(t)}function kn(e){let t=Cn.get(e);t?.cover&&(t.coverOnly||t.video)&&(Dn(e),t.resolve())}function An(e,t,n,r){let i=`${e}:assets:${Tn(++wn)}`;return new Promise(function(e,a){let o={coverOnly:n,timer:setTimeout(function(){On(i,Error(`Downloading assets took over 120 seconds.`))},12e4),resolve(){e(r(o))},reject:a};Cn.set(i,o);try{Promise.resolve(t(i)).catch(function(e){On(i,e)})}catch(e){On(i,e)}})}const M={tt(e,t){return An(e,t,!1,function(e){return{cover:e.cover,video:e.video}})},et(e,t){return An(e,t,!0,function(e){return e.cover})},Ke(e,t){let n=Cn.get(e);if(n){if(!t.byteLength)return On(e,Error(`Downloaded cover is empty.`));n.cover=t,kn(e)}},dt(e,t){let n=Cn.get(e);if(n){if(!t.byteLength)return On(e,Error(`Remuxed MP4 is empty.`));n.video=t,kn(e)}},ge(e){On(e,Error(`Downloading the cover or MP4 failed.`))}},jn={d(e,t){o(2,{event:e,params:t})}},N={H:`initial`,Tt:{},wt:{},c:{s:{Le:``,qe:``,Ye:0,v:!1},C:{Pe:``,te:!1,ve:!1}},Me:{},I:0,ze:0,Z:0,pe:new Set};function Mn(){let e=new Set([`project`]),t=Object.fromEntries(Object.entries(window).filter(([e,t])=>!!isNaN(Number(e)))),n=JSON.stringify(t,function(t,n){try{return e.has(t)?void 0:Array.isArray(n)||Nn(n)?n:typeof n==`string`?n.substring(0,30):typeof n==`number`?n:void 0}catch{return}});return JSON.parse(n)}function Nn(e){if(!Pn(e))return!1;let t=Object.getPrototypeOf(e);return t===Object.prototype||t===null}function Pn(e){return Fn(e)===`[object Object]`}function Fn(e){return Object.prototype.toString.call(e)}const P={i:{extensionVersion:`1.12.84`,W:[],h:[],Ie:`unset`,parsedScriptTags:`unset`,everythingFromWindow:`unset`,fetchSelfResult:`unset`},async bt(){await n(3e3);try{this.i.everythingFromWindow=Mn()}catch(e){this.i.everythingFromWindow={err_serializing_window:e?.message},D(e,`Omf364`,`silently`)}o(34,{fatalErrors:this.i.W,benignErrors:this.i.h,gotValuesFrom:this.i.Ie,everything:JSON.stringify(this.i)})}};async function F(e,t){if(!e)return{json:{},err:Error(`${t} no response at all`)};let n=e.ok,r=e.status,i=e.headers.get(`Content-Type`),a=e.headers.get(`content-length`),o=``,s=t;if(!n)s+=JSON.stringify({statusCode:r});else if(a===`0`)s+=JSON.stringify({statusCode:r,mime:i,contentLength:a});else if(i?.includes(`text`))o=await e.text(),s+=JSON.stringify({statusCode:r,mime:i,contentLength:a,content:o});else if(!i||!i?.includes(`application/json`))s+=JSON.stringify({statusCode:r,mime:i,contentLength:a});else try{return o=await e.text(),{json:JSON.parse(o),err:null}}catch{s+=JSON.stringify({statusCode:r,mime:i,contentLength:a,content:o})}return{json:{},err:Error(s)}}const I={},L={},In={};function R(e){try{let t=document.getElementById(e);if(!t)return null;let n=t?.textContent;return n?JSON.parse(n):null}catch(t){return D(t,`Wfi656_${e}`,`silently`),null}}async function Ln(){function e(){return!!(I.wid&&I.region&&I.language)}try{if(Object.assign(I,window.SIGI_STATE?.AppContext?.appContext),e())return z.l.appContext=`window.sigi`;if(P.i.h.push(`window.sigi has no appContext`),Object.assign(I,R(`SIGI_STATE`)?.AppContext?.appContext),e())return z.l.appContext=`sigi_script_tag`;P.i.h.push(`sigi_script_tag has no appContext`);let t=0;for(;t<3;){if(t++,Object.assign(I,window.__$UNIVERSAL_DATA$__?.__DEFAULT_SCOPE__?.[`webapp.app-context`]),e())return z.l.appContext=`window.universal_data`;await n(1e3)}if(P.i.h.push(`window.universal_data has no appContext`),Object.assign(I,R(`__UNIVERSAL_DATA_FOR_REHYDRATION__`)),e())return z.l.appContext=`universal_data_script_tag`;P.i.h.push(`universal_data_script_tag has no appContext`);let{err:r,json:i}=await F(await fetch(`/node-webapp/api/common-app-context`,{credentials:`include`}),`Ycy694`);if(r)throw r;if(i.statusCode===0){if(Object.assign(I,i),P.i.fetchSelfResult=i,e())return z.l.appContext=`fetched`;P.i.W.push(`fetch_self returned no appContext`)}else P.i.W.push(`error inside fetch_self json`);z.l.appContext=`failed`,z.r=`error`}catch(e){P.i.W.push(`Voq363: ${e.message}`),z.l.appContext=`failed`,z.r=`error`}}function Rn(){function e(){return!!L.os}if(Object.assign(L,window.SIGI_STATE?.BizContext?.bizContext),e())return z.l.bizContext=`window.sigi`;if(P.i.h.push(`window.sigi has no bizContext`),Object.assign(L,R(`SIGI_STATE`)?.BizContext?.bizContext),e())return z.l.bizContext=`sigi_script_tag`;if(P.i.h.push(`sigi_script_tag has no bizContext`),Object.assign(L,window.__$UNIVERSAL_DATA$__?.__DEFAULT_SCOPE__?.[`webapp.biz-context`]),e())return z.l.bizContext=`window.universal_data`;if(P.i.h.push(`window.universal_data has no bizContext`),Object.assign(L,R(`__UNIVERSAL_DATA_FOR_REHYDRATION__`)),e())return z.l.bizContext=`universal_data_script_tag`;P.i.h.push(`universal_data_script_tag has no bizContext`),z.l.bizContext=`failed`}function zn(){function e(){return!!(In.mTApi&&In.rootApi)}if(Object.assign(In,L.domains),e())return z.l.domains=`bizContext`;if(P.i.h.push(`bizContext has no domains`),Object.assign(In,R(`api-domains`)),e())return z.l.domains=`domains_script_tag`;P.i.h.push(`domains_script_tag has no domains`),z.l.domains=`failed`}const z={r:`unset`,async ae(){this.r=`populating`,await Ln(),Rn(),zn(),this.r===`populating`&&(this.r=`done`)},get x(){return{id:I.user?.uid||null,nickname:I.user?.nickName||null,secUid:I.user?.secUid||null,uniqueId:I.user?.uniqueId||null}},get forParams(){let e=navigator.userAgent?.includes(`Mac`)?`mac`:`windows`;return{app_language:I.language,device_id:I.wid,language:I.language,os:L.os||e,priority_region:I.user?.region,region:I.region,webcast_language:I.language,WebIdLastTime:I.webIdCreatedTime,coverFormat:L.videoCoverSettings?.format||2,odinId:I.odinId}},get forEndpoint(){return In},l:{appContext:`unset`,bizContext:`unset`,domains:`unset`},vt(){P.i.Ie=this.l,P.i,this.x,P.i.W?.length!==0&&(P.i.parsedScriptTags={sigi_state:R(`SIGI_STATE`)?.AppContext?.appContext,universal_data:R(`__UNIVERSAL_DATA_FOR_REHYDRATION__`),domains:R(`api-domains`)},P.bt())},_t(){jn.d(`app_context_from`,{status:this.l.appContext}),jn.d(`biz_context_from`,{status:this.l.bizContext}),jn.d(`domains_from`,{status:this.l.domains})}};function Bn(){return{aid:`1988`,app_name:`tiktok_web`,browser_language:navigator.language,browser_name:navigator.appCodeName,browser_online:navigator.onLine,browser_platform:navigator.platform,browser_version:navigator.appVersion,channel:`tiktok_web`,cookie_enabled:navigator.cookieEnabled,device_platform:`web_pc`,focus_state:!0,history_len:window.history.length,is_fullscreen:window.matchMedia(`(display-mode: fullscreen)`).matches,is_page_visible:!0,referer:document.referrer,screen_height:screen.height,screen_width:screen.width,tz_name:Intl.DateTimeFormat().resolvedOptions().timeZone,verifyFp:document.cookie.match(/s_v_web_id=(\w+)/)?.[1],data_collection_enabled:!0,user_is_login:!0,clientABVersions:Vn()}}function Vn(e=!0){let t=window.__$UNIVERSAL_DATA$__?.__DEFAULT_SCOPE__,n=t?.[`webapp.app-context`]?.abTestVersion?.versionName?.split(`,`)??[];if(!e)return n.filter(Boolean).join(`,`);let r=t?.[`seo.abtest`],i=[...Object.values(r?.parameters?.clientABVersions??{}),...r?.vidList??[]];return[...n,...i].filter(Boolean).join(`,`)}function Hn(){let{app_language:e,device_id:t,region:n,webcast_language:r,os:i,priority_region:a,WebIdLastTime:o,odinId:s}=z.forParams;return{app_language:e,device_id:t,os:i,priority_region:a,region:n,webcast_language:r,WebIdLastTime:o,odinId:s}}const Un=`user`;function Wn(){let{secUid:e}=z.x;if(!e)throw Error(`no secUid  @ Crd943`);return{from_page:Un,secUid:e,language:z.forParams.language,coverFormat:z.forParams.coverFormat,video_encoding:`dash_2`,needPinnedItemIds:!0,post_item_list_request_type:0}}function Gn(){let{secUid:e}=z.x;if(!e)throw Error(`no secUid @ Fik267`);return{scene:21,clientABVersions:Vn(!1),secUid:e,from_page:Un}}function Kn(){return{language:z.forParams.language,from_page:Un,coverFormat:z.forParams.coverFormat,enable_cache:!1,video_encoding:`dash_2`,needPinnedItemIds:!0,post_item_list_request_type:0}}function qn(){let{uniqueId:e}=z.x;if(!e)throw Error(`no secUid or id @ gsp26`);return{from_page:Un,secUid:``,uniqueId:e,language:z.forParams.language}}function Jn(){return{language:z.forParams.language,from_page:Un,secUid:z.x.secUid,coverFormat:z.forParams.coverFormat,video_encoding:`dash_2`,needPinnedItemIds:!0,post_item_list_request_type:0}}const Yn={v1(){let e=z.forEndpoint.mTApi||``;return e?.startsWith(`https://`)||(e=`https://m.tiktok.com`),e},v2(){return z.forEndpoint.mTApi?.includes(`us.tiktok.com`)?`https://us.tiktok.com`:`https://m.tiktok.com`},v3(){let e=z.forEndpoint.mTApi||``;return e?.startsWith(`https://`)||(e=`https://www.tiktok.com`),e},v4(){return`https://www.tiktok.com`}},Xn=[`screen_width`,`browser_language`,`cookie_enabled`,`screen_height`,`browser_version`,`device_platform`,`browser_name`];function Zn(e){let t=Xn.filter(function(t){return Object.hasOwn(e,t)}),n=Object.keys(e).filter(function(e){return!Xn.includes(e)});return[...t,...n].map(function(t){return[t,e[t]]})}var B=class{#e;constructor(e){let t=Yn.v4(),n={...Bn(),...Hn()};switch(e){case`likes`:this.#e=new URL(`${t}/api/favorite/item_list/`),Object.assign(n,Wn());break;case`following`:this.#e=new URL(`${t}/api/user/list/`),Object.assign(n,Gn());break;case`authorItems`:this.#e=new URL(`${t}/api/post/item_list/`),Object.assign(n,Kn());break;case`self`:this.#e=new URL(`${t}/api/user/detail/`),Object.assign(n,qn());break;case`ping`:this.#e=new URL(`https://us.tiktok.com/api/favorite/item_list/`),Object.assign(n,Wn());break;case`bookmarked`:this.#e=new URL(`${t}/api/user/collect/item_list/`),Object.assign(n,Jn())}return Zn(n).forEach(([e,t])=>{this.#e.searchParams.set(e,t?.toString()||``)}),this}P(e){return this.#e.searchParams.set(`cursor`,e),this}we({maxCursor:e,minCursor:t}){return this.#e.searchParams.set(`maxCursor`,String(e)),this.#e.searchParams.set(`minCursor`,String(t)),this}b(e){return this.#e.searchParams.set(`count`,String(e)),this}Te(e){return this.#e.searchParams.set(`secUid`,e),this}Et(e){return this.#e.searchParams.set(`userId`,e),this}y(){return this.#e.toString()}};const Qn={K:`unset`},$n={st:!1};function V(e){return e.replace(`https://`,``).replace(`.tiktok.com`,``)}function er(e){let t=new URL(e.urlWithParams),n=t.searchParams.get(`cursor`)||``;if((t.searchParams.get(`secUid`)||``)===N.c.s.qe&&n===N.c.C.Pe)return;e.urlWithParams;let r=t.origin,i=z.forEndpoint?.mTApi||`none`,a=z.forEndpoint?.rootApi||`none`;if(Qn.K===`unset`){Qn.K=r;let t=r===i?`captured_and_mTApi_are_both_${V(i)}`:`captured_${V(origin)}_but_mTApi_is_${V(i)}`,n=r===a?`captured_and_rootApi_are_both_${V(a)}`:`captured_${V(origin)}_but_rootApi_is_${V(a)}`;if(jn.d(`captured_url`,{concern:t}),jn.d(`captured_url`,{concern:n}),r!==i||r!==a){let t=new B(`authorItems`).P(`0`).b(30).Te(`foo`).y();o(43,{officialUrl:e.urlWithParams,myUrl:t,capturedHeaders:e.requestHeaders,mea480HasTriggered:$n.st})}return}r!==Qn.K&&(jn.d(`captured_url`,{concern:`captured_switched_from_${V(Qn.K)}_to_${V(r)}`}),r!==i&&jn.d(`captured_url`,{concern:`switched_to_${V(origin)}_but_mTApi_is_${V(i)}`}),Qn.K=r)}function tr(e){if(typeof e!=`object`||!e)return!1;let t=e;return Number.isSafeInteger(t.width)&&t.width>0&&(t.codec===`avc`||t.codec===`hevc`)&&Number.isSafeInteger(t.sizeBytes)&&t.sizeBytes>0}function nr(e){if(!tr(e))throw Error(`Cannot store invalid video quality.`);return`${e.width},${e.codec},${e.sizeBytes}`}function rr(e){if(typeof e!=`string`)return;let t=/^([1-9]\d*),(avc|hevc),([1-9]\d*)$/.exec(e);if(!t)return;let n={width:Number(t[1]),codec:t[2],sizeBytes:Number(t[3])};return tr(n)?n:void 0}function H(e,t,n){if(!n&&e.codec!==t.codec)return e.codec===`avc`?1:-1;if(e.width!==t.width)return Math.sign(e.width-t.width);if(e.codec!==t.codec){let n=e.codec===`avc`?e:t,r=e.codec===`hevc`?e:t,i=Number.isSafeInteger(n.sizeBytes)&&n.sizeBytes>0&&Number.isSafeInteger(r.sizeBytes)&&r.sizeBytes>0&&n.sizeBytes/2>=r.sizeBytes;return e.codec===(i?`avc`:`hevc`)?1:-1}return Math.sign(e.sizeBytes-t.sizeBytes)}function ir(e,t,n){return e.width!==t.width||e.codec!==t.codec?H(t,e,n)>0:e.sizeBytes<t.sizeBytes*.95}function ar(e,t){let n,r;for(let i of e){let e=i.codec===`avc`?n:r,a=e?H(i,e,t):1;(a>0||a===0&&(i.bitrate??0)>(e?.bitrate??0))&&(i.codec===`avc`?n=i:r=i)}return!t&&n?n.value:n?r?H(n,r,t)>=0?n.value:r.value:n.value:r?.value}const or=e=>t=>{let n={};for(let r of e)n[r]=t?.[r];return n},sr=e=>t=>{let n={};return t.forEach(t=>{n[t[e]]=t}),n};function cr(e){let t=or([`id`,`desc`,`createTime`,`itemMute`,`imagePost`])(e);return t.video=or([`id`,`cover`,`playAddr`,`downloadAddr`,`format`,`duration`])(e.video),t.stats=or([`diggCount`,`playCount`])(e.stats),t.author=or([`id`,`uniqueId`,`nickname`,`avatarLarger`,`privateAccount`])(e.author),t.authorStats=e.authorStats&&or([`followerCount`,`heartCount`,`videoCount`])(e.authorStats),t.music={id:e.music?.id},t.bestQuality=dr(e),t}function lr(e){let t=or([`id`,`uniqueId`,`nickname`,`avatarThumb`,`privateAccount`,`secUid`])(e.user);return t.videoCount=e.stats.videoCount,t}const ur={url:``,width:0,bitrate:0,size:0,codec:``};function dr(e){try{let t=fr(e);if(!t.length)return ur;let n=O.u?.preferences?.downloadBestQuality!==!1;return ar(t.map(function(e){return{width:e.width,codec:pr(e.codec)?`hevc`:`avc`,sizeBytes:e.size,bitrate:e.bitrate,value:e}}),n)??ur}catch(e){return D(e,`Yer603`,`silently`),ur}}function fr(e){let t=[],v=e.video||{};for(let n of v.bitrateInfo||[]){let ct=String(n.CodecType||``).toLowerCase();if(ct.includes(`bytevc2`))continue;let urls=n.PlayAddr?.UrlList||[];for(let u of urls){if(u&&u.startsWith(`http`))t.push({url:u,width:n.PlayAddr?.Width||v.width||576,bitrate:n.Bitrate||v.bitrate||800000,size:n.PlayAddr?.DataSize||1048576,codec:n.CodecType||``})}}let n=v.playAddr||v.downloadAddr||v.PlayAddrStruct?.UrlList?.[0];if(n&&typeof n===`string`&&n.startsWith(`http`))t.push({url:n,width:v.width||576,bitrate:v.bitrate||800000,size:v.PlayAddrStruct?.DataSize||1048576,codec:v.codecType||``});if(v.downloadAddr&&typeof v.downloadAddr===`string`&&v.downloadAddr!==n&&v.downloadAddr.startsWith(`http`))t.push({url:v.downloadAddr,width:v.width||576,bitrate:v.bitrate||600000,size:1048576,codec:v.codecType||``});return t}function pr(e){return e?.includes(`265`)??!1}function mr(e){return e.imagePost,!e.imagePost}function U(e){if(e.imagePost)return!0;let t=e.id;if(!t)return!1;if(N.H===`likes`&&T.e.likes.downloaded.has(t)||N.H===`bookmarked`&&T.e.bookmarked.downloaded.has(t))return!0;if(N.H===`following`){let n=e.author?.id;if(!n)return!1;if(T.e.following.authorItems[n]?.inFolder?.has(t))return!0}if(!e.video||!e.bestQuality?.url||!e.video.cover)return!1;if(!e.video.duration)e.video.duration=15;return!0}let hr=0,gr=0;async function _r(){let e=new B(`self`);for(;!navigator.onLine;)await n(1e3);let{err:t,json:r}=await F(await fetch(e.y(),{credentials:`include`}),`fsp19`);if(t){D(t,`tlf22`,`silently`),vr.r=`error`;return}hr=r?.userInfo?.stats?.diggCount,hr===void 0&&D(Error(`totalLikes is undefined`),`tlf31`,`silently`),gr=r?.userInfo?.stats?.followingCount,gr===void 0&&D(Error(`totalFollowing is undefined`),`tlf34`,`silently`),vr.r=`fetched`}const vr={r:`unset`,async ae(){this.r===`unset`&&(await _r(),T.e.likes.total=hr||0,C(`mainOrLikes`),hr&&s(27,hr),gr&&s(33,gr))}},W={T:!0,Ne:`2.3.8-offline`,pt(e){let t=typeof e==`string`&&e?e:null;this.T&&this.Ne===t||(this.T=!0,this.Ne=t,this.Je())},Je(){this.T?o(`resync_version`,this.Ne):c(`is_resync_ready`)}};function yr(){document.querySelector(`a[href="/"`)?.click()}function br(e){if(!e)return!1;let t=new URL(e),n=t.searchParams.get(`expire`)||t.searchParams.get(`x-expires`);return n?(Number(n+`000`)-Date.now())/1e3/60<30:!1}function xr(e){return[e.video.playAddr,e.video.cover].some(br)}function Sr(e){return e.some(xr)}function Cr(e){return br(e.avatarThumb)}async function wr(){let e=E.f,t=[],[r,i]=[0,0],a=0;do{if(await n(1e3),E.t(e,`fetch followed authors (old way)`))return null;let o=new B(`following`).we({maxCursor:r,minCursor:i}).b(r===0?10:20);try{for(;!navigator.onLine;)await n(1e3);let{err:e,json:a}=await F(await window.fetch(o.y(),{credentials:`include`}),`fa29`);if(e)throw e;let{statusCode:c,userList:l}=a;if(c!=0)throw Error(`Err fetching followed users, ${JSON.stringify(a)}`);if(t=(l||[]).concat(t),{maxCursor:r,minCursor:i}=a,s(13,{currentTotal:t.length}),typeof r!=`number`||typeof i!=`number`)throw Error(`Things have changed? Author cursor is no longer number?`)}catch(e){if(a++,a<=3)continue;throw e}if(a=0,t.length===0)return[]}while(String(r)!==`-1`&&String(i)!==`-1`);return t}const Tr=new class{constructor(){this.r=`unset`,this.#e=`unset`}#e;async#t(){function e(){let e=document.querySelectorAll(`div[class*="-DivUserContainer"]`);return e[e.length-1]}let t=e();return t||=(D(Error(`authorList possibly not found`),`ale41`,`silently`),yr(),await n(3e3),e()),t}ut(){this.r=`paused`}async rt(){try{if(this.r===(this.r=`expanding`))return;await n(1e3);let e=await this.#t();if(!e){D(Error(`cannot find authorList`),`ale64`,`silently`),this.r=`failed`;return}if(e.lastChild.tagName===`A`){this.r=`expanded`;return}if(this.#e===`unset`){this.#e=e.lastChild.textContent,this.#e,this.#n(e);return}if(this.#e===e.lastChild.textContent){this.#n(e);return}if(e.lastChild.textContent!==this.#e){this.r=`expanded`;return}}catch(e){D(e,`ale92`)}}async#n(e){for(;;){if(this.r===`paused`)return;if(e.lastChild?.click(),await n(2500),e.lastChild.tagName===`A`){this.r=`expanded`;return}if(e.lastChild?.textContent!==this.#e){this.r=`expanded`;return}}}};let Er=0;async function Dr(e){let t=Er=Date.now();for(Tr.rt();;){if(Er>t){`${e}`;return}let r=document.querySelector(`a[href*="${e}"]`);if(r){`${e}`,await n(1e3),r.click(),s(40);return}if(Tr.r===`expanded`)throw Error(`user_link_not_on_current_page`);await n(500)}}function Or(){let e=z.x.nickname?.toLowerCase();document.querySelector(`a[href*="${e}"]`)?.click?.()}function kr(e){return{async Se(){let t=await(await Ae).get(`followingCache`,e);return!t?.items||Sr(t.items)?{items:[],hasScrolledToBottom:!1}:t},async J(t,n){return(await Ae).put(`followingCache`,{items:t,hasScrolledToBottom:n},e)}}}function Ar(e,t,n,r){if(e.length===0)return n;let i=new Set(n),a=e[e.length-1].createTime,o=new Set(e.map(e=>e.id));for(let e of t)o.has(e)||r[e].createTime>=a&&i.add(e);for(let e of i)o.has(e)&&i.delete(e);return i}function jr(e){let t=sr(`id`)(e),n=e.map(e=>e.id);return[...new Set(n)].map(e=>t[e])}function Mr(e,t){try{T.e.videoDescriptions[e.id]=e.desc,C(`videoDescriptions`),T.e.videos[e.id]=Nr(e,T.e),C(`videos`),t!==`following`&&(T.e.authors[e.author.id]=Pr(e,T.e),C(`authors`))}catch(e){D(e,`Xwo697`)}}function Nr(e,t){let n={authorId:e.author.id,createTime:e.createTime,itemMute:e.itemMute,diggCount:e.stats.diggCount,playCount:e.stats.playCount,audioId:e.music?.id},r=t.videos[e.id];return Object.assign({},r,n)}function Pr(e,t){let n=t.authors[e.author.id]||null,r={uniqueIds:[e.author.uniqueId],nicknames:[e.author.nickname],followerCount:e.authorStats?.followerCount||n?.followerCount||0,heartCount:e.authorStats?.heartCount||n?.heartCount||0,videoCount:e.authorStats?.videoCount||n?.videoCount||0};return n&&(r.uniqueIds=[...new Set([...r.uniqueIds,...n.uniqueIds])],r.nicknames=[...new Set([...r.nicknames,...n.nicknames])]),Object.assign({},n,r)}function Fr(e){let t=N.Me[e];if(!t){D(Error(`${e} not found`),`Ymx360`,`silently`);return}o(47,JSON.stringify(t))}const Ir=b(Fr,2e4),Lr={Ae(e,t){try{if(!Array.isArray(e))return;N.Me={};for(let n of e){let e=`${n.id}_${t}`;N.Me[e]=n}}catch(e){D(e,`Xaz622`,`silently`)}},yt(e){Ir(e)}};async function Rr(e,t={}){let n={bytesRead:0,reads:0,boxes:0},r=t.blockSize??4096,i=t.maxBytes??262144,a=t.maxBoxes??1e4,o=new Map;async function s(t,a){if(!Number.isSafeInteger(t)||!Number.isSafeInteger(a)||t<0||a<0||t+a>e.size)throw Error(`Metadata range is outside the file.`);let s=new Uint8Array(a),c=0;for(;c<a;){let l=t+c,u=Math.floor(l/r)*r,d=o.get(u);if(!d){let t=Math.min(r,e.size-u);if(n.bytesRead+t>i)throw Error(`Metadata byte budget exceeded.`);if(n.reads++,n.bytesRead+=t,d=new Uint8Array(await e.slice(u,u+t).arrayBuffer()),d.byteLength!==t)throw Error(`Metadata range was truncated while reading.`);o.set(u,d)}let f=l-u,p=Math.min(a-c,d.byteLength-f);s.set(d.subarray(f,f+p),c),c+=p}return s}async function c(e,t){if(n.boxes>=a)throw Error(`Metadata box budget exceeded.`);if(n.boxes++,t-e<8)throw Error(`MP4 box header is truncated.`);let r=await s(e,8),i=new DataView(r.buffer,r.byteOffset,r.byteLength).getUint32(0),o=8,c=String.fromCharCode(...r.subarray(4,8));if(i===1){if(t-e<16)throw Error(`Extended MP4 box header is truncated.`);let n=await s(e+8,8),r=new DataView(n.buffer,n.byteOffset,n.byteLength).getBigUint64(0);if(r>BigInt(2**53-1))throw Error(`MP4 box size exceeds the safe integer range.`);i=Number(r),o=16}else i===0&&(i=t-e);if(i<o||i>t-e)throw Error(`MP4 box size is outside its parent.`);return{type:c,start:e,dataStart:e+o,end:e+i}}async function l(e,t){for(let n=e.dataStart;n<e.end;){let r=await c(n,e.end);if(r.type===t)return r;n=r.end}}async function u(e,t){let n=await l(e,t);if(!n)throw Error(`Missing ${t} box in ${e.type}.`);return n}async function d(t){let n=await u(await u(await u(t,`minf`),`stbl`),`stsd`);if(n.end-n.dataStart<8)throw Error(`Video sample description is truncated.`);let r=await s(n.dataStart,8),i=new DataView(r.buffer,r.byteOffset,r.byteLength).getUint32(4);if(i!==1)throw Error(`Unsupported video sample-description count: ${i}.`);let a=await c(n.dataStart+8,n.end),o=a.type===`avc1`||a.type===`avc3`?`avc`:a.type===`hvc1`||a.type===`hev1`?`hevc`:void 0;if(!o)throw Error(`Unsupported video sample entry: ${a.type}.`);if(a.end-a.dataStart<78)throw Error(`Visual sample entry is truncated.`);let l=await s(a.dataStart+24,4),d=new DataView(l.buffer,l.byteOffset,l.byteLength),f=d.getUint16(0),p=d.getUint16(2);if(!f||!p)throw Error(`Video sample entry has zero dimensions.`);return{width:f,height:p,codec:o,sampleEntry:a.type,sizeBytes:e.size}}try{if(![e.size,r,i,a].every(function(e){return Number.isSafeInteger(e)&&e>0}))throw Error(`File size and metadata limits must be positive safe integers.`);let t=await u({type:`file`,start:0,dataStart:0,end:e.size},`moov`);n.moovOffset=t.start;for(let e=t.dataStart;e<t.end;){let r=await c(e,t.end);if(e=r.end,r.type!==`trak`)continue;let i=await u(r,`mdia`),a=await u(i,`hdlr`);if(a.end-a.dataStart<12)throw Error(`Track handler is truncated.`);if(String.fromCharCode(...await s(a.dataStart+8,4))===`vide`)return{metadata:await d(i),stats:n}}throw Error(`No video track was found.`)}catch(e){return{metadata:null,error:e instanceof Error?e.message:String(e),stats:n}}}var zr=class extends Error{constructor(e,t){super(e),this.settled=t,this.name=`MediaWriteTimeoutError`}};const G=`MP4 quality upgrade`;function Br(e,t){return t.height===void 0&&e.height!==void 0&&(t={...t,height:Math.round(t.width*e.height/e.width)}),{before:e,after:t}}function Vr(){let e=new Set;function t(e){return e.count(G,`duplicate job skipped`),{status:`duplicate`,writtenPaths:[]}}async function n(e,t){try{let n=await e.probe(t);if(tr(n)){let e={...n,sizeBytes:t.size};if(tr(e))return e}}catch{}}async function r(n,r,i){if(e.has(n.videoId))return t(r);e.add(n.videoId);let a=!1;try{let e=await i();return(e.status===`written`||e.status===`skipped`)&&await r.complete?.(e),e}catch(t){if(t instanceof zr){a=!0;let i=n.videoId;function o(){e.delete(i)}t.settled.then(o,o),r.count(G,`file write timed out`)}throw r.count(G,`job failed`),t}finally{a||e.delete(n.videoId)}}async function i(i,a){function o(e){return i.acceptH265||e.codec===`avc`}function s(e){return{needsWork:!1,qualityChange:null,result:e,run(){return e.status===`duplicate`?Promise.resolve(e):r(i,a,async function(){return e})}}}if(e.has(i.videoId))return s(t(a));if(i.targetRecorded&&!i.overwriteExisting)return s({status:`skipped`,writtenPaths:[]});e.add(i.videoId);try{let e=tr(i.serverQuality),t=e&&o(i.serverQuality),c=rr(i.cachedQuality),l=e&&c!==void 0&&o(c)&&(!t||!ir(c,i.serverQuality,i.acceptH265)),u=i.targetRecorded&&l,d=u?void 0:await a.open(i.targetPath),f=u||d!==void 0;if(d&&!i.overwriteExisting)return s({status:`skipped`,writtenPaths:[]});if(!e&&(a.count(G,`invalid server quality`),d))return s({status:`unknown`,writtenPaths:[]});if(e&&!t&&a.count(G,`ineligible server codec`),f&&l)return s({status:`skipped`,quality:c,writtenPaths:[]});let p=d?c:void 0,m=[...new Set([i.targetPath,...a.destinations()])],h=[];for(let e of m){let t=e===i.targetPath?d:await a.open(e);if(!t)continue;let r=await n(a,t);if(!r)return a.count(G,`metadata read failed`),s({status:`unknown`,writtenPaths:[]});h.push({path:e,file:t,quality:r})}let g;for(let e of h)o(e.quality)&&(!g||H(e.quality,g.quality,i.acceptH265)>0)&&(g=e);if(e&&!t&&!g)return s({status:`unknown`,writtenPaths:[]});let _=e&&g&&(!t||!ir(g.quality,i.serverQuality,i.acceptH265))?{file:g.file,quality:g.quality,source:`local`,path:g.path}:void 0,v=i.overwriteExisting?m:[i.targetPath];function ee(e,t){let n=h.find(function(t){return t.path===e});return e!==t.path&&(!n||H(n.quality,t.quality,i.acceptH265)<0)}if(_&&!v.some(function(e){return ee(e,_)}))return i.overwriteExisting&&a.record(_.quality),s({status:`skipped`,source:`local`,quality:_.quality,writtenPaths:[]});function te(e){if(!i.overwriteExisting||!e)return{qualityChange:null};let t;for(let{quality:n}of h)if(!(H(e,n,i.acceptH265)<=0)){if(H(e,n,!0)<0)return{qualityChange:`downgrade`,qualityComparison:Br(n,e)};t??=n}return t?{qualityChange:`upgrade`,qualityComparison:Br(t,e)}:{qualityChange:null}}return{needsWork:!0,...te(_?.quality??(t?i.serverQuality:void 0)),run(){return r(i,a,ne)}};async function ne(){let t;if(_)t=_;else{let r=await a.download(),s=await n(a,r);if(!s)return a.count(G,`downloaded metadata read failed`),{status:`unknown`,writtenPaths:[]};if(e&&(s.width!==i.serverQuality.width||s.codec!==i.serverQuality.codec)&&a.count(G,`downloaded metadata differs from API`),!o(s))return a.count(G,`ineligible downloaded codec`),{status:`unknown`,writtenPaths:[]};t=g&&H(g.quality,s,i.acceptH265)>=0?{file:g.file,quality:g.quality,source:`local`,path:g.path}:{file:r,quality:s,source:`server`}}let r=[],s=!1;for(let e of v)if(ee(e,t)){try{await a.write(e,t.file)}catch(e){throw a.count(G,`file write failed`),e}r.push(e),h.some(function(t){return t.path===e})&&(s=!0)}return i.overwriteExisting&&a.record(t.quality),t.source===`server`&&s&&a.count(G,p?`redownload after reading old quality metadata from db_qualities`:`redownload after reading old quality metadata from file`),{status:r.length?`written`:`skipped`,source:t.source,quality:t.quality,writtenPaths:r}}}catch(e){throw a.count(G,`job failed`),e}finally{e.delete(i.videoId)}}async function a(e,t){return(await i(e,t)).run()}return Object.assign(a,{prepare:i})}function Hr(e,t,n){let r=Math.max(20,Math.ceil(n.size/1e6))*1e3,i=new AbortController,a={source:n},o=`opening`,s,c,l,u=new Promise(function(e){l=e}),d,p=new Promise(function(e,n){d=setTimeout(function(){let e=new zr(`Writing ${t} timed out after ${r/1e3} seconds while ${o}.`,u);a.source=void 0,n(e),i.abort(e),h()},r)}),m=g();return m.then(function(){l()},function(){l()}),Promise.race([m,p]).finally(function(){clearTimeout(d),a.source=void 0});function h(){if(!(!s||s.locked||c))try{c=s.abort(i.signal.reason).then(function(){},function(e){})}catch{}}async function g(){try{let n=await f(e,t);i.signal.throwIfAborted(),s=await n.createWritable(),i.signal.throwIfAborted(),o=`writing`;let r=a.source.stream().pipeTo(s,{signal:i.signal,preventClose:!0});a.source=void 0,await r,i.signal.throwIfAborted(),o=`closing`,await s.close(),i.signal.throwIfAborted()}catch(e){throw i.signal.aborted||i.abort(e),h(),e}finally{a.source=void 0,c&&await c,i.signal.reason instanceof zr}}}const Ur=Vr();var Wr=class extends Error{constructor(...e){super(...e),this.name=`Mp4InvestigationTimeoutError`}};const Gr={liked:`Likes`,bookmarked:`Favorites`,following:`Following`,videos:`videos`,covers:`covers`};function Kr(e,t,n){return`data/${e===`following`?`${Gr.following}/${n}`:Gr[e]}/${Gr.videos}/${t}.mp4`}function qr(e,t,n,r){let i=new Set([Kr(r,t,n)]);K(e,t,n,`liked`)&&i.add(Kr(`liked`,t,n)),K(e,t,n,`bookmarked`)&&i.add(Kr(`bookmarked`,t,n));for(let r of new Set([n,e.videos[t]?.authorId].filter(Boolean)))K(e,t,r,`following`)&&i.add(Kr(`following`,t,r));return[...i]}function Jr(e){return e.replace(`/${Gr.videos}/`,`/${Gr.covers}/`).replace(/\.mp4$/,`.jpg`)}function K(e,t,n,r){switch(r){case`liked`:return e.likes.downloaded.has(t);case`bookmarked`:return e.bookmarked.downloaded.has(t);case`following`:return e.following.authorItems[n]?.inFolder?.has(t)===!0}}async function Yr(e,t,n){let r=e,i=t.split(`/`),a=i.pop();try{for(let e of i)n?.throwIfAborted(),r=await r.getDirectoryHandle(e,{create:!1});return n?.throwIfAborted(),await r.getFileHandle(a,{create:!1})}catch(e){if(e.name===`NotFoundError`)return;throw e}}async function Xr(e,t,n){let r=await Yr(e,t,n);n?.throwIfAborted();let i=await r?.getFile();return n?.throwIfAborted(),i&&i.size>0?i:void 0}async function Zr(e){let t=T.e,n=T.a,{preferences:r}=O.u,i=r.allowUpgradeExistingMp4Quality!==!1,{id:a,authorId:o,type:s}=e,c=Kr(s,a,o),l,u=new AbortController;function d(){if(u.signal.throwIfAborted(),T.a!==n||T.e!==t)throw Error(`Archive changed while processing an MP4.`)}async function f(){let e=await Xr(n,Jr(c));if(e)return e;let r;for(let e of qr(t,a,o,s)){if(e===c)continue;let t=await Xr(n,Jr(e));t&&(!r||t.size>r.size)&&(r=t)}return r}let p=Ur.prepare({videoId:a,targetPath:c,targetRecorded:K(t,a,o,s),overwriteExisting:i,serverQuality:e.serverQuality,acceptH265:r.downloadBestQuality!==!1,cachedQuality:t.qualities[a]},{destinations(){return d(),qr(t,a,o,s)},async open(e){d();let t=await Xr(n,e,u.signal);return d(),t},async probe(e){d();let t=await Rr({size:e.size,slice(t,n){return d(),e.slice(t,n)}});return d(),{...t.metadata},t.error,{...t.stats},t.metadata??void 0},async download(){d();let t=await(await f())?.arrayBuffer();d();let n=await e.downloadAssets(t);return d(),l=n.cover,new Blob([n.video],{type:`video/mp4`})},async write(e,t){d(),await Hr(n,e,t),t.size},record(e){d(),t.qualities[a]=nr(e),C(`qualities`),T.m()},async complete(r){d(),!i&&r.writtenPaths.length&&r.quality&&t.qualities[a]!==void 0&&t.qualities[a]!==nr(r.quality)&&(delete t.qualities[a],C(`qualities`),T.m());let u=K(t,a,o,s);if(!u||r.writtenPaths.includes(c)){let t=Jr(c);if(!await Xr(n,t)){let r=l;r??=await f(),r??=await e.downloadCover(),d(),await Hr(n,t,r instanceof Blob?r:new Blob([r]))}}(!u||r.writtenPaths.length)&&(await e.saved(r.quality),await T.m())},count(...e){u.signal.aborted||j.ne(...e)}}),m,h=new Promise(function(e,t){m=setTimeout(function(){let e=new Wr(`Investigating local MP4 quality took over 20 seconds.`);u.abort(e),t(e),j.ne(`MP4 quality upgrade`,`local investigation timed out`)},2e4)}),g;try{g=await Promise.race([p,h])}finally{clearTimeout(m)}return{needsWork:g.needsWork||g.result?.status===`skipped`&&!K(t,a,o,s),qualityChange:g.qualityChange,qualityComparison:g.qualityComparison,async run(){d();try{return await g.run()}finally{l=void 0}}}}async function Qr(e){return(await Zr(e)).run()}function $r(){let e=N.I-N.ze===1;if(N.ze=N.I,e?N.Z++:N.Z=1,N.H!==`following`&&N.Z>7){D(Error(`Pause - download rejected for multiple videos in a row`),`Ifw969`);return}}var ei=class{constructor(e,t){this.o=e,this.k=t,this.Xe=`${this.o.id}_${this.k}`;try{window.__tttCurrent={id:this.o.id,author:(this.o.author||{}).uniqueId||'',authorId:(this.o.author||{}).id||'',type:this.k,itemData:this.o};}catch(_){}}get R(){return K(T.e,this.o.id,this.o.author.id,this.k)}get D(){let e=this.o.video.duration;return typeof e==`number`?e>O.u.preferences.skipVideosLongerThanMinutes[this.k]*60:(D(Error(`duration not number`),`Pas722`),!0)}Ze(){return xr(this.o)}#e(){let e=this.o.id,t=this.o.author.id;switch(this.k){case`liked`:T.e.likes.downloaded.add(e),C(`mainOrLikes`),s(23,T.e.likes.downloaded.size);break;case`bookmarked`:T.e.bookmarked.downloaded.add(e),C(`bookmarked`),s(41,{numLocalMp4:T.e.bookmarked.downloaded.size});break;case`following`:{let n=T.e.following.authorItems;n[t].inFolder.add(e),C(`following`),s(29,{authorId:t,count:n[t].inFolder.size})}}}get#t(){let e=this.o.bestQuality;return{width:e.width,codec:e.codec?.includes(`265`)?`hevc`:`avc`,sizeBytes:e.size}}#n;async oe(){this.#n=void 0;try{let e=await Zr(this.#r());return e.needsWork?(this.#n=e,!0):!1}catch(e){return e instanceof Wr?(this.o.id,!1):(this.o.id,!0)}}async Q(e){let t=this.#n;if(this.#n=void 0,e){let n=t?.qualityChange??null;e.report({nowAt:e.nowAt,qualityChange:n,qualityComparison:t?.qualityComparison,isQualityUpgrade:n===`upgrade`})}return En(()=>t?t.run():Qr(this.#r()))}#r(){return{id:this.o.id,authorId:this.o.author.id,type:this.k,serverQuality:this.#t,downloadAssets:e=>M.tt(this.Xe,async t=>{e?M.Ke(t,e):await this.#i(t),await this.#a(t)}),downloadCover:()=>M.et(this.Xe,e=>this.#i(e)),saved:e=>{e&&(T.e.videos[this.o.id].size=(e.sizeBytes/1024/1024).toFixed(1)+`MB`),this.#e(),this.k===`liked`&&T.e.likes.downloaded.size%50==0&&o(28,{total:T.e.likes.total,numMp4InLocalFolder:T.e.likes.downloaded.size})}}}async#i(e){let t=new AbortController,n=setTimeout(()=>t.abort(),12e3);try{let r=await fetch(this.o.video.cover,{signal:t.signal});if(!r.ok)throw Error(`cover status ${r.status}`);let i=await r.arrayBuffer();if(i.byteLength<128)throw Error(`cover 0 bit`);M.Ke(e,i)}catch(err){t.abort();if(window.__tttStandaloneRescueCoverBuffer){let rb=await window.__tttStandaloneRescueCoverBuffer(this.o);if(rb&&rb.byteLength>128){M.Ke(e,rb);return;}}M.ge(e);throw err}finally{clearTimeout(n)}}async#a(e){let t=new AbortController,n=setTimeout(()=>t.abort(),10000),r=setTimeout(()=>t.abort(),90000);try{let i=await fetch(this.o.bestQuality.url,{signal:t.signal,credentials:`include`});clearTimeout(n);if(!i.ok&&i.status!==206)throw Error(`video status code ${i.status}`);let a=(i.headers.get(`Content-Type`)||``).toLowerCase();if(a.includes(`text/html`))throw Error(`video type is html`);let o=await i.arrayBuffer();if(!o||o.byteLength<4096||(window.__tttIsValidMp4Buffer&&!window.__tttIsValidMp4Buffer(o)))throw Error(`invalid mp4 buffer (${o?o.byteLength:0}b)`);c(`please_resync_this_video`,{tempStorageKey:e,arrayBuffer:o}),clearTimeout(r),N.pe.clear()}catch(err){t.abort();clearTimeout(n);clearTimeout(r);if(window.__tttStandaloneRescueMp4Buffer){let rb=await window.__tttStandaloneRescueMp4Buffer(this.o);if(rb&&rb.byteLength>=4096){c(`please_resync_this_video`,{tempStorageKey:e,arrayBuffer:rb});N.pe.clear();return;}}M.ge(e)}finally{clearTimeout(n),clearTimeout(r)}}};async function ti(){let e;Sn<=2?e=5:(e=2+(Sn-2)*5,`${Sn}${e}`),await n(e*1e3)}async function ni(e){let t=E.f;T.e.following.started.add(e),C(`following`);let r=(await kr(e).Se()).items;for(let e of r)Mr(e,`following`);let i=r[0]?.author?.uniqueId;`${i}`;for(let[i,a]of r.entries()){if(window.__tttStop){await(window.__tttWaitResume?window.__tttWaitResume():Promise.resolve())}if(E.t(t,`download videos from one author (old way)`))return;if(!a.imagePost&&a.id&&a.author?.id&&!T.e.following.authorItems[a.author.id]?.inFolder?.has(a.id)&&(!a.bestQuality?.url||!a.video?.cover)&&window.__tttHydrateItemIfNeeded){await window.__tttHydrateItemIfNeeded(a,`following`)}if(!U(a)){if(!a.imagePost&&a.id&&a.author?.id&&!T.e.following.authorItems[a.author.id]?.inFolder?.has(a.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(a,`following`,`Qkc489`,`TikTok Web ẩn stream MP4`)}continue;}let s=new ei(a,`following`),c=i+1,l=s.R;if(!l){if(s.D)continue;s.Ze()||o(17,{total:r.length,current:c})}if(await s.oe()&&!s.D){if(s.Ze()){si.be(e);return}for(;!navigator.onLine;)await n(1e3);N.I=c,s.Q(l?{nowAt:c,report({nowAt:e,...t}){o(17,{total:r.length,current:e,...t})}}:void 0).then(async()=>{if(a.author?.id&&!T.e.following.authorItems[a.author.id]?.inFolder?.has(a.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(a,`following`,`UrSkip`,`Codec/metadata cần cứu hộ`)}}).catch(async err=>{D(err,`doa22`,`silently`);if(a.author?.id&&!T.e.following.authorItems[a.author.id]?.inFolder?.has(a.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(a,`following`,`doa22`,err&&err.message||String(err))}}),await ti()}}E.t(t,`after download author items (old way)`)||(T.e.following.lastRun[e].finish=Date.now(),C(`following`),J.v&&r.length>0&&(`${i}`,T.e.following.lastRun[e].bottom=Date.now(),C(`following`)),await n(2e3),await si.be(e))}const q={Ee:{minimalScrollInterval:1e3,maximalScrollDistance:750,desiredIntervalBetweenRequests:7e3},ie:!1,le:null,ce:1200,se:400,Be:0,Qe(){Date.now()-this.Be>this.Ee.desiredIntervalBetweenRequests?(this.ce=Math.max(this.ce-50,this.Ee.minimalScrollInterval),this.se=Math.min(this.se+50,this.Ee.maximalScrollDistance)):(this.ce+=50,this.se-=50),this.Be=Date.now()}};function ri(){let{scrollHeight:e,scrollTop:t,clientHeight:n}=document.documentElement;return e-t-n<20}function ii(e){let t=e[0].author.id;if(e.some(e=>e.author.id!==t))throw Error(`not all videos share the same author`);return t}async function ai(){try{if(E.t(si.re,`page down`)&&(q.ie=!1),!q.ie||(q.le=setTimeout(ai,q.ce),!J.s))return;if(J.V>=1){await J.ue();return}if(ri()){await n(2e3),J.v=!0,await J.ue();return}if(document.visibilityState===`hidden`)return;window.scrollBy({top:q.se,left:0,behavior:`smooth`})}catch(e){D(e,`scr56`)}}const J=new class{constructor(){this.#e=[],this.#t=!1,this.s=``,this.#n=0,this.v=!1,this.V=0}#e;#t;#n;De(){let e=T.e.following.lastRun[this.s].bottom,{bottomNoMoreOftenThanDays:t,randomize:n}=O.u.preferences,r=Date.now(),i=t*24*60*60*1e3,a=r-e;if(`${Math.round(a/864e5)}`,!n)return a>i;if(a<i/2)return!1;let o=(a-i/2)/(i/2),s=String(e).slice(-3);return Number(s)/1e3<o}async St(e,t){try{this.s=e,this.v=!1,this.V=0,this.#e=[],this.#t=!1,T.e.following.lastRun[e]||={start:0,finish:0,bottom:0},T.e.following.lastRun[e].start=Date.now(),C(`following`),s(36,t),await Dr(t),await n(2e3),s(37,t),await n(2e3),on.nt(),this.#r()}catch(e){D(e,`sr150`)}}#r(){q.ie=!0,q.le&&clearTimeout(q.le),ai()}ke(){clearTimeout(q.le),q.ie=!1}async ot(e){if(e.length===0){D(Error(`repeat failed?`),`scr78`,`silently`);return}let t=ii(e);if(t!==this.s)return;if(this.#t=!0,Sr(this.#e)){this.ke(),si.be(t),this.s=``;return}this.De()||(e.filter(U).slice(-10).every(e=>T.e.following.authorItems[t].inFolder.has(e.id))?this.V++:this.V=0),this.#e.push(...e),this.#e=jr(this.#e),o(16,this.#e.length),q.Qe(),await oi(t,this.#e);{let e=this.#e[this.#e.length-1],n=await kr(t).Se();if(n.items.find(t=>t.id===e.id)){this.v=n.hasScrolledToBottom,await this.ue();return}}let n=O.u.preferences.maxScroll||1e3;if(this.#e.length>n){`${n}`,this.#e=this.#e.slice(0,n),this.v=!0,await this.ue();return}}async ue(){try{if(!this.s)return;let e=this.s;if(this.s=``,this.ke(),this.#e.length>0)this.#n=0;else if(this.#n++,this.#n>=3){this.#t?D(Error(`three_consecutive_empty_authors`),`scr177`):D(Error(`sw not awaken`),`scr233`,`silently`),on.$();return}let t=await kr(e).Se(),n=jr(this.#e.concat(t.items));s(16,n.length),await kr(e).J(n,this.v),`${n[0]?.author?.uniqueId}`,n.length,ni(e)}catch(e){D(e,`scr173`)}}};async function oi(e,t){let{inFolder:n,disappeared:r}=T.e.following.authorItems[e],i=Ar(t,n,r,T.e.videos);T.e.following.authorItems[e].disappeared=i,r.size!==i.size&&(s(31,{authorId:e,quantity:i.size-r.size}),J.V=0,C(`following`),await T.m())}const si=new class{constructor(){this.re=0,this.#e={},this.gt={alreadyInArchive:[],willAddToArchive:[],notInterested:[]},this.#t=[],this.#n=[]}#e;#t;#n;#r(){return!(!(Object.keys(this.#e).length>0)||Object.values(this.#e).some(Cr))}async F(){try{if(!this.#r()){vr.ae().catch(e=>{D(e,`ll147`,`silently`)});let e=await wr();if(!e)return;if(!W.T)throw Error(`resync is not ready - this should be a one-time error, reload to fix.`);let t=e.map(lr);this.#t=t.map(e=>e.id),t.forEach(e=>{e.lastChecked=T.e.following.lastRun[e.id]?.finish||0}),this.#e=sr(`id`)(t)}s(14,{authorDict:this.#e,officialList:this.#t,started:[...T.e.following.started],notInterested:[...T.e.following.notInterested]})}catch(e){D(e,`ff27`)}}async xe(e){location.pathname.includes(`@`)&&(yr(),await n(3e3)),o(20,`following`),this.gt=e,T.e.following.notInterested=new Set(e.notInterested),C(`following`);let t=[...e.willAddToArchive,...e.alreadyInArchive].sort((e,t)=>(T.e.following.lastRun[e]?.finish||0)-(T.e.following.lastRun[t]?.finish||0));this.#n=t.map(e=>({authorId:e,status:`queued`})),O.E&&(this.#n=this.#n.filter(e=>{let t=T.e.following.lastRun[e.authorId]?.finish||0;return(Date.now()-t)/1e3/60/60/24>5}),this.#n.length>150&&(this.#n.length=150)),await T.m(),this.#o(),await this.#i()}async#i(){if(E.t(this.re,`move from author to author (old way)`))return;let e=this.#n.find(e=>e.status===`queued`);if(e){e.status=`current`;let t=this.#e[e.authorId].uniqueId;o(15,this.#n),T.e.following.authorItems[e.authorId]||={inFolder:new Set,disappeared:new Set},C(`following`),await J.St(e.authorId,t),s(29,{authorId:e.authorId,count:T.e.following.authorItems[e.authorId].inFolder.size})}else{if(E.t(this.re,`after move from author to author (old way)`))return;this.#s()}}async be(e){try{this.#o(`maybe`);let t=this.#n.find(t=>t.authorId===e);t&&(t.status=`finished`),await T.catchUp(),`${e}`,await this.#i()}catch(e){D(e,`ff101`)}}get#a(){let{officialAuthorList:e,started:t,notInterested:n}=T.e.following;return{numFollowed:e.size,numStarted:t.size,numNotInterested:n.size,numCappedOut:[...e].filter(e=>!t.has(e)).filter(e=>!n.has(e)).length}}#o(e){e&&Math.random()>.2||o(22,this.#a)}async#s(){o(15,this.#n),o(18,this.#a),on.$(),T.X()}},ci={Fe:``,Ve:``,He:0},Y={ye:0,Y:0,U:0};async function li(e){if(E.t(si.re,`repeatRequest`))return null;let{url:t,urlWithParams:r,requestHeaders:i}=e,a=i.find(e=>e.name===`x-tt-params`);if(!a)return null;if(r){let e=new URL(r);e.searchParams.delete(`X-Bogus`),e.searchParams.delete(`msToken`),e.searchParams.delete(`_signature`),t=e.toString()}let o={[a.name]:a.value,Accept:`application/json, text/plain, text/csv, */*`};for(;;){await n(1e3);let{err:e,json:r}=await F(await fetch(t,{headers:o,credentials:`include`}),`rp57`);if(e){if(Y.ye++<=3){D(e,`rr62`,`silently`),await n(Y.ye*1e3);continue}return D(Error(`failed to get video urls from user page`),`rr59`),null}Y.ye=0;let{statusCode:i}=r,a=r.itemList.map(cr);if(i!=0){if(Y.Y++,Y.Y<=3){`${Y.Y}`,await n(Y.Y*1e3);continue}return D(Error(`Err in repeat captured request, ${JSON.stringify(r)}`),`rr74`),null}if(i==0&&(Y.Y=0),!a)return[];let s=a.filter(U);if(s.length>0&&(Y.U=0),a.length>9&&s.length===0){if(Y.U++,Y.U<=3){`${Y.U}`,await n(Y.U*1e3);continue}return D(Error(JSON.stringify(cr(a[0]))),`rr101`),null}let c=a.filter(mr),{Fe:l,Ve:u,He:d}=ci;return c[0].id===l&&c[c.length-1].id===u&&c.length===d?null:(ci.Fe=c[0].id,ci.Ve=c[c.length-1].id,ci.He=c.length,c)}}let ui=``;async function di(e){if(er(e),J.s){if(ui===(ui=JSON.stringify(e))){console.error(`double listener?!`);return}try{let t=await li(e);t&&await J.ot(t)}catch(e){D(e,`hcr26`,`silently`)}}}const fi={tiktok:[`msToken`,`X-Bogus`,`X-Gnarly`,`X-Dynosaur`,`_signature`],douyin:[`msToken`,`a_bogus`,`x-secsdk-web-signature`]};function pi(e,t){let n=new Set(fi[e]),r=new Set,i=new Set(fi[e]),a=[];if(e===`tiktok`){a=t===`authors`?[`maxCursor`,`minCursor`]:[`cursor`];for(let e of[`focus_state`,`is_page_visible`,`history_len`])i.add(e);if(t===`authorItems`)for(let e of[`clientABVersions`,`enable_cache`,`needPinnedItemIds`,`post_item_list_request_type`])r.add(e);t===`authors`&&(i.add(`count`),r.add(`secUid`));let e=t===`authors`||t===`authorItems`?[`referer`,`root_referer`,`from_page`]:[`referer`,`root_referer`];for(let t of e)n.add(t),r.add(t),i.add(t)}else{for(let e of[`verifyFp`,`fp`,`timestamp`])n.add(e),i.add(e);if(t===`likes`&&(a=[`max_cursor`,`min_cursor`]),t===`authors`&&(a=[`offset`,`min_time`,`max_time`]),t===`authorItems`&&(a=[`max_cursor`]),i.add(`round_trip_time`),t===`authors`&&i.add(`source_type`),t===`authorItems`){for(let e of[`from_user_page`,`locate_item_id`])n.add(e),i.add(e);i.add(`need_time_list`)}}for(let e of a)i.add(e);return t===`authorItems`&&i.add(`count`),{allowMissingFromOurs:n,allowMissingFromOfficial:r,allowDifferentValues:i}}function mi(e,t,n){return t===n||e===`douyin`&&t===`https://www.douyin.com`&&n===`https://www-hj.douyin.com`}function hi(e){return JSON.stringify(e.length===1?e[0]:e)}function gi(e,t,n,r){let i=new URL(e),a=new URL(t),o=pi(n,r),s=[];mi(n,i.origin,a.origin)||s.push(`official origin is ${a.origin} but our origin is ${i.origin}`),a.pathname!==i.pathname&&s.push(`official pathname is ${a.pathname} but our pathname is ${i.pathname}`);let c=new Set([...a.searchParams.keys(),...i.searchParams.keys()]);for(let e of[...c].sort()){let t=a.searchParams.getAll(e),n=i.searchParams.getAll(e);n.length?t.length?!o.allowDifferentValues.has(e)&&JSON.stringify(t)!==JSON.stringify(n)&&s.push(`value of param ${e} is ${hi(t)} in official but ${hi(n)} in ours`):o.allowMissingFromOfficial.has(e)||s.push(`official params don't include ${e}=${hi(n)} but ours does`):o.allowMissingFromOurs.has(e)||s.push(`official params include ${e}=${hi(t)} but ours doesn't`)}return s}function _i(e){let t;try{t=new URL(e)}catch{return null}if(t.protocol!==`https:`)return null;let n=t.pathname.replace(/\/$/,``),r={"/favorite/item_list":`likes`,"/user/collect/item_list":`bookmarked`,"/user/list":`authors`,"/post/item_list":`authorItems`},i={"/aweme/favorite":`likes`,"/aweme/listcollection":`bookmarked`,"/user/following/list":`authors`,"/aweme/post":`authorItems`};if((t.hostname===`tiktok.com`||t.hostname.endsWith(`.tiktok.com`))&&n.startsWith(`/api/`)){for(let[e,i]of Object.entries(r))if(n.endsWith(e))return i===`authors`&&t.searchParams.get(`scene`)===`151`?null:{platform:`tiktok`,category:i}}if(t.hostname===`douyin.com`||t.hostname.endsWith(`.douyin.com`)){for(let[e,t]of Object.entries(i))if(n.endsWith(e))return{platform:`douyin`,category:t}}return null}const vi=[`screen_width`,`browser_language`,`cookie_enabled`,`screen_height`,`browser_version`,`device_platform`,`browser_name`];function yi(e){let t=_i(e);if(!t)return!1;let n=new URL(e),r=new Set(fi[t.platform]),i=[...n.searchParams.keys()].filter(function(e){return!r.has(e)});return vi.every(function(e,t){return i[t]===e&&n.searchParams.getAll(e).length===1})}function bi(e,t){switch(e){case`likes`:return new B(`likes`).P(`0`).b(16).y();case`bookmarked`:return new B(`bookmarked`).P(`0`).b(16).y();case`authors`:return new B(`following`).we({maxCursor:0,minCursor:0}).b(30).y();case`authorItems`:{let e=t.searchParams.get(`secUid`);if(!e)throw Error(`The official author-items URL has no secUid.`);return new B(`authorItems`).P(`0`).b(16).Te(e).y()}}}let xi;const Si=new Set;function Ci(){xi||(xi=new BroadcastChannel(`myfaveTTT:params-guard`),xi.onmessage=Ti)}function wi(){xi?.close(),xi=void 0,Si.clear()}function Ti(e){let t=e.data;if(!t||typeof t!=`object`)return;let n=t;if(n.type!==`myfavett:params-guard:capture`||typeof n.id!=`string`||!n.id||n.id.length>128||typeof n.url!=`string`||Si.has(n.id)||z.r!==`done`||!z.x.secUid||!O.u?.profile?.uid||!document.getElementById(`myfaveTTT`))return;let r=_i(n.url);if(r&&r.platform===`tiktok`&&!yi(n.url))try{let e=new URL(n.url),t=e.searchParams.get(`secUid`);if(r.category!==`authorItems`&&t&&t!==z.x.secUid)return;let i=gi(bi(r.category,e),e.href,`tiktok`,r.category);o(`myfavett:params-guard:findings`,{extensionVersion:`1.12.84`,category:r.category,issues:i}),Si.add(n.id),Si.size>1e3&&Si.delete(Si.values().next().value)}catch{}}let Ei=-1/0,Di;function Oi(e){if(typeof e!=`object`||!e)return!1;let t=e;return t.kind===`directory`&&typeof t.queryPermission==`function`&&typeof t.getDirectoryHandle==`function`}function ki(){return O.E&&i.Ue}async function Ai(e){let t=await(await e.getDirectoryHandle(`data`,{create:!1})).getDirectoryHandle(`.appdata`,{create:!1}),n;try{n=await t.getFileHandle(`db_likes.js`,{create:!1})}catch(e){if(e.name!==`NotFoundError`)throw e;n=await t.getFileHandle(`db.js`,{create:!1})}let r=(await x(await(await n.getFile()).text())).user;if(typeof r==`object`&&r&&`id`in r)return typeof r.id==`string`?r.id:void 0}function ji(){if(!ki()||j.q)return Promise.resolve();let e=O.u?.profile?.id;return typeof e!=`string`||!e?Promise.resolve():Di||(Date.now()-Ei<3e4?Promise.resolve():(Ei=Date.now(),Di=Promise.resolve().then(async function(){let t=await je.ee(`archiveFolderHandle`);ki()&&!j.q&&Oi(t)&&await t.queryPermission({mode:`readwrite`})===`granted`&&ki()&&!j.q&&await Ai(t)===e&&ki()&&!j.q&&O.u?.profile?.id===e&&await j.ct(t)}).catch(function(){}).finally(function(){Di=void 0}),Di))}const Mi=`tiktok`,Ni=crypto.randomUUID(),Pi=new Map,Fi=new Map,Ii={likes:`/api/favorite/item_list/`,bookmarked:`/api/user/collect/item_list/`,authors:`/api/user/list/`,authorItems:`/api/post/item_list/`},Li={likes:`/favorite/item_list`,bookmarked:`/user/collect/item_list`,authors:`/user/list`,authorItems:`/post/item_list`};function Ri(e,t){let n=e.pathname.replace(/\/$/,``);return n.startsWith(`/api/`)&&n.endsWith(Li[t])}function zi(e){return typeof e==`object`&&!!e&&!Array.isArray(e)}function Bi(e){return typeof e==`string`&&Object.hasOwn(Ii,e)}function Vi(){for(let[e,t]of Pi)Date.now()-t.createdAt>3e5&&Pi.delete(e);for(let e of[Pi,Fi])for(;e.size>500;)e.delete(e.keys().next().value)}function Hi(e,n){t.postMessage({type:`params-guard:recorded`,id:e,responderId:Ni,platform:Mi,category:n})}function Ui(e){if(!O.E)return;if(!j.q){ji();return}let n=e.data;if(!zi(n)||n.platform!==Mi||typeof n.id!=`string`||!n.id||n.id.length>128||!Bi(n.category))return;let{id:r,category:i}=n;if(Vi(),n.type===`params-guard:compare`){if(typeof n.officialUrl!=`string`)return;let e;try{e=new URL(n.officialUrl)}catch{return}if(e.protocol!==`https:`||!(e.hostname===`tiktok.com`||e.hostname.endsWith(`.tiktok.com`))||!Ri(e,i)||i===`authors`&&e.searchParams.get(`scene`)===`151`)return;let a=Pi.get(r);if(a){a.comparison.category===i&&a.comparison.officialUrl===n.officialUrl&&t.postMessage(a.comparison);return}if(Fi.has(r))return;try{let a={type:`params-guard:comparison`,id:r,responderId:Ni,platform:Mi,category:i,officialUrl:n.officialUrl,ourUrl:bi(i,e)};Pi.set(r,{comparison:a,createdAt:Date.now()}),Vi(),t.postMessage(a)}catch{}return}if(n.type!==`params-guard:result`||n.responderId!==Ni)return;if(Fi.get(r)===i){Hi(r,i);return}let a=Pi.get(r);if(!(!a||a.comparison.category!==i||!Array.isArray(n.issues)||n.issues.length>200||!n.issues.every(function(e){return typeof e==`string`&&e.trim().length>0&&![`__proto__`,`constructor`,`prototype`].includes(e)}))){for(let e of new Set(n.issues.length?n.issues:[`all correct`]))j.ne(`params guard: ${i}`,e);Pi.delete(r),Fi.set(r,i),Vi(),Hi(r,i)}}function Wi(e,t){let n=new Set(t);for(let r=e.length-1;r>=0;r--){let i=e[r];if(n.has(i)){let n=t.indexOf(i);return e.concat(t.slice(n+1))}}return e.concat(t)}const Gi=[`likes`,`bookmarked`,`authors`,`authorItems`],Ki=new Set,qi=new Set,Ji=new WeakMap;let Yi=0;function Xi(){return i.ht&&O.E&&!!T.a}async function Zi(e,t,n=!1){if(Xi()){if(e===`likes`){n&&await na(e,t);return}if(!(Ki.has(e)||qi.has(e)||Math.random()>=.3)){qi.add(e);try{await na(e,t)&&Ki.add(e)}finally{qi.delete(e)}}}}function Qi(e){let t=!1,n=!1;return async function(r,i){if(Xi()&&i&&!t&&!n){n=!0;try{await na(`authorItems`,r,e)&&(t=!0)}finally{n=!1}}}}async function $i(e){let t=Ji.get(e);t||(t=ea(e),Ji.set(e,t));try{return await t}catch(n){throw Ji.get(e)===t&&Ji.delete(e),n}}async function ea(e){let t=await e.getDirectoryHandle(`example-jsons`,{create:!0}),n=await Promise.all(Gi.map(async function(e){return[e,await t.getDirectoryHandle(e,{create:!0})]}));return Object.fromEntries(n)}function ta(e){return Yi=Math.max(Date.now(),Yi+1),`${new Date(Yi).toISOString().replace(/:/g,`-`)}${e===void 0?``:`_${e.replace(/[<>:"/\\|?*\p{Cc}]/gu,`_`)}`}.json`}async function na(e,t,n){try{let r=T.a;if(!r||!Xi())return!1;let i=JSON.stringify(t,null,2);if(i===void 0)throw TypeError(`The example response cannot be serialized as JSON.`);let a=(await $i(r))[e],o;for(;;){o=ta(n);try{await a.getFileHandle(o,{create:!1})}catch(e){if(e.name===`NotFoundError`)break;throw e}}return await p(await a.getFileHandle(o,{create:!0}),i+`
`),!0}catch(e){return D(e,`Jsn482`,`silently`),!1}}let ra=Date.now();async function ia(e){let t=Date.now()-ra;if(t<e){let r=e-t;`${r}`,await n(r)}ra=Date.now()}let aa=!1;async function*oa(){let e=E.f;aa=!1;let t=`0`,r=!0,i={g:0,w:0,p:0,M:0};for(;;){await ia(5e3);let a=new B(`bookmarked`).P(t).b(16),o=[],c={};try{for(;!navigator.onLine;)await n(1e3);if(E.t(e,`scroll down bookmarked`))break;let t=await window.fetch(a.y(),{credentials:`include`}),r=null;if({err:r,json:c}=await F(t,`hec800`),r)throw r;if(c.statusCode!=0)throw Error(`Yzy056`+JSON.stringify(c));Array.isArray(c.itemList)&&Zi(`bookmarked`,c),Lr.Ae(c.itemList,`bookmarked`),o=c.itemList?.map?.(cr)}catch(e){if(i.g++,i.g<=3){`${i.g}`,await n(i.g*7e3);continue}if(!(c.cursor&&c.cursor!=t)){if(e.message.includes(`hec800`)){s(46,!0),await n(3e5),s(46,!1);continue}D(e,`Chv322`);break}}if(i.g=0,s(46,!1),!c.hasMore||c.cursor!=`0`&&c.cursor!=`-1`)i.M=0;else if(D(Error(`cursor is ${c.cursor} but hasMore is ${c.hasMore}`),`Uhb368`,`silently`),i.M++,i.M<3)continue;if(o){let e=o.some(e=>!U(e));if(!e&&i.p>0&&(i.p--,`${i.p}`),e){i.p++}if(i.w=0,o.filter(U).length===0&&o.length>9&&i.p>10){D(Error(`some component in the tiktok server is temporarily unstable. Wait a few hours and try again.`),`Mar695`);i.p=0;continue}c.total&&(s(41,{historicTotal:c.total}),T.e.bookmarked.total=c.total),yield o.filter(mr)}if({cursor:t,hasMore:r}=c,!r&&t==`0`&&(aa=!0),t==`-1`&&D(Error(`cursor is -1`),`Swa471`,`silently`),t==`0`||t==`-1`||!t)break}}const sa=[];let ca=0;const la={B:0,j(){let e=new Set(T.e.bookmarked.officialList),t=0;for(let n of T.e.bookmarked.downloaded)e.has(n)||t++;return t},he(){s(41,{numDownloadedThenDisappeared:this.j()})},me(){s(41,{newDeletionDetected:this.j()-this.B})}};async function*ua(){sa.length=0,ca=0,la.B=la.j();for await(let e of oa()){sa.push(...e),s(41,{scrolledTo:sa.length});for(let t of e)Mr(t,`bookmarked`);await da(sa);for(let t of e)ca++,yield t}}async function da(e){let t=T.e.bookmarked.officialList.length;T.e.bookmarked.officialList=Wi(e.map(e=>e.id),T.e.bookmarked.officialList),t!==T.e.bookmarked.officialList.length&&(la.me(),C(`bookmarked`),await T.m())}const fa=new class{async F(){let e=E.f;await this.#e();window.__tttIsDownloading=!0;window.__tttSyncKeepAlive&&window.__tttSyncKeepAlive();window.__renderMiniBadge&&window.__renderMiniBadge();for await(let t of ua()){if(window.__tttStop){await(window.__tttWaitResume?window.__tttWaitResume():Promise.resolve())}if(E.t(e,`before preparing a bookmarked item`))return;if(!t.imagePost&&t.id&&!T.e.bookmarked.downloaded.has(t.id)&&(!t.bestQuality?.url||!t.video?.cover)&&window.__tttHydrateItemIfNeeded){await window.__tttHydrateItemIfNeeded(t,`bookmarked`,ca)}if(!U(t)){if(!t.imagePost&&t.id&&!T.e.bookmarked.downloaded.has(t.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(t,`bookmarked`,`Qkc489`,`TikTok Web ẩn stream MP4`,ca)}continue;}let r=new ei(t,`bookmarked`),i=r.R;if(!i){if(r.D)continue;s(41,{nowAt:ca})}if(await r.oe()&&!r.D){for(;!navigator.onLine;)await n(1e3);if(E.t(e,`download bookmarked one by one`))return;N.I=ca;r.Q(i?{nowAt:ca,report:e=>s(41,e)}:void 0).then(async()=>{if(!T.e.bookmarked.downloaded.has(t.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(t,`bookmarked`,`UrSkip`,`Codec/metadata cần cứu hộ`,ca)}}).catch(async err=>{D(err,`Shc782`,`silently`);if(!T.e.bookmarked.downloaded.has(t.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(t,`bookmarked`,`Shc782`,err&&err.message||String(err),ca)}});await ti();}}E.t(e,`after download bookmarked items`)||this.#t()}async#e(){T.e.bookmarked.lastRun.start=Date.now(),C(`bookmarked`),s(41,{subView:`downloading`,scrolledTo:0,showNowAt:!1,numLocalMp4:T.e.bookmarked.downloaded.size}),o(20,`bookmarked`),await n(4e3)}async#t(){aa&&(T.e.bookmarked.lastRun.finish=Date.now(),T.e.bookmarked.numDisappeared=T.e.bookmarked.total-sa.length),la.he(),C(`bookmarked`),s(41,{subView:`done`,scrolledTo:sa.length}),T.catchUp(),T.X(),o(54,{officialListLength:T.e.bookmarked.officialList.length,numMp4InLocalFolder:T.e.bookmarked.downloaded.size})}};async function pa(){await n(2500)}const ma={De(){let e=T.e.following.lastRun[N.c.s.Le].bottom,{bottomNoMoreOftenThanDays:t,randomize:n}=O.u.preferences,r=Date.now(),i=t*24*60*60*1e3,a=r-e;if(`${Math.round(a/864e5)}`,!n)return a>i;if(a<i/2)return!1;let o=(a-i/2)/(i/2),s=String(e).slice(-3);return Number(s)/1e3<o},shouldScrollMore(){return!!(this.De()||Date.now()-N.c.s.Ye<6e3||!N.c.C.ve||N.c.C.te)}},X={currentAuthorId:``,n:`normal`,G:``,S:0,N:0,L:0,async Ce(e){await n(e*1e3),this.S++,this.n=`normal`},async Oe(e){await n(e*1e3),this.N++,T.e.following.lastRun[this.currentAuthorId].finish=Date.now(),C(`following`),T.m()},d(e){switch(`${e}`,[`flawless_bunch`,`new_author_begins`].includes(e)||D(Error(e),`Yzn586`,`silently`),e){case`new_author_begins`:this.S=0,this.n=`normal`;return;case`flawless_bunch`:this.n=`normal`,this.L=0,this.S=0,this.N=0;return;case`captcha`:this.S===0?this.n=`retry`:this.S>=1&&this.N===0?this.n=`skipAuthor`:this.S>=1&&this.N>=1&&(this.n=`pause`,s(42));return;case`captcha_solved`:this.n=`normal`;return;case`other_fetch_error`:case`request_blocked`:case`valid_json_containing_error`:case`empty_response`:this.S<2?(`${e}`,this.n=`retry`):this.S>=2&&this.N<=1?this.n=`skipAuthor`:this.S>=2&&this.N>=2&&(`${e}`,this.G=`Dyb767 ${e}`,this.n=`throw`);return;case`flawed_items`:`${this.L}`,this.L++,this.n=this.L<=3?`retry`:`normal`;return;case`all_items_flawed`:this.L<=6?this.n=`normal`:this.N<=2?(`${this.L}`,this.n=`skipAuthor`):(this.G=`Mcy770 all items flawed and 3 authors skipped in a row`,this.n=`throw`);return}}};async function*ha(e){let t=E.f,r=Qi(e.id),i=`0`,a=!0,o=0;for(X.currentAuthorId=e.id,X.d(`new_author_begins`);;){if(await ia(7300),!ma.shouldScrollMore())return;let c=new B(`authorItems`).b(16).P(i).Te(e.secUid);N.c.s.qe=e.secUid,N.c.C.Pe=i;let l=[],u={};try{for(;!navigator.onLine;)await n(1e3);for(;X.n===`pause`;)await n(1e3);if(E.t(t,`scroll down one author`))return;let e=await fetch(c.y(),{credentials:`include`}),i=null;if({err:i,json:u}=await F(e,`Fru804`),!i&&u.statusCode==0&&Array.isArray(u.itemList)&&r(u,u.itemList.some(e=>!!e?.imagePost)),i){let e=i.message.includes(`no response at all`),t=JSON.stringify(u)===`{}`,r=i.message?.includes?.(`"statusCode":200`)&&i.message?.includes?.(`"contentLength":"0"`),a=i.message.includes(`429`);if(r){if(X.d(`captcha`),X.n===`pause`){Or();continue}}else if(a){s(45,!0),await n(o++<30?6e4:2e5),s(45,!1);continue}else t?X.d(`empty_response`):e?X.d(`request_blocked`):X.d(`other_fetch_error`);if(X.n===`retry`){await X.Ce(7);continue}if(X.n===`skipAuthor`){await X.Oe(7);return}if(X.n===`throw`){D(i,X.G||`Onn977`);return}continue}}catch{}if(o=0,l=u.itemList?.map?.(cr),u.statusCode!=0){if(X.d(`valid_json_containing_error`),X.n===`retry`){await X.Ce(10);continue}let e=!!(u.cursor&&u.cursor!=`0`&&u.cursor!=`-1`&&u.cursor!=i);if(e&&(X.n=`normal`),X.n===`skipAuthor`&&!e){await X.Oe(10);return}if(X.n===`throw`&&!e){let e=`${X.G}`;u.itemList?(e+=`statusCode ${u.statusCode}, has itemList`,D(Error(e),`Pxv309`)):(e+=JSON.stringify(u),D(Error(e),`Oxa972`));return}}if(l){Lr.Ae(u.itemList,`following`);let t=l.some(e=>!U(e));if(t&&X.d(`flawed_items`),X.n===`retry`){await X.Ce(10);continue}l.length>2&&!t&&X.d(`flawless_bunch`);{let e=l.filter(U);if(l.length>5&&e.length===0&&X.d(`all_items_flawed`),X.n===`skipAuthor`){await X.Oe(10);return}if(X.n===`throw`){D(Error(X.G),`Vna097`);return}}let n=l.filter(mr),r=n[n.length-1],i=T.e.following.authorItems[e.id].inFolder.has(r?.id);N.c.C.ve=i,yield n}if({cursor:i,hasMore:a}=u,i==`0`||i==`-1`||!i){N.c.s.v=!0,await n(1e4);return}}}const ga=[];let _a;async function*va(e){ga.length=0,_a=0;let t=ha(e);for(;;){let n=ga[_a];if(n)yield n,_a++;else{let n=O.u.preferences.maxScroll||1e3;if(ga.length>=n){`${n}`,N.c.s.v=!0;break}let r=await t.next();if(r.done)break;ga.push(...r.value),s(38,ga.length);for(let e of r.value)Mr(e,`following`);try{ba(e.id,ga)}catch(e){D(e,`dfo34`,`silently`)}}}}async function ya(e){let t=E.f;if(T.e.following.started.add(e.id),T.e.following.authorItems[e.id]||={inFolder:new Set,disappeared:new Set},T.e.following.lastRun[e.id]||={start:0,finish:0,bottom:0,firstAdded:new Date().setHours(0,0,0,0)},T.e.following.lastRun[e.id].start=Date.now(),C(`following`),s(36,e.uniqueId),await n(2500),s(37,e.uniqueId),await n(2500),s(38,0),await n(1500),s(29,{authorId:e.id,count:T.e.following.authorItems[e.id].inFolder.size}),await n(500),!E.t(t,`scroll this author`)){if(N.c.s.Le=e.id,N.c.s.v=!1,N.c.s.Ye=Date.now(),N.c.C.te=!1,N.c.C.ve=!1,!e.privateAccount)for await(let r of va(e)){if(e.id!==r.author.id){`${e.nickname}${r.author.nickname}`;continue}if(N.Z>5){T.e.following.lastRun[e.id].finish=Date.now(),N.pe.add(e.id),N.pe.size>=3&&D(Error(`Need to pause - tiktok server rejected video downloading for 3 accounts in a row`),`Qot679`);return}if(window.__tttStop){await(window.__tttWaitResume?window.__tttWaitResume():Promise.resolve())}if(E.t(t,`download mp4 from one author`))return;if(!r.imagePost&&r.id&&r.author?.id&&!T.e.following.authorItems[r.author.id]?.inFolder?.has(r.id)&&(!r.bestQuality?.url||!r.video?.cover)&&window.__tttHydrateItemIfNeeded){await window.__tttHydrateItemIfNeeded(r,`following`)}if(!U(r)){if(!r.imagePost&&r.id&&r.author?.id&&!T.e.following.authorItems[r.author.id]?.inFolder?.has(r.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(r,`following`,`Qkc489`,`TikTok Web ẩn stream MP4`)}continue;}let i=new ei(r,`following`),a=_a+1,o=i.R;if(!o){if(i.D)continue;s(39,a)}if(await i.oe()&&!i.D){for(;!navigator.onLine;)await n(1e3);N.I=a,i.Q(o?{nowAt:a,report:e=>s(39,e)}:void 0).then(async()=>{if(r.author?.id&&!T.e.following.authorItems[r.author.id]?.inFolder?.has(r.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(r,`following`,`UrSkip`,`Codec/metadata cần cứu hộ`)}}).catch(async err=>{D(err,`dfo96`,`silently`);if(r.author?.id&&!T.e.following.authorItems[r.author.id]?.inFolder?.has(r.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(r,`following`,`dfo96`,err&&err.message||String(err))}}),await ti()}}E.t(t,`after download author items`)||(N.c.s.v&&(T.e.following.lastRun[e.id].bottom=Date.now()),e.nickname,T.e.following.lastRun[e.id].finish=Date.now(),C(`following`),T.catchUp())}}function ba(e,t){if(!T.e.following.authorItems[e])return;N.c.C.te=!1;let{inFolder:n,disappeared:r}=T.e.following.authorItems[e],i=Ar(t,n,r,T.e.videos);T.e.following.authorItems[e].disappeared=i,r.size!==i.size&&(s(31,{authorId:e,quantity:i.size-r.size}),N.c.C.te=!0,C(`following`))}async function xa(e){try{let t=await fetch(e),n=t.headers.get(`Content-Type`);if(!n?.startsWith(`image`))throw Error(`avatar type is ${n}, url ${e}`);let r=await t.blob();return{err:null,blob:r,blobSize:r.size}}catch(e){return{err:e,blob:null,blobSize:0}}}const Sa={};function Ca(){`${Object.keys(Sa).length}`,Object.entries(Sa).forEach(async([e,t])=>{try{let n=await(await f(T.a,`data/Following/Avatars/${e}`)).createWritable();delete Sa[e],await n.write(t),await n.close()}catch(e){D(e,`Fwc167`,`silently`)}})}const wa=b(Ca,1e4);function Ta(e,t){Sa[e]=t,wa()}const Z={},Ea=[];let Da=!1;const Oa=[];let ka=!1;function Aa(e){Array.isArray(e)&&(e.forEach(e=>{let t=e?.user?.id;Number(t)&&(Z[t]={small:e.user.avatarThumb,large:e.user.avatarLarger,nickname:e.user.nickname},Ea.push(t),Z[t].small)}),ja())}async function ja(){if(!Da){Da=!0;try{for(;;){let e=Ea.shift();if(!e)break;await Na(e)}}catch(e){D(e,`Mxv433`)}finally{Da=!1}}}async function Ma(){if(!ka){ka=!0;try{for(;;){let e=Oa.shift();if(!e)break;await Pa(e)}}catch(e){D(e,`Uss122`)}finally{ka=!1}}}async function Na(e){try{if(!Z[e]){Ea.push(e),await n(200);return}let{nickname:t,small:r}=Z[e];if(!r||r===`GCed`)return;let i=`small_${e}.jpg`,a=!1,o=await(await f(T.a,`data/Following/Avatars/${i}`,!1))?.getFile(),s=o?.size||0;if(s==0&&(a=!0),s>0){let e=o?.lastModified||0,t=(Date.now()-e)/864e5,n=t/100;Math.random()<n&&(`${Math.round(t)}`,a=!0)}if(!a){Z[e].small=`GCed`,Z[e].large=`GCed`;return}let{err:c,blob:l,blobSize:u}=await xa(r);if(c){D(c,`Lto224`,`silently`);return}u!==s&&(`${s}${u}`,Oa.push(e),Ma()),Ta(i,l),Z[e].small=`GCed`,await n(100)}catch(e){D(e,`Dxv877`,`silently`)}}async function Pa(e){try{if(!Z[e]){D(Error(`author data not fetched yet: ${e}`),`Zos284`,`silently`),await n(100);return}let{nickname:t,large:r}=Z[e];if(!r||r===`GCed`)return;let{err:i,blob:a}=await xa(r);if(i){D(i,`Xbv915`,`silently`);return}Ta(`large_${e}.jpg`,a),Z[e].large=`GCed`,await n(1500)}catch(e){D(e,`Hxx447`,`silently`)}}const Fa={async ee(){try{let e=O.u.profile.uid;return await(await Ae).get(`following`,e)}catch(e){D(e,`Zmk787`,`silently`);return}},async ft(e){let t=await Ae,n=O.u.profile.uid;return t.put(`following`,e,n)}};let Ia=!1,La=[];const Q={officialList:[],authorDict:{}};async function Ra(){s(50,{started:[...T.e.following.started],notInterested:[...T.e.following.notInterested]});let e=await Fa.ee();e?setTimeout(()=>s(49),100):s(48),!Ia&&(za(e),await Ha(),Va())}function za(e){Ia=!0,e&&(e.forEach(e=>{e.lastChecked=T.e.following.lastRun[e.id]?.finish||0}),Q.officialList=e.map(e=>e.id),Q.authorDict=sr(`id`)(e),s(51,Q))}function Ba(e){Aa(e),e.forEach(Ua);let t=e.map(lr).filter(e=>!!(Number(e.id)&&e.secUid));t.forEach(e=>{e.lastChecked=T.e.following.lastRun[e.id]?.finish||0,Q.authorDict[e.id]=e}),La=La.concat(t);let n=La.map(e=>e.id).slice(i.je.start);Q.officialList=Wi(n,Q.officialList),s(13,{currentTotal:La.length}),s(51,Q),T.e.following.officialAuthorList=new Set(Q.officialList),C(`following`)}async function Va(){await n(300),s(52),Fa.ft(La),T.m()}async function Ha(){let[e,t]=[0,0],r=0,a=!0;for(;;){await ia(4e3);let o=new B(`following`).we({maxCursor:e,minCursor:t}).b(30);try{for(;!navigator.onLine;)await n(1e3);let{err:r,json:c}=await F(await window.fetch(o.y(),{credentials:`include`}),`Uaq119`);if(r)throw r;let{statusCode:l,userList:u,total:d}=c;if(l!=0){let e;throw e=l==10101&&c.status_code==0?`Temporary error on the TikTok server, please try again in a few hours.`:`Error fetching followed users.`,Error(`${e} ${JSON.stringify(c)}`)}if(Array.isArray(u)&&(Zi(`authors`,c),Ba(u),d&&s(33,d)),i.je.end&&La.length>=i.je.end||({maxCursor:e,minCursor:t,hasMore:a}=c,t==0||t==-1||!t))break}catch(e){if(r++,r<=3)continue;throw e}r=0}Va()}function Ua(e){if(!Number(e.user?.id))return;let{id:t,uniqueId:n,nickname:r,signature:i,privateAccount:a}=e.user,{followerCount:o,videoCount:s,heartCount:c}=e.stats,l=T.e.authors[t],u={uniqueIds:[n],nicknames:[r],followerCount:o||l?.followerCount||0,heartCount:c||l?.heartCount||0,videoCount:s||l?.videoCount||0,signature:i||l?.signature||``,privateAccount:a||l?.privateAccount||!1};l&&(u.uniqueIds=[...new Set([n,...l.uniqueIds])],u.nicknames=[...new Set([r,...l.nicknames])]),T.e.authors[t]=u,C(`authors`)}async function Wa(e){try{let t=await T.a.getDirectoryHandle(`data`);t=await t.getDirectoryHandle(`Following`),await t.removeEntry(e,{recursive:!0})}catch(e){D(e,`Okh543`,`silently`)}}async function Ga(e,t){for(let n of t)try{if(e.alreadyInArchive.includes(n)||e.willAddToArchive.includes(n))continue;(T.e.following.started.has(n)||T.e.following.authorItems?.[n]?.inFolder?.size)&&(T.e.following.started.delete(n),delete T.e.following.authorItems[n],C(`following`),await Wa(n))}catch(e){D(e,`Fvt078`,`silently`)}T.m()}let Ka=[],qa=[];function Ja(){let{officialAuthorList:e,started:t,notInterested:n}=T.e.following;return{numFollowed:e.size,numStarted:t.size,numNotInterested:n.size,numCappedOut:[...e].filter(e=>!t.has(e)).filter(e=>!n.has(e)).length}}function Ya(e){e&&Math.random()>.2||o(22,Ja())}async function Xa(){let e=E.f;for(;;){if(E.t(e,`move from author to author`))return;Ka.length===0&&o(15,Ka);let t=Ka.find(e=>e.status===`queued`);if(!t)break;if(!Q.officialList.includes(t.authorId)){t.status=`finished`;continue}t.status=`current`,o(15,Ka);let n=Q.authorDict[t.authorId];try{await ya(n),await pa()}catch(e){D(e,`ff96`,`silently`)}t.status=`finished`,Ya(`maybe`)}E.t(e,`after moving from author to author`)||(o(18,Ja()),T.X())}function Za(){o(20,`following`),Ka=qa.sort((e,t)=>(T.e.following.lastRun[e]?.finish||0)-(T.e.following.lastRun[t]?.finish||0)).map(e=>({authorId:e,status:`queued`})),Xa().catch(e=>D(e,`Ktj412`))}const Qa={async F(){Ra().catch(e=>D(e,`Qze176`))},async xe(e){let{userSelections:t,officialList:n}=e;T.e.following.notInterested=new Set(t.notInterested),C(`following`),await T.m(),Ya(),Ga(t,n),W.T||D(Error(`resync is not ready - this should be a one-time error, reload to fix.`),`Mrx148`),Object.values(Q.authorDict).forEach(e=>{e.lastChecked=T.e.following.lastRun[e.id]?.finish||0}),s(51,Q),qa=[...t.willAddToArchive,...t.alreadyInArchive],t.alreadyInArchive.length>40&&i.$e?s(44,qa):Za()},lt(e){`${e.length}`,qa=e,Za()}};let $a=!1,eo=!1;async function*to(){let e=E.f;$a=!1;let t=`0`,r=!0,i={g:0,w:0,p:0,M:0};for(;;){await ia(5e3);let a=new B(`likes`).P(t).b(16),o=[],c={};try{for(;!navigator.onLine;)await n(1e3);if(E.t(e,`scroll down likes`))break;let t=await window.fetch(a.y(),{credentials:`include`}),r=null;if({err:r,json:c}=await F(t,`gab45`),r)throw r;if(c.statusCode!=0){if(c.type===`verify`){D(Error(`need to solve captcha`),`fl39`);break}throw Error(`code: ${c.code} ${c.type}`)}Array.isArray(c.itemList)&&Zi(`likes`,c,c.itemList.some(e=>!!e?.imagePost)),Lr.Ae(c.itemList,`likes`),o=c.itemList?.map?.(cr)}catch(e){if(i.g++,i.g<=3){`${i.g}`,await n(i.g*7e3);continue}if(!(c.cursor&&c.cursor!=t)){if(e.message.includes(`gab45`)){eo||D(e,`Gqh894 tiktok server rejects requisition of Likes list`),s(46,!0),await n(3e5),s(46,!1);continue}D(e,`Yzu175`);break}}if(i.g=0,s(46,!1),!c.hasMore||c.cursor!=`0`&&c.cursor!=`-1`)i.M=0;else if(D(Error(`cursor is ${c.cursor} but hasMore is ${c.hasMore}`),`Kpd036`,`silently`),i.M++,i.M<3)continue;if(o){eo=!0;let e=o.some(e=>!U(e));if(!e&&i.p>0&&(i.p--,`${i.p}`),e){i.p++}if(i.w=0,o.filter(U).length===0&&o.length>9&&i.p>10){D(Error(`some component in the tiktok server is temporarily unstable. Wait a few hours and try again.`),`Xjo996`);i.p=0;continue}yield o.filter(mr)}if({cursor:t,hasMore:r}=c,!r&&t==`0`&&($a=!0),t==`-1`&&D(Error(`cursor is -1`),`Etr208`,`silently`),t==`0`||t==`-1`||!t)break}}const no=[];let ro=0;const io={B:0,j(){let e=new Set(T.e.likes.officialList),t=0;for(let n of T.e.likes.downloaded)e.has(n)||t++;return t},he(){s(30,this.j())},me(){s(32,this.j()-this.B)}};async function*ao(){no.length=0,ro=0,io.B=io.j();for await(let e of to()){no.push(...e),s(25,no.length);for(let t of e)Mr(t,`liked`);await oo(no);for(let t of e)ro++,yield t}}async function oo(e){let t=T.e.likes.officialList.length;T.e.likes.officialList=Wi(e.map(e=>e.id),T.e.likes.officialList),t!==T.e.likes.officialList.length&&(io.me(),C(`mainOrLikes`),await T.m())}const so=new class{get#e(){return T.e.likes.downloaded.size>=ln()}async F(){let e=E.f;await this.#t();let t=!1;window.__tttIsDownloading=!0;window.__tttSyncKeepAlive&&window.__tttSyncKeepAlive();window.__renderMiniBadge&&window.__renderMiniBadge();for await(let r of ao()){if(window.__tttStop){await(window.__tttWaitResume?window.__tttWaitResume():Promise.resolve())}if(E.t(e,`before preparing a liked item`))return;if(!r.imagePost&&r.id&&!T.e.likes.downloaded.has(r.id)&&(!r.bestQuality?.url||!r.video?.cover)&&window.__tttHydrateItemIfNeeded){await window.__tttHydrateItemIfNeeded(r,`liked`,ro)}if(!U(r)){if(!r.imagePost&&r.id&&!T.e.likes.downloaded.has(r.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(r,`liked`,`Qkc489`,`TikTok Web ẩn stream MP4`,ro)}continue;}let i=new ei(r,`liked`),a=i.R;if((!t||a)&&(a||!i.D)&&(!a&&!this.#e&&s(26,ro),await i.oe()&&!i.D)){if(this.#e&&!i.R){t=!0,s(24,`downloading(capped)`);continue}for(;!navigator.onLine;)await n(1e3);if(E.t(e,`loop download liked items`))return;N.I=ro;i.Q(a?{nowAt:ro,report:e=>s(26,e)}:void 0).then(async()=>{if(!T.e.likes.downloaded.has(r.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(r,`liked`,`UrSkip`,`Codec/metadata cần cứu hộ`,ro)}}).catch(async err=>{D(err,`ll107`,`silently`);if(!T.e.likes.downloaded.has(r.id)&&window.__tttRescueOrPythonFallback){await window.__tttRescueOrPythonFallback(r,`liked`,`ll107`,err&&err.message||String(err),ro)}});await ti();}}E.t(e,`after loop download liked items`)||(no.length===0?s(10):t?this.#n(`done(capped)`):this.#n(`done`))}async#t(){T.e.likes.lastRun.start=Date.now(),C(`mainOrLikes`),vr.ae().catch(e=>{D(e,`ll147`,`silently`)}),s(25,0),s(23,T.e.likes.downloaded.size),s(24,`downloading`),o(20,`likes`),await n(4e3)}async#n(e){$a&&(T.e.likes.lastRun.finish=Date.now(),T.e.likes.numDisappeared=T.e.likes.total-no.length),C(`mainOrLikes`);let t={total:T.e.likes.total,officialListLength:T.e.likes.officialList.length,numMp4InLocalFolder:T.e.likes.downloaded.size,status:e};io.he(),await n(200),o(12,t),s(24,e),T.catchUp(),T.X()}};async function co(e,t){e.qualities={};try{e.qualities=await x(await(await(await(await(await t.getDirectoryHandle(`data`,{create:!1})).getDirectoryHandle(`.appdata`,{create:!1})).getFileHandle(`db_qualities.js`,{create:!1})).getFile()).text())}catch(e){if(C(`qualities`),e.name===`NotFoundError`)return;console.warn(`Could not load db_qualities.js; an empty cache will replace it and quality records will be rebuilt as videos are processed.`,e)}}function $(e){s(6,e)}let lo=!1;async function uo(e,t,n){let r=await n(u(e));if(E.t(t))return!1;if(r)return lo||!O.u.behavior.hasCreatedArchiveFolder?!0:($({folderStatus:`unexpectedly_empty`}),lo=!0,!1);try{let r=await n(e.getDirectoryHandle(`data`));return!(E.t(t)||(await n(r.getDirectoryHandle(`.appdata`)),E.t(t)))}catch(e){if(e instanceof DOMException&&e.name===`TimeoutError`)throw e;return E.t(t)||$({folderStatus:`content_seems_wrong`}),!1}}async function fo(e,t){try{await _(await d(e,`data/.appdata`),t)}catch(e){D(e,`Gls548`)}}async function po(e){let t=await m(e,`data/.appdata/db.js`);return t?(v.O=!0,t):(t===``&&await fo(e,`db.js`),t=await m(e,`data/.appdata/db_likes.js`),t)}async function mo(e){let t=await m(e,`data/.appdata/dba.js`);return t?(v.O=!0,await x(t)):(t===``&&await fo(e,`dba.js`),t=await m(e,`data/.appdata/db_authors.js`),t?await x(t):structuredClone(y.authors))}async function ho(e){let t=await m(e,`data/.appdata/dbv.js`);return t?(v.O=!0,await x(t)):(t===``&&await fo(e,`dbv.js`),t=await m(e,`data/.appdata/db_videos.js`),t?await x(t):structuredClone(y.videos))}async function go(e){let t=await m(e,`data/.appdata/dbf.js`);return t?(v.O=!0,await x(t)):(t===``&&await fo(e,`dbf.js`),t=await m(e,`data/.appdata/db_following.js`),t?await x(t):structuredClone(y.following))}async function _o(e){let t=await m(e,`data/.appdata/dbvd.js`);return t?(v.O=!0,await x(t)):(t===``&&await fo(e,`dbvd.js`),t=await m(e,`data/.appdata/db_texts.js`),t?await x(t):structuredClone(y.videoDescriptions))}async function vo(e){let t=await m(e,`data/.appdata/dbb.js`);return t?(v.O=!0,await x(t)):(t===``&&await fo(e,`dbb.js`),t=await m(e,`data/.appdata/db_bookmarked.js`),t?await x(t):structuredClone(y.bookmarked))}async function yo(e){try{let{id:t,uid:n,uniqueId:r,nickname:i}=O.u.profile,a,o=await po(e);if(!o)a=structuredClone(y),C(`mainOrLikes`),C(`authors`),C(`videos`),C(`videoDescriptions`),C(`following`),C(`bookmarked`),C(`qualities`);else{if(a=await x(o),a.user.id.length>0&&a.user.id!==t)return $({folderStatus:`belongs_to_another_tiktok_account`,belongsToUser:a.user.uniqueId}),null;if(a.schemaVersion>=6){let[t,n,r,i]=await Promise.all([mo(e),ho(e),go(e),_o(e)]);a.authors=t,a.videos=n,a.following=r,a.videoDescriptions=i}if(a.schemaVersion>=7){let t=await vo(e);a.bookmarked=t}a.schemaVersion>=8&&await co(a,e)}return(a.user.uid!==n||a.user.id!==t||a.user.uniqueId!==r||a.user.nickname!==i)&&(a.user={uid:n,id:t,uniqueId:r,nickname:i},C(`mainOrLikes`)),a}catch(e){return D(e,`Tjf985`,`silently`),$({folderStatus:`corrupted`}),null}}let bo,xo,So=!1,Co=!1,wo=0,To;function Eo(e){if(e&&(E.f++,N.H=e,`${e}`),Co){e&&(To={category:e,missionId:E.f});return}if(!T.a){bo=e,s(5),Do();return}try{switch(e||bo){case`likes`:so.F();break;case`following`:i.z?Qa.F():si.F();break;case`bookmarked`:fa.F();break;default:throw Error(`whatToDownload is undefined`)}}catch(e){D(e,`db116`);return}}async function Do(){let e=++wo,t=E.f;if(!i.Ge)return;$({folderStatus:`checking_saved_folder`});let n=await Oo();e!==wo||E.t(t)||Co||(xo=n,$(xo?{folderStatus:`offer_reuse`,savedFolderName:xo.name}:{folderStatus:`not_provided`}))}async function Oo(){try{let e=await je.ee(`archiveFolderHandle`);if(e?.kind===`directory`)return e}catch(e){D(e,`Szk285`,`silently`)}}async function ko(e){if(Co)return;Co=!0,wo++;let t=E.f,n=e?.reuseLastFolder===!0,r=!1;try{let e;if(n){if(!i.Ge||!xo){$({folderStatus:`not_provided`});return}e=xo}else{let n=So?`videos`:await Oo()||`videos`;if(E.t(t))return;$({folderStatus:`awaiting_os_window`}),e=await showDirectoryPicker({startIn:n,mode:`readwrite`})}E.t(t)||(r=await jo(e,t,n))}catch{E.t(t)||(n&&(So=!0),$({folderStatus:n?`saved_folder_unavailable`:`not_provided`}))}finally{if(Co=!1,To){let e=To;To=void 0,E.t(e.missionId)||Eo(e.category)}}r&&!E.t(t)&&Eo()}async function Ao(e,t,r){let i,a=r?new Promise(function(e,t){i=setTimeout(function(){t(new DOMException(`Timed out checking the saved archive folder.`,`TimeoutError`))},1e4)}):void 0;function o(e){return a?Promise.race([e,a]):e}try{$({folderStatus:`awaiting_permission`});let r=await o(e.queryPermission({mode:`readwrite`}));return E.t(t)||(r===`prompt`&&(r=await o(e.requestPermission({mode:`readwrite`}))),E.t(t))?!1:r===`granted`?($({folderStatus:`success`}),await o(n(100)),!E.t(t)&&await uo(e,t,o)):($({folderStatus:`not_provided`}),!1)}finally{clearTimeout(i)}}async function jo(e,t,n){if(!await Ao(e,t,n)||E.t(t))return!1;let r=await yo(e);if(!r||E.t(t))return!1;W.T||c(`is_resync_ready`);let i=r.schemaVersion;try{await T._e(e,r)}catch(e){return T.a=null,T.e=null,D(e,`db110`),!1}try{s(55,{uid:r.user.uid,localMp4QualityUpgrade:i<8&&r.schemaVersion>=8})}catch{}return!0}async function Mo(e,t){switch(e){case 12:ko(t);break;case 1:Eo(`likes`);break;case 18:Eo(`bookmarked`);break;case 2:Eo(`following`);break;case 3:Fo();break;case 4:Ne(t);break;case 0:try{if(s(0,`1.12.84`),W.Je(),z.r===`populating`)break;if(z.r===`unset`&&await z.ae(),z.r===`error`)throw Error(`error obtaining login status`);z.r===`done`&&s(4,z.x),l(2),a.We||s(35)}catch(e){D(e,`Hrd471`)}finally{z._t(),z.vt()}break;case 7:O.J(t);break;case 8:try{Tr.ut(),i.z?Qa.xe(t):si.xe(t)}catch(e){D(e,`om161`)}break;case 9:Dr(t);break;case 13:location.href=`https://www.tiktok.com`;break;case 16:X.d(`captcha_solved`);break;case 14:location.href=`chrome://extensions/`;break;case 15:history.replaceState(null,``,`/`);break;case 17:E.de(`because requested by ui`),!i.z&&document.documentElement.style.pointerEvents!==``&&(J.ke(),on.$(),yr());break;case 19:Qa.lt(t)}}function No(){window.addEventListener('message',Ro);e.onmessage=Io;t.onmessage=Ui;}function Po(){window.removeEventListener('message',Ro);e.onmessage=null;e.close();t.onmessage=null;t.close();}function Fo(){wi(),E.de(`because closing app`),document.getElementById(`myfaveTTT-container`)?.remove(),document.body.classList.remove(`pushed-by-myfaveTTT`),Po()}async function Io(t){try{let{direction:n,type:r,payload:s}=t.data;if(n===12){if(r===14){e.postMessage({direction:12,type:15});return}if(r===15){Fo(),alert(`Not loading myFaveTT sidebar, because it's already running in another tab.`);return}}if(r===100){a.Re=!0,o(3,s);return}if(r===102){o(19,s);return}if(r===101){a.xt&&(i.z||di(s));return}}catch(e){D(e,`om41`)}}const Lo=Date.now();async function Ro(e){try{if(!e||!e.data||typeof e.data!=='object')return;let t=e.origin||'';let{direction:n,type:r,payload:a}=e.data;if(!/^(https:\/\/(www\.)?tiktok\.com(:\d+)?|chrome-extension:\/\/)/.test(t))return;if(n===3&&r===`open_cleanup_manager`){window.__tttOpenCleanupModal&&window.__tttOpenCleanupModal();return;}if(n===3&&Mo(r,a).catch(e=>{D(e,`om93`)}),n===0)switch(r){case 16:Date.now()-Lo<5e3&&(location.href=`https://www.tiktok.com`);return}if(n===7)switch(r){case`resync_is_ready`:W.pt(a);return;case`resynced`:{let{tempStorageKey:e,arrayBuffer:t,remux:n}=a;M.dt(e,t),n?.issue&&j.ne(`MP4 remux fallback`,n.issue.stage);return}}}catch(e){D(e,`om136`)}}try{No(),Ci(),e.postMessage({direction:12,type:14})}catch(e){D(e,`st8`)}
;try{window.__tttInternal={T:T,O:O,Mr:Mr,C:C,postUI:s,getFileHandle:f,writeFile:p,writeBlobStream:Hr,isRecorded:K,M:M,W:W,B:B,Bn:Bn,Hn:Hn,z:z};}catch(_){}
/* ===== MYFAVETTT STANDALONE MULTI-STRATEGY RESCUE + AUTO PYTHON FALLBACK ===== */
(function(){
if(window.__tttPatched) return;
window.__tttPatched = true;

window.__tttStop = false;
window.__tttIsDownloading = false;
window.__tttCurrent = null;
window.__tttLastKey = "";
window.__tttLog = [];
window.__tttFetchLog = [];
window.__tttWaiters = [];
window.__tttStats = { addonDirect: 0, addonRescued: 0, pythonRescued: 0, finalFailed: 0 };
window.__tttPythonAvailable = null; // null = unknown, true = ready, false = standalone-only

// Settings persisted in localStorage
window.__tttAutoSkip = localStorage.getItem('ttt_auto_skip') !== 'false';
window.__tttUseStandaloneRescue = localStorage.getItem('ttt_standalone_rescue') !== 'false'; // Mặc định BẬT (100% độc lập trong Addon)
window.__tttUsePythonFallback = localStorage.getItem('ttt_python_fallback') !== 'false';     // Mặc định BẬT (Tự động bỏ qua êm nếu máy không cài Python)

function __tttGetInternal(){
  return window.__tttInternal || {};
}

function __tttGetState(){
  var intl = __tttGetInternal();
  return (intl.T && intl.T.e) || (typeof T !== 'undefined' && T && T.e) || (typeof O !== 'undefined' && O && O.e) || null;
}

function __tttGetRootDir(){
  var intl = __tttGetInternal();
  return (intl.T && intl.T.a) || (typeof T !== 'undefined' && T && T.a) || (typeof O !== 'undefined' && O && O.a) || window.__tttManualRootDir || null;
}

function __tttLoadQueue(){
  try {
    var raw = localStorage.getItem('ttt_failed_queue');
    var parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch(e) {
    return [];
  }
}
window.__tttFailedQueue = __tttLoadQueue();

// ==================== CẦU NỐI IPC TỚI CONTENT SCRIPT / SERVICE WORKER ====================
var __tttReqSeq = 0;
var __tttPendingReqs = new Map();

window.addEventListener('message', function(evt){
  if(!evt || !evt.data || evt.data.type !== 'myfaveTTT:sw_response') return;
  var reqId = evt.data.reqId;
  var entry = __tttPendingReqs.get(reqId);
  if(entry){
    __tttPendingReqs.delete(reqId);
    clearTimeout(entry.timer);
    entry.resolve(evt.data.result);
  }
});

function __tttCallSW(action, payload, timeoutMs){
  return new Promise(function(resolve){
    var reqId = 'req_' + Date.now() + '_' + (++__tttReqSeq);
    var ms = timeoutMs || 30000;
    var timer = setTimeout(function(){
      __tttPendingReqs.delete(reqId);
      resolve({ success: false, error: 'sw_timeout_' + ms + 'ms' });
    }, ms);
    __tttPendingReqs.set(reqId, { resolve: resolve, timer: timer });
    window.postMessage({
      type: 'myfaveTTT:sw_request',
      reqId: reqId,
      action: action,
      payload: payload || {}
    }, '*');
  });
}
window.__tttCallSW = __tttCallSW;

// ==================== 4-LAYER UNSTOPPABLE BACKGROUND KEEP-ALIVE & UNTHROTTLED SW SLEEP ====================
window.__tttKeepAliveActive = false;
window.__tttKeepAliveLayers = { swPort: false, webLock: false, webrtcLoopback: false };
window.__tttActiveSleepCancels = new Set();
var __tttWebLockRelease = null;
var __tttRtcState = null;

function __tttWakeInterruptibleSleeps(){
  var fns = Array.from(window.__tttActiveSleepCancels);
  window.__tttActiveSleepCancels.clear();
  for(var i = 0; i < fns.length; i++){
    try { fns[i](); } catch(_){}
  }
}
window.__tttWakeInterruptibleSleeps = __tttWakeInterruptibleSleeps;

// Bộ ngủ chính xác qua Service Worker (miễn nhiễm 100% Intensive Background Tab Throttling 60s của Chrome/Edge)
window.__tttUnthrottledSleep = async function(ms, shouldAbortFn){
  var totalMs = Math.max(0, Number(ms) || 0);
  if(totalMs <= 0) return ms;
  var deadline = Date.now() + totalMs;
  var interruptible = (typeof shouldAbortFn === 'function');

  while(Date.now() < deadline){
    if(interruptible && shouldAbortFn()) break;
    var rem = deadline - Date.now();
    if(rem <= 0) break;
    var slice = Math.min(10000, rem);
    var sleepId = 'slp_' + Date.now() + '_' + (++__tttReqSeq);

    var swRes = await new Promise(function(resolve){
      var settled = false;
      var cancelFn = null;
      function done(val){
        if(settled) return;
        settled = true;
        if(cancelFn) window.__tttActiveSleepCancels.delete(cancelFn);
        resolve(val);
      }
      if(interruptible){
        cancelFn = function(){
          __tttCallSW('SW_SLEEP_CANCEL', { sleepId: sleepId }, 2000).catch(function(){});
          done({ success: true, ok: true, cancelled: true });
        };
        window.__tttActiveSleepCancels.add(cancelFn);
      }
      __tttCallSW('SW_SLEEP', { sleepId: sleepId, ms: slice }, slice + 5000).then(done);
    });

    if(interruptible && shouldAbortFn()) break;
    if(!swRes || swRes.success === false){
      var fallbackRem = Math.min(slice, Math.max(0, deadline - Date.now()));
      if(fallbackRem > 0){
        await new Promise(function(r){ setTimeout(r, fallbackRem); });
      }
    }
  }
  return ms;
};

async function __tttStartWebRtcLoopback(){
  if(__tttRtcState || typeof RTCPeerConnection === 'undefined') return;
  var state = { pc1: null, pc2: null, dc: null, active: true };
  __tttRtcState = state;
  try {
    var pc1 = new RTCPeerConnection({ iceServers: [] });
    var pc2 = new RTCPeerConnection({ iceServers: [] });
    state.pc1 = pc1;
    state.pc2 = pc2;
    pc1.onicecandidate = function(e){
      if(e && e.candidate && state.active) pc2.addIceCandidate(e.candidate).catch(function(){});
    };
    pc2.onicecandidate = function(e){
      if(e && e.candidate && state.active) pc1.addIceCandidate(e.candidate).catch(function(){});
    };
    var dc = pc1.createDataChannel('ttt_keepalive');
    state.dc = dc;
    window.__tttKeepAliveLayers.webrtcLoopback = true;
    pc2.ondatachannel = function(ev){
      if(ev && ev.channel) ev.channel.onmessage = function(){};
    };
    var offer = await pc1.createOffer();
    if(!state.active) return;
    await pc1.setLocalDescription(offer);
    await pc2.setRemoteDescription(offer);
    var answer = await pc2.createAnswer();
    if(!state.active) return;
    await pc2.setLocalDescription(answer);
    await pc1.setRemoteDescription(answer);
    (async function pingLoop(){
      while(state.active && __tttRtcState === state){
        await window.__tttUnthrottledSleep(10000, function(){ return !state.active; });
        if(!state.active) break;
        try {
          if(dc.readyState === 'open') dc.send('ping');
        } catch(_){}
      }
    })();
  } catch(_){
    __tttStopWebRtcLoopback();
  }
}

function __tttStopWebRtcLoopback(){
  var st = __tttRtcState;
  __tttRtcState = null;
  window.__tttKeepAliveLayers.webrtcLoopback = false;
  if(!st) return;
  st.active = false;
  try { if(st.dc) st.dc.close(); } catch(_){}
  try { if(st.pc1) st.pc1.close(); } catch(_){}
  try { if(st.pc2) st.pc2.close(); } catch(_){}
}

window.__tttSyncKeepAlive = function(){
  var clRunning = !!(window.__tttCleanupState && window.__tttCleanupState.running);
  var dlRunning = !!(window.__tttIsDownloading && !window.__tttStop);
  var retryRunning = !!window.__tttRetryRunning;
  var wantActive = clRunning || dlRunning || retryRunning;

  if(wantActive && !window.__tttKeepAliveActive){
    window.__tttKeepAliveActive = true;
    window.__tttKeepAliveLayers.swPort = true;
    window.postMessage({ type: 'myfaveTTT:keepalive_set', active: true }, '*');
    if(navigator.locks && typeof navigator.locks.request === 'function' && !__tttWebLockRelease){
      try {
        var holdPromise = new Promise(function(resolve){ __tttWebLockRelease = resolve; });
        window.__tttKeepAliveLayers.webLock = true;
        navigator.locks.request('myfaveTTT_active_job_' + window.__tttSessionToken, function(){
          return holdPromise;
        }).catch(function(){});
      } catch(_){}
    }
    __tttStartWebRtcLoopback();
  } else if(!wantActive && window.__tttKeepAliveActive){
    window.__tttKeepAliveActive = false;
    window.__tttKeepAliveLayers.swPort = false;
    window.postMessage({ type: 'myfaveTTT:keepalive_set', active: false }, '*');
    if(__tttWebLockRelease){
      var rel = __tttWebLockRelease;
      __tttWebLockRelease = null;
      window.__tttKeepAliveLayers.webLock = false;
      try { rel(); } catch(_){}
    }
    __tttStopWebRtcLoopback();
    __tttWakeInterruptibleSleeps();
  }
};

// Stream binary (MP4 / Cover) qua Port chunked từ Service Worker (vượt CORS + không bị giới hạn 10MB IPC)
function __tttFetchBinaryViaSW(url, referer, timeoutMs){
  if(!url) return Promise.resolve(null);
  return new Promise(function(resolve){
    var streamId = 'str_' + Date.now() + '_' + (++__tttReqSeq);
    var chunks = [];
    var totalLen = 0;
    var done = false;
    var ms = timeoutMs || 75000;

    function finish(buf){
      if(done) return;
      done = true;
      clearTimeout(timer);
      window.removeEventListener('message', onChunk);
      resolve(buf);
    }

    var timer = setTimeout(function(){
      finish(null);
    }, ms);

    function onChunk(evt){
      if(!evt || !evt.data || evt.data.streamId !== streamId) return;
      var d = evt.data;
      if(d.type === 'myfaveTTT:stream_chunk'){
        try {
          var bin = atob(d.b64 || '');
          var arr = new Uint8Array(bin.length);
          for(var i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i);
          chunks.push(arr);
          totalLen += arr.byteLength;
        } catch(e){
          finish(null);
        }
      } else if(d.type === 'myfaveTTT:stream_end'){
        if(!d.success || totalLen === 0){
          finish(null);
          return;
        }
        var merged = new Uint8Array(totalLen);
        var offset = 0;
        for(var j = 0; j < chunks.length; j++){
          merged.set(chunks[j], offset);
          offset += chunks[j].byteLength;
        }
        chunks = [];
        finish(merged.buffer);
      }
    }

    window.addEventListener('message', onChunk);
    window.postMessage({
      type: 'myfaveTTT:stream_start',
      streamId: streamId,
      url: url,
      referer: referer || 'https://www.tiktok.com/'
    }, '*');
  });
}
window.__tttFetchBinaryViaSW = __tttFetchBinaryViaSW;

// Kiểm tra MP4 hợp lệ bằng cây box ISO BMFF (moov -> trak -> mdia -> hdlr === 'vide'), chặn tuyệt đối file chỉ có nhạc nền!
function __tttIsValidMp4Buffer(buf){
  if(!buf || buf.byteLength < 4096) return false;
  try {
    var u8 = new Uint8Array(buf);
    var dv = new DataView(buf);
    var headLen = Math.min(64, u8.length);
    var headStr = '';
    for(var h = 0; h < headLen; h++) headStr += String.fromCharCode(u8[h]);
    if(headStr.indexOf('<!DOCTYPE') === 0 || headStr.indexOf('<html') === 0 || headStr.indexOf('{') === 0) return false;
    if(headStr.indexOf('ftyp') < 0 && headStr.indexOf('moov') < 0 && headStr.indexOf('mdat') < 0) return false;

    function readFourCC(off){
      return String.fromCharCode(u8[off], u8[off + 1], u8[off + 2], u8[off + 3]);
    }
    function scanBoxes(start, end, depth){
      var pos = start;
      while(pos + 8 <= end){
        var sz = dv.getUint32(pos, false);
        var tp = readFourCC(pos + 4);
        var hdr = 8;
        if(sz === 1){
          if(pos + 16 > end) break;
          var hi = dv.getUint32(pos + 8, false);
          var lo = dv.getUint32(pos + 12, false);
          sz = hi * 4294967296 + lo;
          hdr = 16;
        } else if(sz === 0){
          sz = end - pos;
        }
        if(sz < hdr || pos + sz > end) break;
        if(tp === 'hdlr'){
          if(sz >= hdr + 12 && readFourCC(pos + hdr + 8) === 'vide'){
            return true;
          }
        } else if((tp === 'moov' || tp === 'trak' || tp === 'mdia' || tp === 'minf' || tp === 'stbl') && depth < 6){
          if(scanBoxes(pos + hdr, pos + sz, depth + 1)) return true;
        }
        pos += sz;
      }
      return false;
    }
    return scanBoxes(0, u8.length, 0);
  } catch(e){
    return false;
  }
}
window.__tttIsValidMp4Buffer = __tttIsValidMp4Buffer;

// ==================== ĐÁNH DẤU PHIÊN THƯ MỤC ĐỂ PYTHON TỰ DÒ ĐƯỜNG DẪN ====================
window.__tttSessionToken = 'ttt_' + Date.now() + '_' + Math.random().toString(36).slice(2, 10);

async function __tttWriteBridgeSessionMarker(rootDir){
  try {
    var dir = rootDir || __tttGetRootDir();
    if(!dir) return;
    var marker = {
      sessionToken: window.__tttSessionToken,
      folderName: dir.name || '',
      updatedAt: new Date().toISOString()
    };
    await __writeTextToFileHandle(dir, 'data/.appdata/bridge_session.json', JSON.stringify(marker, null, 2));
  } catch(_){}
}
window.__tttWriteBridgeSessionMarker = __tttWriteBridgeSessionMarker;

async function __writeTextToFileHandle(rootDir, relPath, text){
  try {
    var parts = relPath.split('/');
    var fileName = parts.pop();
    var dir = rootDir;
    for(var i = 0; i < parts.length; i++){
      dir = await dir.getDirectoryHandle(parts[i], { create: true });
    }
    var handle = await dir.getFileHandle(fileName, { create: true });
    var writable = await handle.createWritable();
    await writable.write(text);
    await writable.close();
    return true;
  } catch(err){
    return false;
  }
}
window.__writeCookieToFileHandle = __writeTextToFileHandle;

async function __writeBufferToFileHandle(rootDir, relPath, arrayBuf){
  try {
    var parts = relPath.split('/');
    var fileName = parts.pop();
    var dir = rootDir;
    for(var i = 0; i < parts.length; i++){
      dir = await dir.getDirectoryHandle(parts[i], { create: true });
    }
    var handle = await dir.getFileHandle(fileName, { create: true });
    var writable = await handle.createWritable();
    await writable.write(new Blob([arrayBuf]));
    await writable.close();
    return true;
  } catch(err){
    return false;
  }
}

// Kiểm tra video đã nằm trong danh sách downloaded của Addon chưa
function __tttIsAlreadyDownloaded(vidId, category, authorId){
  var state = __tttGetState();
  if(!state || !vidId) return false;
  vidId = String(vidId);
  var cat = String(category || '').toLowerCase();
  if(cat === 'liked' || cat === 'likes' || cat === 'l'){
    return !!(state.likes && state.likes.downloaded && state.likes.downloaded.has(vidId));
  }
  if(cat === 'following' || cat === 'f'){
    var aid = String(authorId || '');
    return !!(aid && state.following && state.following.authorItems && state.following.authorItems[aid] && state.following.authorItems[aid].inFolder && state.following.authorItems[aid].inFolder.has(vidId));
  }
  return !!(state.bookmarked && state.bookmarked.downloaded && state.bookmarked.downloaded.has(vidId));
}
window.__tttIsAlreadyDownloaded = __tttIsAlreadyDownloaded;

// Cập nhật trực tiếp bộ nhớ sống T.e của Addon (Zero-Race-Condition với db_*.js)
async function __tttMarkSavedInAddonDB(item, category, sizeBytes){
  try {
    var intl = __tttGetInternal();
    var state = __tttGetState();
    if(!state || !item || !item.id) return false;
    var vidId = String(item.id);
    var catType = (category === 'l' || category === 'likes') ? 'liked' : (category === 'f' ? 'following' : (category || 'bookmarked'));
    var authorObj = item.author || {};
    var authorId = String(authorObj.id || item.authorId || 'unknown');
    var uniqueId = String(authorObj.uniqueId || item.authorUniqueId || authorId);
    var nickname = String(authorObj.nickname || uniqueId);

    // Đảm bảo cấu trúc item đầy đủ cho Mr() hoặc tự cập nhật state
    if(!state.videoDescriptions) state.videoDescriptions = {};
    if(item.desc || item.title){
      state.videoDescriptions[vidId] = item.desc || item.title;
      if(intl.C) intl.C('videoDescriptions');
    }

    if(!state.videos) state.videos = {};
    var sizeMb = ((Number(sizeBytes) || 0) / (1024 * 1024)).toFixed(1) + 'MB';
    var prevVid = state.videos[vidId] || {};
    state.videos[vidId] = Object.assign({}, prevVid, {
      authorId: authorId,
      createTime: item.createTime || prevVid.createTime || Math.floor(Date.now() / 1000),
      itemMute: !!item.itemMute,
      diggCount: (item.stats && item.stats.diggCount) || prevVid.diggCount || 0,
      playCount: (item.stats && item.stats.playCount) || prevVid.playCount || 0,
      audioId: (item.music && item.music.id) || prevVid.audioId || '',
      size: sizeMb
    });
    if(intl.C) intl.C('videos');

    if(catType !== 'following' && authorId && authorId !== 'unknown'){
      if(!state.authors) state.authors = {};
      var prevAuth = state.authors[authorId] || { uniqueIds: [], nicknames: [], followerCount: 0, heartCount: 0, videoCount: 0 };
      var uids = Array.from(new Set([uniqueId].concat(prevAuth.uniqueIds || []).filter(Boolean)));
      var nicks = Array.from(new Set([nickname].concat(prevAuth.nicknames || []).filter(Boolean)));
      state.authors[authorId] = Object.assign({}, prevAuth, { uniqueIds: uids, nicknames: nicks });
      if(intl.C) intl.C('authors');
    }

    if(catType === 'liked'){
      state.likes.downloaded.add(vidId);
      if(intl.C) intl.C('mainOrLikes');
      if(intl.postUI) intl.postUI(23, state.likes.downloaded.size);
    } else if(catType === 'bookmarked'){
      state.bookmarked.downloaded.add(vidId);
      if(intl.C) intl.C('bookmarked');
      if(intl.postUI) intl.postUI(41, { numLocalMp4: state.bookmarked.downloaded.size });
    } else if(catType === 'following'){
      if(!state.following.authorItems[authorId]){
        state.following.authorItems[authorId] = { inFolder: new Set(), disappeared: new Set() };
      }
      state.following.authorItems[authorId].inFolder.add(vidId);
      if(intl.C) intl.C('following');
      if(intl.postUI) intl.postUI(29, { authorId: authorId, count: state.following.authorItems[authorId].inFolder.size });
    }

    if(intl.T && typeof intl.T.m === 'function'){
      await intl.T.m();
    }

    // Tự động xóa khỏi failed queue nếu từng bị ghi lỗi trước đó
    var beforeLen = window.__tttFailedQueue.length;
    window.__tttFailedQueue = window.__tttFailedQueue.filter(function(q){ return String(q.id) !== vidId; });
    if(window.__tttFailedQueue.length !== beforeLen){
      __tttSaveQueue();
    }
    __renderMiniBadge();
    return true;
  } catch(err){
    console.warn('[myfaveTTT] Lỗi cập nhật DB nội bộ:', err);
    return false;
  }
}
window.__tttMarkSavedInAddonDB = __tttMarkSavedInAddonDB;

// ==================== TẦNG 1: STANDALONE IN-ADDON MULTI-STRATEGY RESCUE (0 PHỤ THUỘC NGOÀI) ====================
// Hydrate lại item bị thiếu bestQuality.url / cover / duration ngay trước khi U(t) kiểm tra
window.__tttHydrateItemIfNeeded = async function(item, category, nowAt){
  try {
    if(!window.__tttUseStandaloneRescue) return item;
    if(!item || item.imagePost || !item.id) return item;
    var authorId = (item.author && item.author.id) || '';
    if(__tttIsAlreadyDownloaded(item.id, category, authorId)) return item;

    var hasUrl = !!(item.bestQuality && item.bestQuality.url);
    var hasCover = !!(item.video && item.video.cover);
    if(hasUrl && hasCover){
      if(!item.video.duration) item.video.duration = 15;
      if(!item.video.id) item.video.id = item.id;
      if(!item.video.format) item.video.format = 'mp4';
      return item;
    }

    // Báo ngay số thứ tự đang xử lý lên Sidebar thay vì để chữ skip..
    var intl = __tttGetInternal();
    if(nowAt && intl.postUI){
      if(category === 'bookmarked') intl.postUI(41, { nowAt: nowAt });
      else if(category === 'liked') intl.postUI(26, nowAt);
    }

    var uniqueId = (item.author && item.author.uniqueId) || '';
    var pageUrl = __vidUrl(item.id, uniqueId);
    var resolved = await __tttCallSW('STANDALONE_RESOLVE_VIDEO', {
      videoId: String(item.id),
      author: uniqueId,
      pageUrl: pageUrl,
      isPrivateAuthor: !!(item.author && item.author.privateAccount),
      preferAvc: (window.__tttGetInternal && __tttGetInternal().O && __tttGetInternal().O.u && __tttGetInternal().O.u.preferences && __tttGetInternal().O.u.preferences.downloadBestQuality === false)
    }, 120000);
    item.__tttStandaloneTried = true;

    if(resolved && (resolved.permanentDeleted || resolved.permanentMutedShop)){
      item.__tttPermanentDeleted = true;
      item.__tttPermanentReason = resolved.error || 'Video đã bị xóa hoặc bị tắt tiếng bản quyền trên TikTok';
      return item;
    }
    if(resolved && resolved.isImagePost){
      item.imagePost = { images: [1] };
      return item;
    }

    if(resolved && resolved.success && resolved.candidates && resolved.candidates.length > 0){
      var best = resolved.candidates[0];
      if(!item.video) item.video = {};
      item.video.id = item.id;
      item.video.format = 'mp4';
      item.video.duration = item.video.duration || resolved.duration || 15;
      item.video.playAddr = best.url;
      if(!item.video.cover && resolved.cover){
        item.video.cover = resolved.cover;
      }
      item.bestQuality = {
        url: best.url,
        width: best.width || 576,
        bitrate: best.bitrate || 1000000,
        size: best.size || 1048576,
        codec: best.codec || 'avc'
      };
      item.__tttCandidateUrls = resolved.candidates.map(function(c){ return c.url; });
      if(resolved.desc && !item.desc) item.desc = resolved.desc;
      if(resolved.authorId && (!item.author || !item.author.id)){
        item.author = Object.assign({}, item.author || {}, {
          id: resolved.authorId,
          uniqueId: resolved.uniqueId || uniqueId,
          nickname: resolved.nickname || uniqueId
        });
      }
    }
  } catch(e){
    console.warn('[myfaveTTT:Hydrate] Lỗi hydrate item:', e);
  }
  return item;
};

// Cứu tải MP4 ngay bên trong ei.#a(e) (trả về ArrayBuffer hợp lệ để s.js tự ghi đĩa chuẩn 100%)
window.__tttStandaloneRescueMp4Buffer = async function(item){
  if(!window.__tttUseStandaloneRescue || !item || !item.id) return null;
  var uniqueId = (item.author && item.author.uniqueId) || '';
  var pageUrl = __vidUrl(item.id, uniqueId);
  var tried = new Set();
  var candidateUrls = [];

  if(item.bestQuality && item.bestQuality.url) candidateUrls.push(item.bestQuality.url);
  if(item.video && item.video.playAddr) candidateUrls.push(item.video.playAddr);
  if(item.video && item.video.downloadAddr) candidateUrls.push(item.video.downloadAddr);
  if(Array.isArray(item.__tttCandidateUrls)){
    candidateUrls = candidateUrls.concat(item.__tttCandidateUrls);
  }

  // Bước 1A: Thử tải các URL hiện có qua Service Worker (vượt CORS + tự gắn Referer + Cookie)
  for(var i = 0; i < candidateUrls.length; i++){
    var u = candidateUrls[i];
    if(!u || tried.has(u)) continue;
    tried.add(u);
    var buf1 = await __tttFetchBinaryViaSW(u, pageUrl, 60000);
    if(__tttIsValidMp4Buffer(buf1)){
      window.__tttStats.addonRescued++;
      return buf1;
    }
  }

  // Bước 1B: Gọi bộ giải mã đa chiến lược trong Service Worker (Webpage + Shop HD + Signed Mobile Feed 8404) nếu chưa gọi ở bước Hydrate
  if(item.__tttPermanentDeleted || item.__tttStandaloneTried) return null;
  var resolved = await __tttCallSW('STANDALONE_RESOLVE_VIDEO', {
    videoId: String(item.id),
    author: uniqueId,
    pageUrl: pageUrl,
    isPrivateAuthor: !!(item.author && item.author.privateAccount),
    preferAvc: false
  }, 120000);
  item.__tttStandaloneTried = true;

  if(resolved && (resolved.permanentDeleted || resolved.permanentMutedShop)){
    item.__tttPermanentDeleted = true;
    item.__tttPermanentReason = resolved.error || 'Video đã bị xóa hoặc bị tắt tiếng bản quyền trên TikTok';
    return null;
  }
  if(resolved && resolved.isImagePost){
    item.imagePost = { images: [1] };
    return null;
  }

  if(resolved && resolved.success && Array.isArray(resolved.candidates)){
    if(resolved.cover && item.video && !item.video.cover){
      item.video.cover = resolved.cover;
    }
    for(var j = 0; j < resolved.candidates.length; j++){
      var cu = resolved.candidates[j] && resolved.candidates[j].url;
      if(!cu || tried.has(cu)) continue;
      tried.add(cu);
      var buf2 = await __tttFetchBinaryViaSW(cu, pageUrl, 75000);
      if(__tttIsValidMp4Buffer(buf2)){
        window.__tttStats.addonRescued++;
        return buf2;
      }
    }
  }
  return null;
};

// Cứu tải ảnh bìa Cover qua Service Worker (nếu cover bị CORS hoặc hết hạn)
window.__tttStandaloneRescueCoverBuffer = async function(item){
  if(!item || !item.id) return null;
  var uniqueId = (item.author && item.author.uniqueId) || '';
  var pageUrl = __vidUrl(item.id, uniqueId);
  var coverUrl = (item.video && item.video.cover) || '';
  if(coverUrl){
    var cBuf = await __tttFetchBinaryViaSW(coverUrl, pageUrl, 20000);
    if(cBuf && cBuf.byteLength > 256) return cBuf;
  }
  var resolved = await __tttCallSW('STANDALONE_RESOLVE_VIDEO', {
    videoId: String(item.id),
    author: uniqueId,
    pageUrl: pageUrl
  }, 20000);
  if(resolved && resolved.cover){
    if(item.video) item.video.cover = resolved.cover;
    var cBuf2 = await __tttFetchBinaryViaSW(resolved.cover, pageUrl, 20000);
    if(cBuf2 && cBuf2.byteLength > 256) return cBuf2;
  }
  return null;
};

// Đường dẫn tương đối trong thư mục Archive chuẩn myfaveTT
function __tttRelPaths(vidId, category, authorId){
  var cat = String(category || 'bookmarked').toLowerCase();
  var folder = 'Favorites';
  if(cat === 'liked' || cat === 'likes' || cat === 'l') folder = 'Likes';
  else if(cat === 'following' || cat === 'f') folder = 'Following/' + (authorId || 'unknown');
  return {
    videoRel: 'data/' + folder + '/videos/' + vidId + '.mp4',
    coverRel: 'data/' + folder + '/covers/' + vidId + '.jpg'
  };
}

// Cứu hộ toàn phần trực tiếp bằng File System Access API trong Addon + Tự động gọi Python nếu Addon bó tay
window.__tttRescueOrPythonFallback = async function(item, category, errCode, errMsg, nowAt){
  try {
    if(!item || item.imagePost || !item.id) return false;
    var vidId = String(item.id);
    var authorId = (item.author && item.author.id) || item.authorId || '';
    var uniqueId = (item.author && item.author.uniqueId) || item.author || '';

    if(__tttIsAlreadyDownloaded(vidId, category, authorId)){
      return true;
    }

    // Nếu Webpage Rehydration đã xác nhận link video bị xóa vĩnh viễn trên TikTok (10204/10215/10217/10221) -> Dừng nhanh ngay, không tốn thời gian thử lại
    if(item.__tttPermanentDeleted){
      window.__tttStats.finalFailed++;
      window.__tttRecordFailedVideo(item, 'DELETED', item.__tttPermanentReason || 'Video đã bị xóa trên TikTok', category);
      return false;
    }

    // Hiển thị rõ số thứ tự video đang tự cứu trên Sidebar thay vì chữ skip..
    var intl = __tttGetInternal();
    if(nowAt && intl.postUI){
      if(category === 'bookmarked') intl.postUI(41, { nowAt: nowAt });
      else if(category === 'liked') intl.postUI(26, nowAt);
    }

    var rootDir = __tttGetRootDir();
    var rels = __tttRelPaths(vidId, category, authorId || uniqueId);

    // ---- TẦNG 1 CUỐI: Thử tự tải trực tiếp trong Addon & ghi thẳng qua File System Access API ----
    if(window.__tttUseStandaloneRescue && rootDir){
      var mp4Buf = await window.__tttStandaloneRescueMp4Buffer(item);
      if(__tttIsValidMp4Buffer(mp4Buf)){
        var wroteVideo = await __writeBufferToFileHandle(rootDir, rels.videoRel, mp4Buf);
        if(wroteVideo){
          var covBuf = await window.__tttStandaloneRescueCoverBuffer(item);
          if(covBuf && covBuf.byteLength > 256){
            await __writeBufferToFileHandle(rootDir, rels.coverRel, covBuf);
          }
          await __tttMarkSavedInAddonDB(item, category, mp4Buf.byteLength);
          __tttShowToast('RESCUE OK', '✅ Addon tự cứu thành công video ' + vidId + ' (@' + (uniqueId || 'tiktok') + ') — Không cần Python!', '#00b894');
          return true;
        }
      }
    }

    // ---- TẦNG 2: Addon không tải được -> Tự động gọi ngầm Python (nếu được bật & có sẵn trên máy) ----
    var pythonReason = '';
    if(window.__tttUsePythonFallback){
      if(rootDir){
        await __tttWriteBridgeSessionMarker(rootDir);
      }
      var catShort = (category === 'liked' || category === 'likes' || category === 'l') ? 'l' : ((category === 'following' || category === 'f') ? 'following' : 'b');
      var pyRes = await __tttCallSW('PYTHON_FALLBACK_DOWNLOAD', {
        id: vidId,
        url: __vidUrl(vidId, uniqueId),
        author: uniqueId,
        authorId: String(authorId || ''),
        category: catShort,
        title: item.desc || item.title || '',
        cover: (item.video && item.video.cover) || '',
        sessionToken: window.__tttSessionToken,
        folderName: rootDir ? (rootDir.name || '') : ''
      }, 110000);

      if(pyRes && pyRes.success){
        window.__tttPythonAvailable = true;
        window.__tttStats.pythonRescued++;
        // Nếu Python trả kèm base64 (trường hợp ổ đĩa mạng không dò được đường dẫn trực tiếp), ghi qua rootDir
        if(!pyRes.writtenDirectly && pyRes.videoBase64 && rootDir){
          var bin = atob(pyRes.videoBase64);
          var arr = new Uint8Array(bin.length);
          for(var k = 0; k < bin.length; k++) arr[k] = bin.charCodeAt(k);
          await __writeBufferToFileHandle(rootDir, rels.videoRel, arr.buffer);
        }
        await __tttMarkSavedInAddonDB(item, category, pyRes.fileSize || 0);
        __tttShowToast('PYTHON OK', '🐍 Addon tự gọi Python tải thành công video ' + vidId + ' (@' + (uniqueId || 'tiktok') + ')!', '#0984e3');
        return true;
      }

      if(pyRes && pyRes.unavailable){
        // Máy không cài Python hoặc chưa đăng ký Bridge -> chạy thuần Standalone êm ái, không báo lỗi thiếu Python!
        window.__tttPythonAvailable = false;
        pythonReason = 'Chế độ Độc lập (không dùng Python ngoài)';
      } else {
        window.__tttPythonAvailable = true;
        pythonReason = 'Python yt-dlp cũng thất bại: ' + ((pyRes && pyRes.error) || 'Không rõ lỗi');
      }
    }

    // ---- TẦNG 3: Chỉ xuất vào failed_videos.json khi CẢ Addon LẪN Python đều không tải được ----
    window.__tttStats.finalFailed++;
    var combinedMsg = (errMsg || errCode || 'Addon không lấy được stream') + (pythonReason ? (' | ' + pythonReason) : '');
    window.__tttRecordFailedVideo(item, errCode || 'ALL_FAILED', combinedMsg, category);
    return false;
  } catch(e){
    console.warn('[myfaveTTT:RescueOrPython] Exception:', e);
    window.__tttRecordFailedVideo(item, errCode || 'EX', String(e && e.message || e), category);
    return false;
  }
};

// ==================== TẠM DỪNG / TIẾP TỤC ====================
window.__tttPauseDownload = function(){
  window.__tttStop = true;
  window.__tttIsDownloading = false;
  window.__tttSyncKeepAlive();
  __renderMiniBadge();
  __tttShowToast("PAUSED", "⏸️ Đã dừng tải sau video hiện tại. Bấm ▶️ Tiếp tục để tiếp.", "#f39c12");
};

window.__tttResumeDownload = function(){
  window.__tttIsDownloading = true;
  __tttResumeAll();
  window.__tttSyncKeepAlive();
  __renderMiniBadge();
  __tttShowToast("RESUMED", "▶️ Đã tiếp tục tải.", "#00b894");
};

window.__tttWaitResume = function(){
  if(!window.__tttStop) return Promise.resolve();
  return new Promise(function(res){
    window.__tttWaiters.push(res);
  });
};

function __tttResumeAll(){
  window.__tttStop = false;
  var w = window.__tttWaiters;
  window.__tttWaiters = [];
  for(var i = 0; i < w.length; i++){
    try { w[i](); } catch(e){}
  }
}
window.__tttResumeAll = __tttResumeAll;

// ==================== PHÂN LOẠI & LƯU DANH SÁCH LỖI CUỐI CÙNG (TẦNG 3) ====================
function __detectVideoType(item, customReason){
  if(!item) return { type: "UNKNOWN", label: "❌ LỖI TẢI", isShop: false, reason: customReason || "Không có thông tin video" };
  var reasonStr = String(customReason || "");
  if(item.itemMute && (item.isECVideo || /itemMute\+Shop|tắt tiếng bản quyền/i.test(reasonStr)) || /itemMute\+Shop|tắt tiếng bản quyền/i.test(reasonStr)){
    return {
      type: "MUTED_SHOP",
      label: "🔇🛍️ TẮT TIẾNG + SHOP",
      isShop: true,
      reason: customReason || "Video Giỏ hàng bị TikTok tắt tiếng bản quyền nên máy chủ ẩn luồng phát trên cả Web lẫn Mobile Feed"
    };
  }
  if(item.__tttPermanentDeleted || /10204|10215|10217|10221|video doesn't exist|has been removed|đã bị xóa/i.test(reasonStr)){
    return {
      type: "DELETED",
      label: "🗑️ LINK ĐÃ XÓA",
      isShop: false,
      reason: customReason || "Video đã bị xóa hoặc không còn tồn tại trên TikTok"
    };
  }

  var isShop = !!item.isECVideo;
  if(item.anchors && item.anchors.length > 0){
    for(var i = 0; i < item.anchors.length; i++){
      var a = item.anchors[i];
      if(a.type === 3 || a.type === 28 || a.keyword === "TikTok Shop" || (a.name && /shop|product|giỏ|sản phẩm/i.test(a.name)) || (a.description && /shop/i.test(a.description))){
        isShop = true; break;
      }
    }
  }
  if(item.hasCommerceModel || item.commerceInfo || item.isCommerce || item.cart_info || item.commerce_info){
    isShop = true;
  }
  var desc = String(item.desc || item.title || "");
  if(/#tiktokshop|tiktok shop|giỏ hàng|mua ngay|freeship|sản phẩm/i.test(desc)){
    isShop = true;
  }

  var isPrivAuthor = !!(item.author && item.author.privateAccount);
  if(isShop && (isPrivAuthor || item.privateItem)){
    return {
      type: "PRIVATE_SHOP",
      label: "🔒🛍️ RIÊNG TƯ + SHOP",
      isShop: true,
      reason: customReason || "Video Giỏ hàng trên kênh Riêng tư (cần Cookie tài khoản đang theo dõi)"
    };
  }
  if(isShop){
    return {
      type: "TIKTOK_SHOP",
      label: "🛍️ TIKTOK SHOP",
      isShop: true,
      reason: customReason || "Video giỏ hàng TikTok Shop bị khóa stream trên cả Addon & Python"
    };
  }
  if(item.privateItem || isPrivAuthor){
    return {
      type: "PRIVATE",
      label: "🔒 RIÊNG TƯ",
      isShop: false,
      reason: customReason || "Video đặt chế độ riêng tư / chỉ người theo dõi"
    };
  }
  return {
    type: "UNAVAILABLE",
    label: "❌ BẤT KHẢ KHÁNG",
    isShop: false,
    reason: customReason || "Video đã bị xóa hoặc khóa quyền truy cập trên cả Addon & Python"
  };
}
window.__detectVideoType = __detectVideoType;

window.__tttRecordFailedVideo = function(item, code, msg, categoryOverride){
  try {
    if(!item || !item.id) return;
    var vidId = String(item.id);
    var author = (item.author && (item.author.uniqueId || item.author.id)) || item.author || item.authorId || "";
    var authorId = (item.author && item.author.id) || item.authorId || "";
    var catRaw = categoryOverride || item.type || item.category || "b";
    var cat = (catRaw === "liked" || catRaw === "likes" || catRaw === "l") ? "l" : ((catRaw === "following" || catRaw === "f") ? "following" : "b");

    if(__tttIsAlreadyDownloaded(vidId, cat, authorId)) return;

    var title = item.desc || item.title || "";
    var cover = (item.video && (item.video.cover || item.video.coverUrl)) || item.cover || "";
    var url = __vidUrl(vidId, author);
    var detected = __detectVideoType(item, msg);

    var queueItem = {
      id: vidId,
      url: url,
      author: author,
      authorId: String(authorId || ""),
      category: cat,
      type: cat === "l" ? "liked" : (cat === "following" ? "following" : "bookmarked"),
      title: title,
      cover: cover,
      errorCode: code || detected.type,
      errorLabel: detected.label,
      isShop: detected.isShop,
      errorMessage: detected.reason,
      failedAt: new Date().toISOString()
    };

    var existingIdx = -1;
    for(var i = 0; i < window.__tttFailedQueue.length; i++){
      if(String(window.__tttFailedQueue[i].id) === vidId){
        existingIdx = i;
        break;
      }
    }
    if(existingIdx >= 0){
      window.__tttFailedQueue[existingIdx] = queueItem;
    } else {
      window.__tttFailedQueue.push(queueItem);
    }

    __tttSaveQueue();
    __renderMiniBadge();

    if(window.__tttAutoSkip){
      __tttShowToast(code || "FAILED", "Cả Addon & Python đều không tải được video " + vidId + " (@" + (author || "tiktok") + ") -> Đã lưu vào danh sách lỗi cuối.", "#ff3b5c");
    } else {
      window.__tttStop = true;
      __render(code || "FAILED", detected.reason, url, { id: vidId, author: author, authorId: authorId, itemData: item }, true);
    }
  } catch(e){}
};

function __tttSaveQueue(){
  try {
    localStorage.setItem('ttt_failed_queue', JSON.stringify(window.__tttFailedQueue));
  } catch(e){}
  try {
    var rootDir = __tttGetRootDir();
    if(rootDir){
      __writeTextToFileHandle(rootDir, 'data/.appdata/failed_videos.json', JSON.stringify(window.__tttFailedQueue, null, 2));
    }
  } catch(e){}
}
window.__tttSaveQueue = __tttSaveQueue;

function __tttCleanCompletedFromQueue(){
  var state = __tttGetState();
  if(!state) return 0;
  var before = window.__tttFailedQueue.length;
  var bDL = (state.bookmarked && state.bookmarked.downloaded) || new Set();
  var lDL = (state.likes && state.likes.downloaded) || new Set();

  window.__tttFailedQueue = window.__tttFailedQueue.filter(function(item){
    var id = String(item.id || '');
    if(bDL.has && bDL.has(id)) return false;
    if(lDL.has && lDL.has(id)) return false;
    return true;
  });

  var removed = before - window.__tttFailedQueue.length;
  if(removed > 0){
    __tttSaveQueue();
  }
  return removed;
}
window.__tttCleanCompletedFromQueue = __tttCleanCompletedFromQueue;

function __esc(s){
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function __vidUrl(id, author){
  return (id && author)
    ? ("https://www.tiktok.com/@" + author + "/video/" + id)
    : (id ? ("https://www.tiktok.com/video/" + id) : location.href);
}

function __tttExportFailedJson(){
  try {
    var dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(window.__tttFailedQueue, null, 2));
    var dlAnchor = document.createElement('a');
    dlAnchor.setAttribute("href", dataStr);
    dlAnchor.setAttribute("download", "failed_videos.json");
    document.body.appendChild(dlAnchor);
    dlAnchor.click();
    dlAnchor.remove();
  } catch(e){
    prompt("Copy JSON dữ liệu lỗi:", JSON.stringify(window.__tttFailedQueue));
  }
}
window.__tttExportFailedJson = __tttExportFailedJson;

// ==================== XUẤT COOKIE TIKTOK ====================
window.__tttExportCookies = function(callback, isSilent){
  try {
    var cb = typeof callback === 'function' ? callback : function(){};
    __tttCallSW('GET_TIKTOK_COOKIES', {}, 10000).then(function(res){
      res = res || {};
      if(!res.success || !res.netscape){
        if(!isSilent) alert('Không thể lấy cookies: ' + (res.error || 'Lỗi không xác định'));
        cb(false, res.error);
        return;
      }
      var netscapeText = res.netscape;
      try {
        localStorage.setItem('ttt_cookies_netscape', netscapeText);
        localStorage.setItem('ttt_cookies_time', Date.now());
      } catch(_){}

      var rootDir = __tttGetRootDir();
      if(rootDir){
        __writeTextToFileHandle(rootDir, 'cookies.txt', netscapeText);
        __writeTextToFileHandle(rootDir, 'data/.appdata/cookies.txt', netscapeText);
      }

      if(!isSilent){
        try {
          var blob = new Blob([netscapeText], { type: 'text/plain;charset=utf-8' });
          var a = document.createElement('a');
          a.href = URL.createObjectURL(blob);
          a.download = 'cookies.txt';
          document.body.appendChild(a);
          a.click();
          setTimeout(function(){ document.body.removeChild(a); URL.revokeObjectURL(a.href); }, 1000);
        } catch(_){}
        __tttShowToast('COOKIE', '✅ Đã trích xuất & lưu ' + (res.count || '') + ' cookies TikTok thành công!', '#00b894');
      }
      cb(true, netscapeText);
    });
  } catch(e){
    if(!isSilent) alert('Lỗi lấy cookies: ' + e.message);
  }
};

// ==================== CHỈ GHI LOG FETCH SERVER (KHÔNG ĐẨY SỚM VÀO FAILED QUEUE KHI ĐANG CỨU HỘ) ====================
var __FETCH = ["Mar695","Chv322","Uhb368","Swa471","Yzy056","Qot679","Ifw969","Jsy087","ll88","Dyb767","Mcy770","Onn977"];

window.__tttOnErr = function(code, msg){
  try {
    code = String(code || "");
    msg = String(msg == null ? "" : msg);
    var isFetch = __FETCH.indexOf(code) >= 0;
    if(!isFetch) return; // Lỗi từng video giờ được xử lý qua __tttRescueOrPythonFallback trước khi quyết định ghi lỗi!

    var key = code + ":batch:" + Math.floor(Date.now() / 5000);
    if(key === window.__tttLastKey) return;
    window.__tttLastKey = key;

    window.__tttFetchLog.unshift({
      t: new Date().toLocaleTimeString(),
      ts: new Date().toISOString(),
      code: code,
      msg: msg.slice(0, 300)
    });
    if(window.__tttFetchLog.length > 20) window.__tttFetchLog.length = 20;
    __renderMiniBadge();
  } catch(e){}
};

// ==================== GIAO DIỆN TOAST / FLOATING BADGE / MODAL ====================
function __tttShowToast(code, msg, borderColor){
  var toastId = "myfaveTTT-toast";
  var toast = document.getElementById(toastId);
  var col = borderColor || "#ff3b5c";
  if(!toast){
    toast = document.createElement("div");
    toast.id = toastId;
    toast.style.cssText = [
      "position:fixed","top:70px","right:20px","z-index:2147483647",
      "width:370px","background:#1a1a2e","color:#eee",
      "border:2px solid " + col,"border-radius:10px",
      "padding:12px 14px","font-family:system-ui,sans-serif",
      "font-size:12px","box-shadow:0 6px 25px rgba(0,0,0,0.5)",
      "transition:opacity 0.3s","cursor:pointer"
    ].join(";");
    document.body.appendChild(toast);
  }
  toast.style.borderColor = col;
  if(toast._hideTimer) clearTimeout(toast._hideTimer);
  toast.style.opacity = "1";
  toast.style.display = "block";
  toast.innerHTML =
    '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">'
    + '<span style="background:' + col + ';color:#fff;padding:2px 8px;border-radius:5px;font-weight:700;font-size:11px;">[' + __esc(code) + ']</span>'
    + '<span id="ttt-toast-close" style="cursor:pointer;color:#aaa;font-size:16px;line-height:1;">✕</span>'
    + '</div>'
    + '<div style="color:#f1f2f6;word-break:break-word;margin-bottom:8px;line-height:1.5;">'
    + __esc(msg.slice(0, 220))
    + '</div>'
    + '<div style="display:flex;gap:6px;">'
    + '<button id="ttt-toast-open" style="flex:1;padding:5px;background:' + col + ';color:#fff;border:none;border-radius:5px;font-size:11px;font-weight:600;cursor:pointer;">⚙️ Bảng điều khiển & Lỗi</button>'
    + '</div>';
  var closeToast = function(){
    toast.style.opacity = "0";
    setTimeout(function(){ toast.style.display = "none"; }, 300);
  };
  var closeBtn = document.getElementById("ttt-toast-close");
  if(closeBtn) closeBtn.onclick = function(e){ e.stopPropagation(); closeToast(); };
  var openBtn = document.getElementById("ttt-toast-open");
  if(openBtn) openBtn.onclick = function(e){ e.stopPropagation(); closeToast(); __render("INFO", "", location.href, window.__tttCurrent || {}, false); };
  toast._hideTimer = setTimeout(closeToast, 6500);
}
window.__tttShowToast = __tttShowToast;

function __renderMiniBadge(){
  var badge = document.getElementById("myfaveTTT-badge");
  if(!badge){
    badge = document.createElement("div");
    badge.id = "myfaveTTT-badge";
    badge.style.cssText = "position:fixed;bottom:20px;right:20px;z-index:2147483647;cursor:pointer;font-family:system-ui,sans-serif;";
    document.body.appendChild(badge);
  }
  var count = window.__tttFailedQueue.length;
  var rescued = window.__tttStats.addonRescued + window.__tttStats.pythonRescued;
  var isRunning = window.__tttIsDownloading && !window.__tttStop;
  var clState = window.__tttCleanupState;
  var clRunning = !!(clState && clState.running);
  badge.style.display = "block";
  badge.innerHTML = '<div style="background:#121212;color:#fff;border:1px solid #25f4ee;padding:8px 14px;border-radius:20px;box-shadow:0 4px 15px rgba(0,0,0,0.6);font-size:12px;font-weight:600;display:flex;align-items:center;gap:8px;user-select:none;" title="Click để mở Bảng điều khiển Cứu hộ Addon / Python & Danh sách lỗi cuối">'
    + '<span style="color:#25f4ee;font-size:14px;">🛡️</span>'
    + (rescued > 0 ? ('<span>Tự cứu: <b style="color:#2ed573;">' + rescued + '</b></span>') : '')
    + (clRunning ? ('<span id="ttt-badge-cl-btn" style="background:#ff4757;color:#fff;padding:2px 7px;border-radius:10px;font-size:11px;">🧹 Đã hủy: <b>' + clState.removed + '</b></span>') : '')
    + '<span>Lỗi cuối: <b style="color:' + (count > 0 ? '#fe2c55' : '#25f4ee') + ';">' + count + '</b></span>'
    + (window.__tttKeepAliveActive ? '<span style="background:#00b894;color:#fff;padding:2px 6px;border-radius:4px;font-size:10px;font-weight:bold;">🟢 CHẠY NGẦM</span>' : '<span style="background:#2ed573;color:#000;padding:2px 6px;border-radius:4px;font-size:10px;font-weight:bold;">STANDALONE</span>')
    + (window.__tttStop ? '<span style="background:#d63031;color:#fff;padding:2px 6px;border-radius:4px;font-size:10px;">DỪNG</span>' : '')
    + (window.__tttIsDownloading
        ? ('<span id="ttt-badge-stop-btn" style="background:' + (isRunning ? '#e74c3c' : '#00b894') + ';color:#fff;padding:3px 8px;border-radius:4px;font-size:10px;cursor:pointer;font-weight:bold;">'
           + (isRunning ? '🛑 Dừng' : '▶️ Tiếp') + '</span>')
        : '')
    + '</div>';
  badge.onclick = function(){
    if(window.__tttCleanupState && window.__tttCleanupState.running){
      window.__tttOpenCleanupModal();
      return;
    }
    __render("INFO", "Quản lý Cứu hộ Độc lập & Video lỗi cuối", location.href, window.__tttCurrent || {}, window.__tttStop);
  };
  var stopBtn = document.getElementById("ttt-badge-stop-btn");
  if(stopBtn){
    stopBtn.onclick = function(e){
      e.stopPropagation();
      if(window.__tttIsDownloading && !window.__tttStop){
        window.__tttPauseDownload();
      } else {
        window.__tttResumeDownload();
      }
    };
  }
}
window.__renderMiniBadge = __renderMiniBadge;

function __render(code, msg, url, cur, isDL){
  var box = document.getElementById("myfaveTTT-error-box");
  if(!box){
    box = document.createElement("div");
    box.id = "myfaveTTT-error-box";
    box.style.cssText = "position:fixed;top:15px;right:20px;z-index:2147483647;width:440px;font-family:system-ui,-apple-system,sans-serif;color:#161823;";
    document.body.appendChild(box);
  }
  box.style.display = "block";

  __tttCleanCompletedFromQueue();

  var queueCount = window.__tttFailedQueue.length;
  var isStopped = !!window.__tttStop;
  var pyStateLabel = window.__tttPythonAvailable === true
    ? '<span style="color:#00b894;font-weight:700;">🟢 Đã kết nối</span>'
    : (window.__tttPythonAvailable === false
        ? '<span style="color:#0984e3;font-weight:700;">🔵 Chế độ Độc lập 100% (Không cần Python)</span>'
        : '<span style="color:#666;">⚪ Sẵn sàng tự gọi khi cần</span>');

  var queueRows = window.__tttFailedQueue.map(function(item){
    return '<div style="padding:6px 0;border-bottom:1px solid #f0f0f0;display:flex;justify-content:space-between;align-items:center;gap:6px;">'
      + '<div style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">'
      + (item.isShop ? '<span style="background:#fff3cd;color:#856404;padding:1px 5px;border-radius:3px;font-weight:bold;font-size:10px;">🛍️ SHOP</span> ' : '<span style="background:#ffebee;color:#d32f2f;padding:1px 5px;border-radius:3px;font-weight:bold;font-size:10px;">' + __esc(item.errorLabel || item.errorCode) + '</span> ')
      + '<b style="color:#fe2c55;">@' + __esc(item.author || "tiktok") + '</b> '
      + (item.title ? ('<span style="color:#666;font-size:11px;">- ' + __esc(item.title.slice(0, 40)) + '</span>') : '')
      + '<div style="display:flex;align-items:center;gap:6px;margin-top:2px;">'
      + '<a href="' + __esc(item.url) + '" target="_blank" style="color:#0084ff;font-weight:600;text-decoration:underline;word-break:break-all;font-size:11px;">' + __esc(item.url) + '</a>'
      + '<button class="ttt-copy-one-link" data-url="' + __esc(item.url) + '" style="padding:2px 6px;border:1px solid #ccc;background:#f8f9fa;border-radius:4px;font-size:10px;cursor:pointer;">Copy</button>'
      + '</div>'
      + '<div style="font-size:10px;color:#888;margin-top:2px;white-space:normal;">Lý do: ' + __esc(item.errorMessage || item.errorCode) + '</div>'
      + '</div>'
      + '<button class="ttt-remove-item" data-id="' + __esc(item.id) + '" style="border:none;background:none;color:#999;cursor:pointer;font-size:15px;padding:4px 6px;" title="Xóa khỏi list">✕</button>'
      + '</div>';
  }).join("");

  box.innerHTML = '<div style="background:#ffffff;border:1px solid #e0e0e0;border-radius:12px;padding:16px;box-shadow:0 8px 30px rgba(0,0,0,0.22);max-height:86vh;display:flex;flex-direction:column;">'
    + '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;padding-bottom:8px;border-bottom:1px solid #eee;">'
    + '<div style="display:flex;align-items:center;gap:6px;">'
    + '<span style="font-size:16px;">🛡️</span>'
    + '<b style="color:#222;font-size:13px;">TIKTOK STANDALONE + AUTO PYTHON BRIDGE</b>'
    + '</div>'
    + '<button id="ttt-btn-close" style="border:none;background:none;font-size:18px;cursor:pointer;color:#888;padding:0 4px;">✕</button>'
    + '</div>'

    // Stats bar
    + '<div style="background:#f1f8ff;border:1px solid #cce5ff;border-radius:8px;padding:8px 10px;margin-bottom:10px;font-size:11px;line-height:1.6;">'
    + '<div>⚡ <b>Addon tự cứu (Độc lập 0 phụ thuộc):</b> <b style="color:#00b894;">' + window.__tttStats.addonRescued + '</b> video | 🐍 <b>Python tự cứu:</b> <b style="color:#0984e3;">' + window.__tttStats.pythonRescued + '</b> video</div>'
    + '<div>🔌 Trạng thái cầu nối Python: ' + pyStateLabel + '</div>'
    + '</div>'

    // Switches
    + '<div style="background:#f8f9fa;border-radius:6px;padding:8px 10px;margin-bottom:10px;display:flex;flex-direction:column;gap:6px;font-size:12px;">'
    + '<label style="display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none;">'
    + '<input type="checkbox" id="ttt-chk-standalone" ' + (window.__tttUseStandaloneRescue ? 'checked' : '') + ' />'
    + '<span><b>Tầng 1 — Addon Tự Cứu Độc Lập</b> (Web + Shop HD + Signed Mobile Cookie, 0 cần Python)</span>'
    + '</label>'
    + '<label style="display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none;">'
    + '<input type="checkbox" id="ttt-chk-pyfallback" ' + (window.__tttUsePythonFallback ? 'checked' : '') + ' />'
    + '<span><b>Tầng 2 — Tự gọi ngầm Python yt-dlp</b> nếu Tầng 1 bó tay (tự bỏ qua nếu máy không có Python)</span>'
    + '</label>'
    + '<label style="display:flex;align-items:center;gap:6px;cursor:pointer;user-select:none;">'
    + '<input type="checkbox" id="ttt-chk-autoskip" ' + (window.__tttAutoSkip ? 'checked' : '') + ' />'
    + '<span>Tự động chạy tiếp khi gặp video bất khả kháng (chỉ lưu lỗi ở Tầng 3)</span>'
    + '</label>'
    + '</div>'

    // Failed Queue List Section
    + '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">'
    + '<b style="font-size:12px;color:#333;">📕 Video bất khả kháng (cả Addon & Python bó tay: <span style="color:#ff3b5c;">' + queueCount + '</span>):</b>'
    + '<div style="display:flex;gap:4px;">'
    + '<button id="ttt-btn-retry-now" style="border:none;background:#e3f2fd;color:#0984e3;padding:2px 6px;border-radius:4px;font-size:10px;font-weight:600;cursor:pointer;" title="Thử cứu lại ngay các video trong danh sách này">🔁 Thử cứu lại</button>'
    + '<button id="ttt-btn-clear-shop" style="border:none;background:#fff3cd;color:#856404;padding:2px 6px;border-radius:4px;font-size:10px;cursor:pointer;">🛍️ Xóa Shop</button>'
    + '<button id="ttt-btn-clear" style="border:none;background:#ffebee;color:#c62828;padding:2px 6px;border-radius:4px;font-size:10px;cursor:pointer;">🗑️ Xóa hết</button>'
    + '</div></div>'

    + '<div style="max-height:175px;overflow-y:auto;border:1px solid #f0f0f0;border-radius:6px;padding:4px 8px;margin-bottom:10px;font-size:11px;">'
    + (queueRows || '<div style="color:#00b894;text-align:center;padding:14px 0;font-weight:600;">🎉 Tuyệt vời! Không có video nào bị lỗi!</div>')
    + '</div>'

    + '<div style="margin-bottom:10px;">'
    + '<button id="ttt-btn-open-cleanup" style="width:100%;padding:9px 12px;background:linear-gradient(90deg,#ff4757,#ff6b81);color:#fff;border:none;border-radius:8px;font-weight:700;font-size:12px;cursor:pointer;box-shadow:0 3px 10px rgba(255,71,87,0.28);">🧹 Mở Trình Dọn Favorites / Likes Trên Nick TikTok</button>'
    + '</div>'

    + '<div style="display:flex;gap:6px;margin-top:auto;">'
    + '<button id="ttt-btn-export" style="flex:1;padding:8px;background:#2f3542;color:#fff;border:none;border-radius:6px;font-weight:600;font-size:11px;cursor:pointer;">💾 Xuất failed_videos.json</button>'
    + '<button id="ttt-btn-export-cookies" style="flex:1;padding:8px;background:#e67e22;color:#fff;border:none;border-radius:6px;font-weight:600;font-size:11px;cursor:pointer;">🍪 Xuất Cookies.txt</button>'
    + '<button id="ttt-btn-copy-all" style="padding:8px 12px;background:#dfe4ea;color:#2f3542;border:none;border-radius:6px;font-weight:600;font-size:11px;cursor:pointer;">Copy</button>'
    + '</div>'
    + '</div>';

  document.getElementById("ttt-btn-close").onclick = function(){
    box.style.display = "none";
    __renderMiniBadge();
  };

  var chkStandalone = document.getElementById("ttt-chk-standalone");
  if(chkStandalone){
    chkStandalone.onchange = function(){
      window.__tttUseStandaloneRescue = this.checked;
      localStorage.setItem('ttt_standalone_rescue', String(this.checked));
    };
  }

  var chkPy = document.getElementById("ttt-chk-pyfallback");
  if(chkPy){
    chkPy.onchange = function(){
      window.__tttUsePythonFallback = this.checked;
      localStorage.setItem('ttt_python_fallback', String(this.checked));
    };
  }

  var chkAuto = document.getElementById("ttt-chk-autoskip");
  if(chkAuto){
    chkAuto.onchange = function(){
      window.__tttAutoSkip = this.checked;
      localStorage.setItem('ttt_auto_skip', String(this.checked));
      if(window.__tttAutoSkip && window.__tttStop) __tttResumeAll();
    };
  }

  var btnRetryNow = document.getElementById("ttt-btn-retry-now");
  if(btnRetryNow){
    if(window.__tttRetryRunning){
      btnRetryNow.textContent = "⏹️ Dừng cứu (" + (window.__tttRetryProgressText || "...") + ")";
      btnRetryNow.style.background = "#ffebee";
      btnRetryNow.style.color = "#c62828";
    }
    btnRetryNow.onclick = async function(){
      if(window.__tttRetryRunning){
        window.__tttRetryStopReq = true;
        btnRetryNow.textContent = "⏳ Đang dừng...";
        return;
      }
      var snapshot = window.__tttFailedQueue.slice();
      if(!snapshot.length) return;

      // Nếu chưa mở thư mục lưu trữ trong phiên này mà bật Tầng 1 độc lập, hỏi chọn thư mục kho để Addon ghi trực tiếp .mp4
      if(window.__tttUseStandaloneRescue && !__tttGetRootDir() && typeof window.showDirectoryPicker === 'function'){
        try {
          window.__tttManualRootDir = await window.showDirectoryPicker({ mode: 'readwrite' });
          await __tttWriteBridgeSessionMarker(window.__tttManualRootDir);
        } catch(_){}
      }

      window.__tttRetryRunning = true;
      window.__tttRetryStopReq = false;
      window.__tttSyncKeepAlive();
      __renderMiniBadge();

      var okCount = 0;
      var skippedDead = 0;
      try {
        for(var idx = 0; idx < snapshot.length; idx++){
          if(window.__tttRetryStopReq) break;
          var q = snapshot[idx];
          window.__tttRetryProgressText = (idx + 1) + "/" + snapshot.length + " | OK:" + okCount;
          var liveBtn = document.getElementById("ttt-btn-retry-now");
          if(liveBtn){
            liveBtn.textContent = "⏹️ Dừng (" + window.__tttRetryProgressText + ")";
            liveBtn.style.background = "#ffebee";
            liveBtn.style.color = "#c62828";
          }
          var fakeItem = {
            id: q.id,
            desc: q.title || '',
            isECVideo: q.isShop ? 1 : 0,
            author: { id: q.authorId || '', uniqueId: q.author || '', nickname: q.author || '' },
            video: { id: q.id, cover: q.cover || '', format: 'mp4', duration: 15 }
          };
          var ok = await window.__tttRescueOrPythonFallback(fakeItem, q.category || 'b', 'RETRY', q.errorMessage);
          if(ok) okCount++;
          else if(fakeItem.__tttPermanentDeleted) skippedDead++;
        }
      } finally {
        window.__tttRetryRunning = false;
        window.__tttRetryStopReq = false;
        window.__tttRetryProgressText = "";
        window.__tttSyncKeepAlive();
      }
      __tttShowToast(
        "RETRY DONE",
        "🔁 Hoàn tất cứu lại: Thành công " + okCount + "/" + snapshot.length + " video" + (skippedDead > 0 ? (" (" + skippedDead + " link đã bị xóa trên TikTok)") : "") + "!",
        okCount > 0 ? "#00b894" : "#f39c12"
      );
      __render(code, msg, url, cur, isDL);
    };
  }

  var btnOpenCleanup = document.getElementById("ttt-btn-open-cleanup");
  if(btnOpenCleanup){
    btnOpenCleanup.onclick = function(){
      box.style.display = "none";
      window.__tttOpenCleanupModal();
    };
  }

  var btnExport = document.getElementById("ttt-btn-export");
  if(btnExport) btnExport.onclick = function(){ __tttExportFailedJson(); };

  var btnExportCookies = document.getElementById("ttt-btn-export-cookies");
  if(btnExportCookies) btnExportCookies.onclick = function(){ window.__tttExportCookies(); };

  var btnCopyAll = document.getElementById("ttt-btn-copy-all");
  if(btnCopyAll){
    btnCopyAll.onclick = function(){
      var b = this;
      var text = JSON.stringify(window.__tttFailedQueue, null, 2);
      try {
        navigator.clipboard.writeText(text).then(function(){ b.textContent = "Đã copy!"; });
      } catch(e){ prompt("Copy JSON:", text); }
    };
  }

  var btnClearShop = document.getElementById("ttt-btn-clear-shop");
  if(btnClearShop){
    btnClearShop.onclick = function(){
      window.__tttFailedQueue = window.__tttFailedQueue.filter(function(item){
        return !item.isShop && item.errorCode !== 'TIKTOK_SHOP';
      });
      __tttSaveQueue();
      __render(code, msg, url, cur, isDL);
    };
  }

  var btnClear = document.getElementById("ttt-btn-clear");
  if(btnClear){
    btnClear.onclick = function(){
      if(confirm("Xóa toàn bộ danh sách video lỗi cuối?")){
        window.__tttFailedQueue = [];
        __tttSaveQueue();
        __render(code, msg, url, cur, isDL);
      }
    };
  }

  var copyOneBtns = box.querySelectorAll(".ttt-copy-one-link");
  for(var cIdx = 0; cIdx < copyOneBtns.length; cIdx++){
    copyOneBtns[cIdx].onclick = function(){
      var u = this.getAttribute("data-url");
      var btn = this;
      try {
        navigator.clipboard.writeText(u).then(function(){ btn.textContent = "OK!"; setTimeout(function(){ btn.textContent = "Copy"; }, 1500); });
      } catch(_){ prompt("Copy link:", u); }
    };
  }

  var removeBtns = box.querySelectorAll(".ttt-remove-item");
  for(var r = 0; r < removeBtns.length; r++){
    removeBtns[r].onclick = function(){
      var idToRemove = this.getAttribute("data-id");
      window.__tttFailedQueue = window.__tttFailedQueue.filter(function(item){
        return String(item.id) !== String(idToRemove);
      });
      __tttSaveQueue();
      __render(code, msg, url, cur, isDL);
    };
  }

  __renderMiniBadge();
}

function __initBadgeWhenReady(){
  if(document.body){
    __renderMiniBadge();
  } else {
    setTimeout(__initBadgeWhenReady, 500);
  }
}
__initBadgeWhenReady();

// ==================== MÔ-ĐUN DỌN / HỦY FAVORITES & LIKES TRÊN NICK TIKTOK (ADAPTIVE + UNSTOPPABLE BACKGROUND) ====================
var __TTT_SPEED_PROFILES = {
  adaptive:  { minMs: 3200, maxMs: 5000, breakEvery: 70, breakSec: 35, label: '⚖️ Chuẩn Thích Ứng (3.2–5.0s/bài — Khuyên dùng)' },
  overnight: { minMs: 5500, maxMs: 8500, breakEvery: 60, breakSec: 45, label: '🐢 Chậm Bền Bỉ Qua Đêm (5.5–8.5s/bài — Siêu êm)' },
  fast:      { minMs: 2000, maxMs: 3200, breakEvery: 90, breakSec: 30, label: '⚡ Nhanh (2.0–3.2s/bài — Tự hãm nếu quá tốc độ)' }
};

var __tttSavedSpeed = 'adaptive';
try {
  var _sp = localStorage.getItem('ttt_cleanup_speed');
  if(_sp && __TTT_SPEED_PROFILES[_sp]) __tttSavedSpeed = _sp;
} catch(_){}

window.__tttCleanupState = {
  target: 'bookmarked',       // 'bookmarked' (Favorites) | 'likes' (Likes)
  onlyDownloaded: false,      // Mặc định DỌN TRẮNG TẤT CẢ 100% (mở lên bấm chạy luôn, không bắt chọn DB)
  batchLimit: 0,              // Mặc định 0 = KHÔNG GIỚI HẠN (Hủy hết sạch toàn bộ một mạch)
  speedProfile: __tttSavedSpeed,
  adaptiveFactor: 1.0,
  consecutiveRateLimits: 0,
  consecutiveOk: 0,
  cooldownCount: 0,
  running: false,
  probeMode: false,
  paused: false,
  stopRequested: false,
  userStopRequested: false,
  confirmStep: false,
  scanned: 0,
  removed: 0,
  skippedNotInDb: 0,
  failed: 0,
  haltedByError: false,
  statusText: 'Sẵn sàng',
  cooldownLeft: 0,
  logs: [],
  localDb: { folderName: '', bookmarked: null, likes: null },
  capturedTemplates: { collect: '', digg: '' }
};

var __tttCleanupResumeWaiters = [];
function __tttNotifyCleanupStateChange(){
  __tttWakeInterruptibleSleeps();
  if(!window.__tttCleanupState.paused || window.__tttCleanupState.stopRequested){
    var w = __tttCleanupResumeWaiters.slice();
    __tttCleanupResumeWaiters.length = 0;
    for(var i = 0; i < w.length; i++){
      try { w[i](); } catch(_){}
    }
  }
}

function __tttWaitCleanupUnpaused(){
  var st = window.__tttCleanupState;
  if(!st.paused || st.stopRequested) return Promise.resolve();
  return new Promise(function(resolve){
    __tttCleanupResumeWaiters.push(resolve);
  });
}

// Nghe mẫu URL collect/digg thực tế từ params-guard (nếu người dùng có thao tác trên trang)
try {
  var __tttGuardChan = new BroadcastChannel('myfaveTTT:params-guard');
  __tttGuardChan.addEventListener('message', function(ev){
    var u = ev && ev.data && ev.data.url;
    if(!u || typeof u !== 'string') return;
    if(u.indexOf('/api/item/collect') >= 0 || u.indexOf('/api/Action/collect') >= 0){
      window.__tttCleanupState.capturedTemplates.collect = u;
    } else if(u.indexOf('/api/commit/item/digg') >= 0){
      window.__tttCleanupState.capturedTemplates.digg = u;
    }
  });
} catch(_){}

function __tttCleanupLog(msg){
  var st = window.__tttCleanupState;
  var line = '[' + new Date().toLocaleTimeString() + '] ' + msg;
  st.logs.unshift(line);
  if(st.logs.length > 60) st.logs.length = 60;
  __tttRefreshCleanupModalProgress();
}

function __tttGetDownloadedSetForCleanup(target){
  var st = window.__tttCleanupState;
  var liveState = __tttGetState();
  var merged = new Set();
  if(target === 'bookmarked'){
    if(liveState && liveState.bookmarked && liveState.bookmarked.downloaded && liveState.bookmarked.downloaded.size > 0){
      liveState.bookmarked.downloaded.forEach(function(id){ merged.add(String(id)); });
    }
    if(st.localDb.bookmarked && st.localDb.bookmarked.size > 0){
      st.localDb.bookmarked.forEach(function(id){ merged.add(String(id)); });
    }
  } else {
    if(liveState && liveState.likes && liveState.likes.downloaded && liveState.likes.downloaded.size > 0){
      liveState.likes.downloaded.forEach(function(id){ merged.add(String(id)); });
    }
    if(st.localDb.likes && st.localDb.likes.size > 0){
      st.localDb.likes.forEach(function(id){ merged.add(String(id)); });
    }
  }
  return merged;
}

// Giải nén db_bookmarked.js / db_likes.js trực tiếp ở chế độ CHỈ ĐỌC (mode: 'read', an toàn 100% cho ổ cứng)
async function __tttDecodeGzipDbFile(appdataDir, fileName){
  try {
    var fh = await appdataDir.getFileHandle(fileName, { create: false });
    var file = await fh.getFile();
    var txt = await file.text();
    var m = txt.match(/=\s*["']([A-Za-z0-9+/=\s]+)["']/);
    if(!m || !m[1]) return new Set();
    var bin = atob(m[1].replace(/\s+/g, ''));
    var bytes = new Uint8Array(bin.length);
    for(var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    var ds = new DecompressionStream('gzip');
    var stream = new Blob([bytes]).stream().pipeThrough(ds);
    var jsonStr = await new Response(stream).text();
    var parsed = JSON.parse(jsonStr);
    var arr = (parsed && Array.isArray(parsed.downloaded)) ? parsed.downloaded : [];
    var out = new Set();
    for(var j = 0; j < arr.length; j++) out.add(String(arr[j]));
    return out;
  } catch(e){
    return new Set();
  }
}

window.__tttPickLocalDbForCleanup = async function(){
  try {
    if(!window.showDirectoryPicker){
      alert('Trình duyệt này không hỗ trợ chọn thư mục File System Access API.');
      return false;
    }
    var dir = await window.showDirectoryPicker({ mode: 'read' });
    var appdataDir = dir;
    if(dir.name !== '.appdata'){
      try {
        var dataDir = (dir.name === 'data') ? dir : await dir.getDirectoryHandle('data', { create: false });
        appdataDir = await dataDir.getDirectoryHandle('.appdata', { create: false });
      } catch(_){}
    }
    var bSet = await __tttDecodeGzipDbFile(appdataDir, 'db_bookmarked.js');
    var lSet = await __tttDecodeGzipDbFile(appdataDir, 'db_likes.js');
    var st = window.__tttCleanupState;
    st.localDb = {
      folderName: dir.name || 'Archive',
      bookmarked: bSet,
      likes: lSet
    };
    if(!st.running){
      var loadedCount = (st.target === 'bookmarked' ? bSet.size : lSet.size);
      st.statusText = '✅ Đã nạp kho "' + (dir.name || 'Archive') + '" (' + loadedCount.toLocaleString() + ' ID) — Sẵn sàng!';
    }
    __tttCleanupLog('📂 Đã nạp DB chỉ đọc từ "' + dir.name + '": ' + bSet.size + ' Favorites, ' + lSet.size + ' Likes.');
    __tttRenderCleanupModal();
    return true;
  } catch(err){
    if(err && err.name !== 'AbortError'){
      __tttCleanupLog('⚠️ Không đọc được thư mục DB: ' + (err.message || err));
    }
    return false;
  }
};

function __tttIsElementVisible(el){
  if(!el) return false;
  try {
    var st = window.getComputedStyle ? window.getComputedStyle(el) : null;
    if(st && (st.display === 'none' || st.visibility === 'hidden' || Number(st.opacity) === 0)) return false;
    var rect = (typeof el.getBoundingClientRect === 'function') ? el.getBoundingClientRect() : null;
    if(rect && rect.width > 4 && rect.height > 4) return true;
    return el.offsetParent !== null;
  } catch(_){
    return el.offsetParent !== null;
  }
}

function __tttDetectCaptchaOnPage(){
  var selectors = [
    '#captcha-verify-image',
    '.captcha_verify_container',
    '[id*="tiktok-verify"]',
    '.secsdk-captcha-wrapper',
    '#zti-idv-modal-container',
    '#zti-idv-modal-backdrop',
    '[id*="bdturing"]',
    '[class*="bdturing"]',
    'iframe[src*="captcha"]',
    'iframe[src*="verify"]'
  ];
  for(var i = 0; i < selectors.length; i++){
    var nodes = document.querySelectorAll(selectors[i]);
    for(var j = 0; j < nodes.length; j++){
      if(__tttIsElementVisible(nodes[j])) return true;
    }
  }
  return false;
}
window.__tttDetectCaptchaOnPage = __tttDetectCaptchaOnPage;

// Bắt thụ động header tt-ticket-guard-result / bdturing-verify & HTTP status cho mọi loại phản hồi (kể cả HTTP 200 body rỗng phi JSON của digg!)
var __tttActionMetaByVid = new Map();
function __tttExtractActionVidFromUrl(urlStr){
  if(!urlStr || typeof urlStr !== 'string') return '';
  try {
    var u = new URL(urlStr, location.origin);
    return String(u.searchParams.get('itemId') || u.searchParams.get('aweme_id') || '').trim();
  } catch(_){
    var m = urlStr.match(/[?&](?:itemId|aweme_id)=([^&#]+)/);
    return m ? decodeURIComponent(m[1]) : '';
  }
}

function __tttRecordActionHttpMeta(urlStr, httpStatus, tgHeader, bdturingFlag){
  var key = __tttExtractActionVidFromUrl(urlStr);
  if(__tttActionMetaByVid.size > 64){
    var oldest = __tttActionMetaByVid.keys().next().value;
    if(oldest !== undefined) __tttActionMetaByVid.delete(oldest);
  }
  var entry = {
    status: Number(httpStatus || 0),
    tg: String(tgHeader || '').trim(),
    bdturing: !!bdturingFlag,
    ts: Date.now()
  };
  if(key) __tttActionMetaByVid.set(key, entry);
  __tttActionMetaByVid.set('__latest__', entry);
}

function __tttInstallPassiveActionHeaderSniffer(){
  try {
    var curFetch = window.fetch;
    if(typeof curFetch !== 'function' || curFetch.__tttActionSniffer) return;
    var wrappedFetch = function(input, init){
      var urlStr = '';
      try {
        urlStr = (typeof input === 'string')
          ? input
          : ((input && typeof input.url === 'string')
              ? input.url
              : ((input && typeof input.href === 'string') ? input.href : ''));
      } catch(_){}
      var p = curFetch.apply(this, arguments);
      if(urlStr && (urlStr.indexOf('/api/item/collect') >= 0 || urlStr.indexOf('/api/commit/item/digg') >= 0) && p && typeof p.then === 'function'){
        p.then(function(resp){
          try {
            if(resp && resp.headers && typeof resp.headers.get === 'function'){
              var tg = String(resp.headers.get('tt-ticket-guard-result') || '').trim();
              var bd = !!(resp.headers.get('bdturing-verify') || resp.headers.get('x-tt-verify-idv-decision-conf'));
              __tttRecordActionHttpMeta(urlStr, Number(resp.status || 0), tg, bd);
            }
          } catch(_){}
        }, function(){});
      }
      return p;
    };
    wrappedFetch.__tttActionSniffer = true;
    window.fetch = wrappedFetch;
  } catch(_){}
}
__tttInstallPassiveActionHeaderSniffer();

function __tttGetCookieVal(name){
  var m = document.cookie.match(new RegExp('(?:^|;\\s*)' + name + '=([^;]*)'));
  return m ? decodeURIComponent(m[1]) : '';
}

window.__tttNativeWpHttp = null;
window.__tttNativeWpInitPromise = null;
window.__tttResetNativeWpHttp = function(){
  window.__tttNativeWpHttp = null;
  window.__tttNativeWpInitPromise = null;
};

// Nạp trực tiếp bộ HTTP Client gốc của TikTok Web (fetch@tiktok/webapp-common) + kích hoạt đủ 3 SDK bảo mật (SecSDK + Cthulhu + ZTI SecureSDK tt-ticket-guard)
async function __tttGetTikTokNativeHttp(){
  if(window.__tttNativeWpHttp) return window.__tttNativeWpHttp;
  if(window.__tttNativeWpInitPromise) return window.__tttNativeWpInitPromise;

  var chunks = window.__LOADABLE_LOADED_CHUNKS__ || window.webpackChunk_N_E || window.webpackChunktiktok_webapp;
  if(!Array.isArray(chunks) || typeof chunks.push !== 'function'){
    return null;
  }

  window.__tttNativeWpInitPromise = (async function(){
    try {
      var wpReq = null;
      chunks.push([['__myfaveTTT_wp_' + Date.now()], {}, function(req){ wpReq = req; }]);
      if(!wpReq || !wpReq.m) return null;

      var allIds = Object.keys(wpReq.m);
      var httpModId = null;
      var sdkModId = null;

      // Ưu tiên kiểm tra nhanh ID phổ biến trước (0.01ms), tự động quét chữ ký hàm nếu TikTok đổi mã bundle trong tương lai
      if(wpReq.m['345146']){
        var sFastHttp = Function.prototype.toString.call(wpReq.m['345146']);
        if(sFastHttp.indexOf('fetch@tiktok/webapp-common') >= 0 || (sFastHttp.indexOf('beforeHandleQuery') >= 0 && sFastHttp.indexOf('csrfToken') >= 0)){
          httpModId = '345146';
        }
      }
      if(wpReq.m['239034']){
        var sFastSdk = Function.prototype.toString.call(wpReq.m['239034']);
        if(sFastSdk.indexOf('_FETCH_SDK_INIT_CTHULHU') >= 0 && sFastSdk.indexOf('_FETCH_SDK_INIT_ZTI') >= 0){
          sdkModId = '239034';
        }
      }

      if(!httpModId || !sdkModId){
        for(var i = 0; i < allIds.length; i++){
          var id = allIds[i];
          var fn = wpReq.m[id];
          if(typeof fn !== 'function') continue;
          var src = Function.prototype.toString.call(fn);
          if(!httpModId && (src.indexOf('fetch@tiktok/webapp-common') >= 0 || (src.indexOf('beforeHandleQuery') >= 0 && src.indexOf('csrfToken') >= 0))){
            httpModId = id;
          }
          if(!sdkModId && src.indexOf('_FETCH_SDK_INIT_CTHULHU') >= 0 && src.indexOf('_FETCH_SDK_INIT_ZTI') >= 0){
            sdkModId = id;
          }
          if(httpModId && sdkModId) break;
        }
      }

      if(!httpModId) return null;
      var httpMod = wpReq(httpModId);
      var nativeHttp = (httpMod && httpMod.h && typeof httpMod.h.post === 'function' && typeof httpMod.h.get === 'function')
        ? httpMod.h
        : null;
      if(!nativeHttp && httpMod && typeof httpMod === 'object'){
        var expKeys = Object.keys(httpMod);
        for(var kIdx = 0; kIdx < expKeys.length; kIdx++){
          var cand = httpMod[expKeys[kIdx]];
          if(cand && typeof cand.post === 'function' && typeof cand.get === 'function'){
            nativeHttp = cand;
            break;
          }
        }
      }
      if(!nativeHttp) return null;

      // Tiền khởi tạo đầy đủ 3 SDK chữ ký bảo mật (SecSDK + Cthulhu + ZTI SecureSDK tt-ticket-guard) ngay cả khi đang đứng ở trang chủ '/'
      if(sdkModId){
        try {
          var sdkMod = wpReq(sdkModId);
          if(sdkMod && typeof sdkMod === 'object'){
            var sKeys = Object.keys(sdkMod);
            for(var sIdx = 0; sIdx < sKeys.length; sIdx++){
              var loaderObj = sdkMod[sKeys[sIdx]];
              if(loaderObj && typeof loaderObj.load === 'function'){
                try { await loaderObj.load(); } catch(_){}
              }
            }
          }
        } catch(_){}
      }

      if(!nativeHttp.appContext && typeof nativeHttp.init === 'function'){
        try { await nativeHttp.init(); } catch(_){}
      }

      // Đảm bảo lớp bắt thụ động header tt-ticket-guard-result luôn nằm ngoài cùng ngay cả sau khi SecSDK vừa quấn window.fetch
      __tttInstallPassiveActionHeaderSniffer();

      // Bọc nhẹ onJsonResponse 1 lần để đọc chính xác header tt-ticket-guard-result mà không can thiệp luồng ký
      if(nativeHttp.options && typeof nativeHttp.options.onJsonResponse === 'function' && !nativeHttp.options.__tttWrapped){
        var origOnJson = nativeHttp.options.onJsonResponse;
        nativeHttp.options.onJsonResponse = function(ctx){
          try {
            if(ctx && ctx.response && ctx.response.headers && typeof ctx.response.headers.get === 'function'){
              var rTg = String(ctx.response.headers.get('tt-ticket-guard-result') || '').trim();
              var rSt = Number(ctx.response.status || 200);
              var rBd = !!(ctx.response.headers.get('bdturing-verify') || ctx.response.headers.get('x-tt-verify-idv-decision-conf'));
              __tttRecordActionHttpMeta(ctx.response.url || '', rSt, rTg, rBd);
              if(ctx.json && typeof ctx.json === 'object'){
                ctx.json.__tttTicketGuard = rTg;
                ctx.json.__tttHttpStatus = rSt;
                ctx.json.__tttBdturing = rBd;
              }
            }
          } catch(_){}
          return origOnJson.apply(this, arguments);
        };
        nativeHttp.options.__tttWrapped = true;
      }

      // Đồng bộ mốc thời gian máy chủ tt-ticket-guard-server-ts qua providerPath '/passport/token/beat/web/' để chống lệch giờ máy tính
      if(!location.port && !window.__tttSkipTokenBeat){
        try {
          nativeHttp.isPageVisible = true;
          nativeHttp.isFocus = true;
          await nativeHttp.get('/passport/token/beat/web/', {
            query: { aid: '1459' },
            baseUrlType: 2
          });
        } catch(_){}
      }

      window.__tttNativeWpHttp = nativeHttp;
      return nativeHttp;
    } catch(_e){
      return null;
    } finally {
      window.__tttNativeWpInitPromise = null;
    }
  })();

  return window.__tttNativeWpInitPromise;
}

async function __tttEnsureUserContextReady(){
  var secUid = '';
  try {
    var nativeHttp = await __tttGetTikTokNativeHttp();
    if(nativeHttp && nativeHttp.appContext && nativeHttp.appContext.user && nativeHttp.appContext.user.secUid){
      secUid = String(nativeHttp.appContext.user.secUid);
    }
  } catch(_){}
  var intl = __tttGetInternal();
  try {
    if(intl && intl.z && intl.z.r === 'unset' && typeof intl.z.ae === 'function'){
      await intl.z.ae();
    }
  } catch(_){}
  if(!secUid){
    secUid = (intl && intl.z && intl.z.x && intl.z.x.secUid) || '';
  }
  if(!secUid){
    try {
      var uniEl = document.getElementById('__UNIVERSAL_DATA_FOR_REHYDRATION__');
      if(uniEl && uniEl.textContent){
        var uni = JSON.parse(uniEl.textContent);
        secUid = (uni && uni.__DEFAULT_SCOPE__ && uni.__DEFAULT_SCOPE__['webapp.app-context'] && uni.__DEFAULT_SCOPE__['webapp.app-context'].user && uni.__DEFAULT_SCOPE__['webapp.app-context'].user.secUid) || '';
      }
    } catch(_){}
  }
  if(!secUid && window.__$UNIVERSAL_DATA$__){
    try {
      secUid = (window.__$UNIVERSAL_DATA$__.__DEFAULT_SCOPE__['webapp.app-context'].user.secUid) || '';
    } catch(_){}
  }
  return secUid;
}

function __tttBuildSignedActionUrl(mode, vidId, authorSecUid){
  var intl = __tttGetInternal();
  var endpoint = (mode === 'bookmarked')
    ? 'https://www.tiktok.com/api/item/collect/'
    : 'https://www.tiktok.com/api/commit/item/digg/';
  var u = new URL(endpoint);
  if(location.hostname.indexOf('tiktok.com') >= 0) u.host = location.host;

  var baseParams = {};
  try {
    if(intl.Bn) Object.assign(baseParams, intl.Bn());
    if(intl.Hn) Object.assign(baseParams, intl.Hn());
  } catch(_){}
  if(!baseParams.aid) baseParams.aid = '1988';
  if(!baseParams.app_name) baseParams.app_name = 'tiktok_web';
  if(!baseParams.device_platform) baseParams.device_platform = 'web_pc';
  baseParams.from_page = (mode === 'bookmarked') ? 'video' : (baseParams.from_page || 'user');

  Object.keys(baseParams).forEach(function(k){
    if(baseParams[k] !== undefined && baseParams[k] !== null && baseParams[k] !== ''){
      u.searchParams.set(k, String(baseParams[k]));
    }
  });
  // Chỉ gắn thủ công msToken khi SecSDK chưa can thiệp để tránh nhân đôi 2 tham số msToken trên URL
  if(!window._FETCH_SDK_INIT_SECSDK){
    var msToken = __tttGetCookieVal('msToken');
    if(msToken) u.searchParams.set('msToken', msToken);
  }

  if(mode === 'bookmarked'){
    u.searchParams.delete('aweme_id');
    u.searchParams.set('itemId', String(vidId));
    u.searchParams.set('action', '2'); // 2 = ITEM_CANCEL_COLLECT (Bỏ lưu Yêu thích)
    u.searchParams.set('secUid', String(authorSecUid || ''));
  } else {
    u.searchParams.delete('itemId');
    u.searchParams.set('aweme_id', String(vidId));
    u.searchParams.set('type', '0');   // 0 = Undigg (Bỏ Thả tim)
    u.searchParams.set('channel_id', '3');
  }
  return u.toString();
}

function __tttIsAlreadyGoneCode(code){
  return code === 2054 || code === 2752 || code === 10201 || code === 10204 || code === 10215 || code === 10217 || code === 10221 || code === 10241;
}

function __tttIsCaptchaCode(code){
  return code === -1 || code === -4 || code === 10000 || code === 10113 || code === 10114;
}

function __tttIsAuthExpiredCode(code){
  return code === 10102 || code === 56009 || code === 209002;
}

function __tttShouldVerifyRemovalAt(liveCount){
  return liveCount === 1 || liveCount === 5 || (liveCount >= 10 && liveCount % 10 === 0);
}
window.__tttShouldVerifyRemovalAt = __tttShouldVerifyRemovalAt;

function __tttComputeJitteredPageDelayMs(minMs, maxMs){
  if(typeof window.__tttCleanupMinDelayOverrideMs === 'number' && window.__tttCleanupMinDelayOverrideMs >= 0){
    return window.__tttCleanupMinDelayOverrideMs;
  }
  var lo = minMs || 1100;
  var hi = maxMs || 2100;
  var base = lo + Math.floor(Math.random() * (hi - lo + 1));
  var factor = (window.__tttCleanupState && window.__tttCleanupState.adaptiveFactor) || 1.0;
  return Math.round(base * factor);
}

function __tttClassifyActionResponse(j, httpStatus, tgHeader, methodLabel, mode, nonJsonHint, bdturingFlag){
  var normStatus = Number(httpStatus || 0);
  var normTg = String(tgHeader || '').trim();
  var via = methodLabel || 'API';
  var hasBdturing = !!bdturingFlag;

  if(normStatus === 429 || normStatus === 503){
    return {
      ok: false,
      rateLimited: true,
      code: normStatus,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'HTTP ' + normStatus + ' (TikTok báo quá tốc độ tạm thời)'
    };
  }
  // Phát hiện từ chối ngầm tt-ticket-guard (ví dụ 1104) ngay cả khi body rỗng phi JSON hoặc JSON trả status_code=0 giả!
  if(normTg && normTg !== '0'){
    return {
      ok: false,
      ticketGuardFailed: true,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'Máy chủ TikTok từ chối ngầm thao tác do thiếu/lệch khóa bảo mật phiên (tt-ticket-guard-result=' + normTg + '). Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần!'
    };
  }
  if(hasBdturing){
    return {
      ok: false,
      captcha: true,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (header bdturing-verify)'
    };
  }
  if(!j || typeof j !== 'object'){
    if(__tttDetectCaptchaOnPage()){
      return {
        ok: false,
        captcha: true,
        tgCode: normTg,
        httpStatus: normStatus,
        method: via,
        reason: 'Phát hiện khung xác minh Captcha khi nhận phản hồi rỗng/phi JSON'
      };
    }
    return {
      ok: false,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: nonJsonHint || ('empty_or_non_json_http_' + normStatus)
    };
  }

  if(
    String(j.type || '').toLowerCase() === 'verify'
    || j.verify_center_decision_conf
    || j.bdturing_verify
    || (j.code !== undefined && j.code !== null && j.code !== '' && __tttIsCaptchaCode(Number(j.code)))
  ){
    var vCode = (j.code !== undefined && j.code !== null && j.code !== '') ? Number(j.code) : 10000;
    return {
      ok: false,
      captcha: true,
      code: vCode,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (code=' + vCode + ')'
    };
  }

  var rawCode = (j.status_code !== undefined) ? j.status_code : j.statusCode;
  var code = (rawCode !== undefined && rawCode !== null && rawCode !== '') ? Number(rawCode) : NaN;
  var msgTxt = String(j.status_msg || j.statusMsg || j.message || '');

  if(__tttIsAuthExpiredCode(code)){
    return {
      ok: false,
      authExpired: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'Phiên đăng nhập TikTok đã hết hạn hoặc bị đăng xuất bảo vệ (mã ' + code + (msgTxt ? ': ' + msgTxt : '') + '). Hãy tải lại trang và đăng nhập lại nick TikTok!'
    };
  }
  if(__tttIsAlreadyGoneCode(code)){
    return {
      ok: true,
      method: 'GONE',
      alreadyGone: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus
    };
  }
  if(code === 2150 || code === 2210){
    return {
      ok: false,
      rateLimited: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok giới hạn tốc độ (mã ' + code + (msgTxt ? ': ' + msgTxt : '') + ')'
    };
  }
  if(__tttIsCaptchaCode(code)){
    return {
      ok: false,
      captcha: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (code=' + code + ')'
    };
  }
  if(code === 0){
    // Trên TikTok Web (module 186035), khi gọi /api/commit/item/digg/ với type=0 (Undigg),
    // nếu j.is_digg === 0 (trùng với request type=0) nghĩa là backend từ chối ngầm (interaction_error="backend")!
    if(mode === 'likes' && j.is_digg !== undefined && j.is_digg !== null && Number(j.is_digg) === 0){
      return {
        ok: false,
        silentReject: true,
        code: 0,
        isDigg: 0,
        tgCode: normTg,
        httpStatus: normStatus,
        method: via,
        reason: 'Máy chủ TikTok từ chối ngầm thao tác Bỏ tim (status_code=0 nhưng is_digg=0 — backend silent reject)'
      };
    }
    return {
      ok: true,
      method: via,
      code: 0,
      tgCode: normTg,
      httpStatus: normStatus
    };
  }
  if(/too fast|quá nhanh|frequency|try again later|thử lại sau|ratelimit|rate limit|operated too frequently|thao tác quá nhanh/i.test(msgTxt)){
    return {
      ok: false,
      rateLimited: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok giới hạn tốc độ (mã ' + code + (msgTxt ? ': ' + msgTxt : '') + ')'
    };
  }
  if(/captcha|verify|shark/i.test(msgTxt)){
    return {
      ok: false,
      captcha: true,
      code: code,
      tgCode: normTg,
      httpStatus: normStatus,
      method: via,
      reason: 'TikTok yêu cầu xác minh Captcha (code=' + code + ')'
    };
  }
  return {
    ok: false,
    code: code,
    tgCode: normTg,
    httpStatus: normStatus,
    method: via,
    reason: 'api_code_' + code + ':' + msgTxt
  };
}
window.__tttClassifyActionResponse = __tttClassifyActionResponse;

function __tttWithTimeout(promise, ms, timeoutTag){
  return new Promise(function(resolve, reject){
    var done = false;
    var timer = setTimeout(function(){
      if(done) return;
      done = true;
      reject(new Error(timeoutTag || ('timeout_' + ms + 'ms')));
    }, ms);
    Promise.resolve(promise).then(function(val){
      if(done) return;
      done = true;
      clearTimeout(timer);
      resolve(val);
    }, function(err){
      if(done) return;
      done = true;
      clearTimeout(timer);
      reject(err);
    });
  });
}

// Tầng A: Hủy qua bộ HTTP Client gốc của TikTok Web (F.h.post -> tự động đính kèm đủ tt-ticket-guard-client-data + cthulhu + X-Dynosaur + X-Gnarly!)
async function __tttApiUnmarkItem(itemObj, mode){
  var vidId = String((itemObj && itemObj.id) || itemObj || '');
  var authorSecUid = (itemObj && itemObj.author && (itemObj.author.secUid || itemObj.author.sec_uid)) || '';
  if(__tttDetectCaptchaOnPage()){
    return { ok: false, captcha: true, reason: 'Phát hiện khung Captcha trên trang' };
  }
  await __tttEnsureUserContextReady();
  var nativeHttp = await __tttGetTikTokNativeHttp();

  var csrf = (nativeHttp && nativeHttp.csrfToken) || __tttGetCookieVal('tt_csrf_token') || __tttGetCookieVal('passport_csrf_token') || '';
  if(!csrf && !window.__tttCachedSwCsrfChecked){
    window.__tttCachedSwCsrfChecked = true;
    try {
      var ckRes = await __tttCallSW('GET_TIKTOK_COOKIES', {}, 5000);
      if(ckRes && ckRes.map && ckRes.map.tt_csrf_token){
        window.__tttCachedSwCsrf = ckRes.map.tt_csrf_token;
      }
    } catch(_){}
  }
  if(!csrf && window.__tttCachedSwCsrf) csrf = window.__tttCachedSwCsrf;

  // 1) Nhánh chính trên TikTok thật: Gọi đúng singleton F.h.post của TikTok Web để SecureSDK ký khóa phiên localStorage['security-sdk/s_sdk_crypt_sdk']
  if(nativeHttp){
    var endpointPath = (mode === 'bookmarked') ? '/api/item/collect/' : '/api/commit/item/digg/';
    var targetEndpoint = location.port ? (location.origin + endpointPath) : endpointPath;
    var queryObj = (mode === 'bookmarked')
      ? {
          aid: 1988,
          itemId: String(vidId),
          action: 2,
          secUid: String(authorSecUid || '')
        }
      : {
          aid: 1988,
          aweme_id: String(vidId),
          channel_id: 3,
          type: 0
        };
    var postOpts = {
      query: queryObj,
      baseUrlType: 2,
      headers: csrf ? { 'tt-csrf-token': csrf } : {}
    };
    __tttActionMetaByVid.delete(String(vidId));
    __tttActionMetaByVid.delete('__latest__');
    try {
      nativeHttp.isPageVisible = true;
      nativeHttp.isFocus = true;
      var nj = await __tttWithTimeout(nativeHttp.post(targetEndpoint, postOpts), 15000, 'native_post_timeout_15s');
      var meta = __tttActionMetaByVid.get(String(vidId)) || __tttActionMetaByVid.get('__latest__') || null;
      var nTg = (nj && typeof nj === 'object' && nj.__tttTicketGuard)
        ? String(nj.__tttTicketGuard)
        : ((meta && meta.tg) ? String(meta.tg) : '');
      var nStatus = (nj && typeof nj === 'object' && nj.__tttHttpStatus)
        ? Number(nj.__tttHttpStatus)
        : ((meta && meta.status) ? Number(meta.status) : 200);
      var nBdturing = !!((nj && typeof nj === 'object' && nj.__tttBdturing) || (meta && meta.bdturing));
      var nonJsonHint = '';
      if(typeof nj === 'string'){
        var trimmed = nj.trim();
        if(!trimmed){
          nj = null;
          nonJsonHint = 'native_empty_http_' + nStatus;
        } else {
          try {
            nj = JSON.parse(trimmed);
          } catch(_){
            nonJsonHint = 'native_non_json_http_' + nStatus + ':' + trimmed.slice(0, 60);
            nj = null;
          }
        }
      }
      var classified = __tttClassifyActionResponse(nj, nStatus, nTg, 'NATIVE_SDK', mode, nonJsonHint, nBdturing);
      classified.usedNativeHttp = true;
      return classified;
    } catch(err){
      var errMeta = __tttActionMetaByVid.get(String(vidId)) || __tttActionMetaByVid.get('__latest__') || null;
      // fetchData trong module 345146 reject đối tượng Response khi HTTP status >= 400 hoặc khi R.json() ném lỗi trên HTTP 200 body rỗng!
      if(err && typeof err.status === 'number'){
        var errTg = (err.headers && typeof err.headers.get === 'function')
          ? String(err.headers.get('tt-ticket-guard-result') || '').trim()
          : '';
        if(!errTg && errMeta && errMeta.tg) errTg = String(errMeta.tg);
        var errBd = !!(
          (err.headers && typeof err.headers.get === 'function' && (err.headers.get('bdturing-verify') || err.headers.get('x-tt-verify-idv-decision-conf')))
          || (errMeta && errMeta.bdturing)
        );
        var errJson = null;
        var errHint = 'native_http_' + err.status;
        try {
          if(!err.bodyUsed && typeof err.text === 'function'){
            var errTxt = await err.text();
            if(errTxt && errTxt.trim()){
              errJson = JSON.parse(errTxt);
            } else {
              errHint = 'native_empty_http_' + err.status;
            }
          }
        } catch(_){}
        var rejRes = __tttClassifyActionResponse(errJson, err.status, errTg, 'NATIVE_SDK', mode, errHint, errBd);
        rejRes.usedNativeHttp = true;
        return rejRes;
      }
      var nem = String((err && err.message) || err);
      if(/timeout/i.test(nem)){
        if(__tttDetectCaptchaOnPage() || (errMeta && errMeta.bdturing)){
          return {
            ok: false,
            captcha: true,
            usedNativeHttp: true,
            method: 'NATIVE_SDK',
            reason: 'TikTok đang mở khung xác minh Captcha (checkVerify) — Hãy giải Captcha rồi bấm Tiếp tục'
          };
        }
        return { ok: false, usedNativeHttp: true, method: 'NATIVE_SDK', reason: 'fetch_timeout_15s' };
      }
      if(__tttDetectCaptchaOnPage() || (errMeta && errMeta.bdturing)){
        return {
          ok: false,
          captcha: true,
          usedNativeHttp: true,
          method: 'NATIVE_SDK',
          reason: 'Phát hiện khung xác minh Captcha trên trang'
        };
      }
      if(errMeta && errMeta.status > 0){
        var metaRes = __tttClassifyActionResponse(null, errMeta.status, errMeta.tg, 'NATIVE_SDK', mode, 'native_parse_err_http_' + errMeta.status, errMeta.bdturing);
        metaRes.usedNativeHttp = true;
        return metaRes;
      }
      // Khi nativeHttp đang hoạt động, TUYỆT ĐỐI KHÔNG rơi xuống window.fetch thô (vì window.fetch thô thiếu tt-ticket-guard-client-data sẽ nhận status_code=0 giả!)
      return {
        ok: false,
        usedNativeHttp: true,
        method: 'NATIVE_SDK',
        reason: 'native_post_err:' + nem
      };
    }
  }

  // 2) Nhánh dự phòng tiêu chuẩn (chỉ dùng cho môi trường mock offline hoặc khi chunk Webpack chưa nạp)
  var url = __tttBuildSignedActionUrl(mode, vidId, authorSecUid);
  var ctrl = new AbortController();
  var timer = setTimeout(function(){ ctrl.abort(); }, 15000);
  try {
    var hdrs = {
      'Accept': 'application/json, text/plain, */*'
    };
    if(csrf){
      hdrs['tt-csrf-token'] = csrf;
    }
    var resp = await window.fetch(url, {
      method: 'POST',
      credentials: 'include',
      headers: hdrs,
      signal: ctrl.signal
    });
    if(resp.status === 429 || resp.status === 503){
      return { ok: false, rateLimited: true, code: resp.status, httpStatus: resp.status, reason: 'HTTP ' + resp.status + ' (TikTok báo quá tốc độ tạm thời)' };
    }
    var tgHeader = (resp.headers && typeof resp.headers.get === 'function')
      ? String(resp.headers.get('tt-ticket-guard-result') || '').trim()
      : '';
    var bdHeader = !!(resp.headers && typeof resp.headers.get === 'function' && (resp.headers.get('bdturing-verify') || resp.headers.get('x-tt-verify-idv-decision-conf')));
    var txt = await resp.text();
    if(!txt || !txt.trim()){
      return __tttClassifyActionResponse(null, resp.status, tgHeader, 'API', mode, 'empty_http_' + resp.status, bdHeader);
    }
    var j = null;
    try {
      j = JSON.parse(txt);
    } catch(_){
      return __tttClassifyActionResponse(null, resp.status, tgHeader, 'API', mode, 'http_' + resp.status + '_non_json:' + txt.slice(0, 60), bdHeader);
    }
    return __tttClassifyActionResponse(j, resp.status, tgHeader, 'API', mode, '', bdHeader);
  } catch(e){
    if(__tttDetectCaptchaOnPage()){
      return { ok: false, captcha: true, reason: 'Phát hiện khung xác minh Captcha trên trang' };
    }
    var em = String((e && e.message) || e);
    if(/abort|timeout/i.test(em)) return { ok: false, reason: 'fetch_timeout_15s' };
    return { ok: false, reason: em };
  } finally {
    clearTimeout(timer);
  }
}
window.__tttApiUnmarkItem = __tttApiUnmarkItem;

// Tầng B (Chỉ dùng dự phòng khi KHÔNG có nativeHttp — tuyệt đối không click mù khi nativeHttp đã hoạt động hoặc khi URL không khớp vidId!)
async function __tttUiFallbackUnmarkItem(vidId, mode){
  try {
    if(window.__tttNativeWpHttp){
      return { ok: false, reason: 'ui_fallback_disabled_when_native_http_active' };
    }
    var cardLink = document.querySelector('a[href*="/video/' + vidId + '"], a[href*="/photo/' + vidId + '"]');
    if(cardLink){
      cardLink.click();
      await window.__tttUnthrottledSleep(1400);
    }
    if(location.pathname.indexOf(String(vidId)) < 0){
      return { ok: false, reason: 'ui_card_not_in_dom' };
    }
    var sels = (mode === 'bookmarked')
      ? ['[data-e2e="browse-favorite-icon"]', '[data-e2e="favorite-icon"]', '[data-e2e="undefined-icon"]', '[data-e2e="browse-collect-icon"]', '[data-e2e*="collect-icon"]']
      : ['[data-e2e="browse-like-icon"]', '[data-e2e="like-icon"]'];

    var iconEl = null;
    for(var i = 0; i < sels.length; i++){
      var cand = document.querySelector(sels[i]);
      if(cand){ iconEl = cand; break; }
    }
    if(!iconEl) return { ok: false, reason: 'ui_button_not_found' };

    var btn = iconEl.closest('button, [role="button"]') || iconEl;
    var ariaPressed = btn.getAttribute('aria-pressed');
    if(ariaPressed === 'false'){
      return { ok: true, method: 'UI_ALREADY_OFF' };
    }
    btn.click();
    await window.__tttUnthrottledSleep(600);
    var closeBtn = document.querySelector('[data-e2e="browse-close"]');
    if(closeBtn) closeBtn.click();
    return { ok: true, method: 'UI_CLICK' };
  } catch(e){
    return { ok: false, reason: 'ui_err:' + String(e && e.message || e) };
  }
}
window.__tttUiFallbackUnmarkItem = __tttUiFallbackUnmarkItem;

// Bộ phân tích nghiêm ngặt JSON danh sách Favorites / Likes (chống tuyệt đối lỗi ép undefined -> 0 -> [] gây dương tính giả verified=true!)
function __tttParseListJsonPayload(j, httpStatus, cursor, sourceLabel){
  var curStr = String(cursor || '0');
  var stNum = Number(httpStatus || 200);
  var src = sourceLabel || 'list';
  if(!j || typeof j !== 'object'){
    return { error: src + '_non_object_http_' + stNum, items: [], hasMore: false, nextCursor: curStr };
  }

  if(
    String(j.type || '').toLowerCase() === 'verify'
    || j.verify_center_decision_conf
    || j.bdturing_verify
    || (j.code !== undefined && j.code !== null && j.code !== '' && __tttIsCaptchaCode(Number(j.code)))
  ){
    var vCode = (j.code !== undefined && j.code !== null && j.code !== '') ? Number(j.code) : 10000;
    return { captcha: true, code: vCode, items: [], hasMore: false, nextCursor: curStr };
  }

  var rawCode = (j.status_code !== undefined && j.status_code !== null && j.status_code !== '')
    ? j.status_code
    : ((j.statusCode !== undefined && j.statusCode !== null && j.statusCode !== '') ? j.statusCode : undefined);
  var hasExplicitCode = (rawCode !== undefined);
  var code = hasExplicitCode ? Number(rawCode) : NaN;

  if(hasExplicitCode && !isNaN(code)){
    if(__tttIsAuthExpiredCode(code)){
      return { authExpired: true, code: code, error: 'auth_expired_' + code, items: [], hasMore: false, nextCursor: curStr };
    }
    if(code === 2150 || code === 2210){
      return { rateLimited: true, code: code, items: [], hasMore: false, nextCursor: curStr };
    }
    if(__tttIsCaptchaCode(code)){
      return { captcha: true, code: code, items: [], hasMore: false, nextCursor: curStr };
    }
  }

  var msgTxt = String(j.status_msg || j.statusMsg || j.message || '');
  if(/captcha|verify|shark/i.test(msgTxt) && String(j.message || '').toLowerCase() !== 'error'){
    return { captcha: true, code: isNaN(code) ? 10000 : code, items: [], hasMore: false, nextCursor: curStr };
  }

  if(stNum >= 400){
    return {
      error: src + '_http_' + stNum + ((!isNaN(code) && code !== stNum) ? ('_code_' + code) : ''),
      items: [],
      hasMore: false,
      nextCursor: curStr
    };
  }
  if(!hasExplicitCode || isNaN(code) || String(j.message || '').toLowerCase() === 'error'){
    return { error: src + '_invalid_schema', items: [], hasMore: false, nextCursor: curStr };
  }
  if(code !== 0){
    return { error: src + '_status_' + code, items: [], hasMore: false, nextCursor: curStr };
  }

  var hasItemsArr = Array.isArray(j.itemList);
  var explicitEmpty = (j.hasMore === false || j.hasMore === 0 || j.has_more === false || j.has_more === 0);
  if(!hasItemsArr && !explicitEmpty){
    return { error: src + '_missing_item_list', items: [], hasMore: false, nextCursor: curStr };
  }

  var items = hasItemsArr ? j.itemList : [];
  var nextCur = String(j.cursor !== undefined && j.cursor !== null ? j.cursor : '0');
  var rawHasMore = (j.hasMore !== undefined) ? j.hasMore : j.has_more;
  var hasMore = !!rawHasMore && nextCur !== '0' && nextCur !== '-1';
  return { items: items, hasMore: hasMore, nextCursor: nextCur, source: src };
}

// Tải 1 trang danh sách Favorites hoặc Likes từ TikTok (Ưu tiên F.h.get có chữ ký needSign -> intl.B fetch -> dự phòng Signed Mobile listcollection)
async function __tttFetchTikTokListPage(mode, cursor, disableMobileFallback){
  var secUid = await __tttEnsureUserContextReady();
  var nativeHttp = await __tttGetTikTokNativeHttp();
  var listPath = (mode === 'bookmarked') ? '/api/user/collect/item_list/' : '/api/favorite/item_list/';
  var lastErr = '';

  // 1) Nhánh chính: dùng nativeHttp.get(..., { needSign: true, cache: 'no-store' }) — hoạt động ổn định 100% ngay cả từ trang chủ '/'
  if(nativeHttp){
    try {
      nativeHttp.isPageVisible = true;
      nativeHttp.isFocus = true;
      var targetListEndpoint = location.port ? (location.origin + listPath) : listPath;
      var nj = await __tttWithTimeout(
        nativeHttp.get(targetListEndpoint, {
          query: {
            aid: 1988,
            count: 16,
            cursor: String(cursor || '0'),
            secUid: secUid
          },
          baseUrlType: 2,
          needSign: true,
          cache: 'no-store'
        }),
        15000,
        'native_list_timeout_15s'
      );
      if(typeof nj === 'string' && nj.trim()){
        nj = JSON.parse(nj);
      }
      if(nj && typeof nj === 'object'){
        var nParsed = __tttParseListJsonPayload(nj, Number(nj.__tttHttpStatus || 200), cursor, 'native_web');
        if(nParsed.authExpired || nParsed.rateLimited || nParsed.captcha || !nParsed.error){
          return nParsed;
        }
        lastErr = nParsed.error;
      }
    } catch(nErr){
      if(__tttDetectCaptchaOnPage()){
        return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      if(nErr && (nErr.status === 429 || nErr.status === 503)){
        return { rateLimited: true, code: nErr.status, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      if(nErr && typeof nErr.status === 'number'){
        if(nErr.headers && typeof nErr.headers.get === 'function' && (nErr.headers.get('bdturing-verify') || nErr.headers.get('x-tt-verify-idv-decision-conf'))){
          return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
        }
        try {
          if(!nErr.bodyUsed && typeof nErr.text === 'function'){
            var nErrTxt = await nErr.text();
            if(nErrTxt && nErrTxt.trim()){
              var nErrJson = JSON.parse(nErrTxt);
              var neParsed = __tttParseListJsonPayload(nErrJson, nErr.status, cursor, 'native_list');
              if(neParsed.authExpired || neParsed.rateLimited || neParsed.captcha){
                return neParsed;
              }
            }
          }
        } catch(_){}
        lastErr = 'native_list_http_' + nErr.status;
      } else {
        lastErr = 'native_list_err';
      }
    }
  }

  // 2) Nhánh thứ cấp: intl.B + window.fetch
  var intl = __tttGetInternal();
  var apiUrl = '';
  if(intl && intl.B){
    var builder = new intl.B(mode === 'bookmarked' ? 'bookmarked' : 'likes').P(String(cursor || '0')).b(16);
    if(secUid && typeof builder.Te === 'function'){
      builder.Te(secUid);
    }
    var parsedApi = new URL(builder.y());
    if(location.hostname.indexOf('tiktok.com') >= 0) parsedApi.host = location.host;
    apiUrl = parsedApi.toString();
  } else {
    apiUrl = location.origin + listPath + '?aid=1988&app_name=tiktok_web&device_platform=web_pc&count=16&cursor=' + encodeURIComponent(String(cursor || '0')) + '&secUid=' + encodeURIComponent(secUid);
  }

  for(var att = 0; att < 2; att++){
    try {
      var resp = await window.fetch(apiUrl, { method: 'GET', credentials: 'include', cache: 'no-store' });
      if(resp.status === 429 || resp.status === 503){
        return { rateLimited: true, code: resp.status, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      if(resp.headers && typeof resp.headers.get === 'function' && (resp.headers.get('bdturing-verify') || resp.headers.get('x-tt-verify-idv-decision-conf'))){
        return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      var raw = await resp.text();
      if(!raw || !raw.trim()){
        lastErr = (!resp.ok) ? ('list_http_' + resp.status) : (lastErr || ('list_non_json_http_' + resp.status));
        if(att === 0 && resp.status >= 500) await window.__tttUnthrottledSleep(500);
        else if(!resp.ok) break;
        else if(att === 0) await window.__tttUnthrottledSleep(500);
        continue;
      }
      var j = null;
      try {
        j = JSON.parse(raw);
      } catch(_pErr){
        lastErr = (!resp.ok) ? ('list_http_' + resp.status) : ('list_parse_err_http_' + resp.status);
        if(att === 0 && resp.status >= 500) await window.__tttUnthrottledSleep(500);
        else break;
        continue;
      }
      var wParsed = __tttParseListJsonPayload(j, resp.status, cursor, 'list');
      if(wParsed.authExpired || wParsed.rateLimited || wParsed.captcha){
        return wParsed;
      }
      if(wParsed.error){
        lastErr = (!resp.ok) ? ('list_http_' + resp.status) : wParsed.error;
        if(att === 0 && resp.status >= 500){
          await window.__tttUnthrottledSleep(500);
          continue;
        }
        break;
      }
      wParsed.source = 'web';
      return wParsed;
    } catch(_e){
      if(__tttDetectCaptchaOnPage()){
        return { captcha: true, code: 10000, items: [], hasMore: false, nextCursor: String(cursor || '0') };
      }
      lastErr = lastErr || 'list_fetch_err';
    }
  }

  // 3) Dự phòng trực tiếp từ Mobile API listcollection (luôn đọc được danh sách Favorites trên điện thoại kể cả khi Web trả rỗng)
  if(mode === 'bookmarked' && !disableMobileFallback && !window.__tttSkipMobileVerify){
    try {
      var swList = await __tttCallSW('SW_LIST_COLLECTION', {
        cursor: String(cursor || '0'),
        count: 16,
        localTestOrigin: location.port ? location.origin : ''
      }, 20000);
      if(swList && swList.success && Array.isArray(swList.items)){
        return {
          items: swList.items,
          hasMore: !!swList.hasMore,
          nextCursor: String(swList.nextCursor || '0'),
          source: 'mobile_listcollection'
        };
      }
    } catch(_){}
  }

  return { error: lastErr || 'list_unavailable', items: [], hasMore: false, nextCursor: '0' };
}
window.__tttFetchTikTokListPage = __tttFetchTikTokListPage;

// Kiểm chứng chéo với máy chủ (Web + Mobile listcollection trên điện thoại) có chống trễ đồng bộ replica 3 nhịp;
// TUYỆT ĐỐI KHÔNG trả verified=true giả khi API danh sách bị lỗi / rateLimited / captcha!
async function __tttVerifyRemovedOnServer(mode, expectedGoneId, checkCursor, checkPhoneToo){
  var cur = String(checkCursor || '0');
  var targetId = String(expectedGoneId || '');
  if(!targetId) return { verified: true };

  var fastMs = (typeof window.__tttVerifyFastRetryMs === 'number' && window.__tttVerifyFastRetryMs >= 0)
    ? window.__tttVerifyFastRetryMs
    : null;
  var waitSchedule = (fastMs !== null) ? [fastMs, fastMs, fastMs] : [500, 1100, 2000];
  var abortCheckFn = function(){ return !!(window.__tttCleanupState && window.__tttCleanupState.running && window.__tttCleanupState.stopRequested); };

  var webConfirmedGone = false;
  var phoneConfirmedGone = false;
  var lastVerifyErr = '';
  var sawCaptcha = false;
  var sawRateLimit = false;
  var sawAuthExpired = false;

  for(var retry = 0; retry < waitSchedule.length; retry++){
    await window.__tttUnthrottledSleep(waitSchedule[retry], abortCheckFn);
    if(abortCheckFn()){
      return { verified: false, aborted: true, reason: 'Đã dừng theo yêu cầu người dùng' };
    }
    var webPage = await __tttFetchTikTokListPage(mode, cur, true);
    if(webPage && webPage.authExpired){
      sawAuthExpired = true;
      lastVerifyErr = 'auth_expired_' + (webPage.code || '');
      break;
    }
    if(webPage && webPage.captcha){
      sawCaptcha = true;
      lastVerifyErr = 'captcha_' + (webPage.code || '');
      break;
    }
    if(!webPage || webPage.error || webPage.rateLimited || !Array.isArray(webPage.items)){
      if(webPage && webPage.rateLimited){
        sawRateLimit = true;
        lastVerifyErr = 'rate_limited_' + (webPage.code || '');
      } else {
        lastVerifyErr = (webPage && webPage.error) || 'web_list_unavailable';
      }
      continue;
    }
    var stillInWeb = webPage.items.some(function(x){ return x && String(x.id) === targetId; });
    if(!stillInWeb){
      webConfirmedGone = true;
      break;
    }
    if(retry === waitSchedule.length - 1){
      return {
        verified: false,
        source: 'web_list',
        reason: 'Video ' + targetId + ' vẫn còn nguyên trong danh sách trên máy chủ Web sau khi gọi API hủy'
      };
    }
  }

  // Đối chiếu với danh sách Favorites gốc trên điện thoại (aweme/v1/aweme/listcollection/):
  // - Chạy ở bài đầu tiên (checkPhoneToo && mobileCursorCompatible), HOẶC
  // - Chạy làm nguồn xác minh dự phòng khi danh sách Web bị lỗi (!webConfirmedGone)
  var numCur = Number(cur);
  var mobileCursorCompatible = (cur === '0') || (!isNaN(numCur) && numCur > 0 && numCur < 100000);
  var needPhoneCheck = (mode === 'bookmarked' && !window.__tttSkipMobileVerify && !sawAuthExpired && ((checkPhoneToo && mobileCursorCompatible) || !webConfirmedGone));
  if(needPhoneCheck){
    var mobQueryCursor = mobileCursorCompatible ? cur : '0';
    var mobCount = (cur === '0') ? 24 : 30;
    for(var mTry = 0; mTry < 2; mTry++){
      if(abortCheckFn()){
        return { verified: false, aborted: true, reason: 'Đã dừng theo yêu cầu người dùng' };
      }
      try {
        var mobPage = await __tttCallSW('SW_LIST_COLLECTION', {
          cursor: mobQueryCursor,
          count: mobCount,
          localTestOrigin: location.port ? location.origin : ''
        }, 15000);
        if(mobPage && mobPage.success && Array.isArray(mobPage.items)){
          var stillOnPhone = mobPage.items.some(function(x){ return x && String(x.id) === targetId; });
          if(!stillOnPhone){
            // Công nhận phoneConfirmedGone khi cursor tương thích (cur === '0' hoặc offset < 100000), HOẶC khi mobQueryCursor='0' trả hết toàn bộ danh sách (!mobPage.hasMore)
            if(mobileCursorCompatible || !mobPage.hasMore){
              phoneConfirmedGone = true;
            }
            break;
          }
          if(mTry === 0){
            await window.__tttUnthrottledSleep(fastMs !== null ? fastMs : 1500, abortCheckFn);
            continue;
          }
          return {
            verified: false,
            source: 'phone_listcollection',
            reason: 'Video ' + targetId + ' vẫn còn nguyên trên danh sách Favorites điện thoại (máy chủ từ chối ngầm thao tác xóa)'
          };
        } else if(mobPage && mobPage.error){
          lastVerifyErr = lastVerifyErr || String(mobPage.error);
        }
        break;
      } catch(_){
        break;
      }
    }
  }

  if(!webConfirmedGone && !phoneConfirmedGone){
    return {
      verified: false,
      verifyUnavailable: true,
      captcha: sawCaptcha || __tttDetectCaptchaOnPage(),
      rateLimited: sawRateLimit,
      authExpired: sawAuthExpired,
      source: 'verify_unavailable',
      reason: 'Không tải được danh sách hợp lệ từ máy chủ (' + (lastVerifyErr || 'list_unavailable') + ') để xác nhận video ' + targetId + ' đã xóa thật'
    };
  }

  return { verified: true, source: webConfirmedGone ? 'web_list' : 'phone_listcollection' };
}
window.__tttVerifyRemovedOnServer = __tttVerifyRemovedOnServer;

// Chẩn đoán chính xác nguyên nhân khi máy chủ trả status_code=0 nhưng bài vẫn chưa xóa khỏi danh sách:
// Phân biệt rõ lỗi khóa phiên (1104 -> đăng nhập lại) với cơ chế TikTok tạm khóa ngầm ghi Favorites trên Web (ticket-guard=0 -> chờ 24-72h)
function __tttBuildUnverifiedDiagnosis(mode, vidId, actionRes, vCheck, liveCount){
  var tg = String((actionRes && actionRes.tgCode) || '').trim();
  var via = String((actionRes && actionRes.method) || 'API');
  var httpSt = Number((actionRes && actionRes.httpStatus) || 200);
  var src = (vCheck && vCheck.source) || 'server';
  var rawReason = (vCheck && vCheck.reason) || ('Video ' + vidId + ' vẫn còn trong danh sách máy chủ');

  if(tg && tg !== '0'){
    return {
      kind: 'session_key_mismatch',
      statusText: '⚠️ Phiên đăng nhập TikTok bị lệch khóa bảo mật thao tác (tt-ticket-guard=' + tg + '). Máy chủ trả mã 0 nhưng từ chối ghi DB. Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần để làm mới khóa phiên, sau đó chạy lại!',
      logs: [
        '🛑 PHÁT HIỆN LỆCH KHÓA PHIÊN [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', tt-ticket-guard=' + tg + ', method=' + via + ')'
      ]
    };
  }

  if(tg === '0' || liveCount > 1 || via === 'NATIVE_SDK'){
    if(mode === 'bookmarked'){
      return {
        kind: 'server_antispam_write_freeze',
        statusText: '🧊 Máy chủ TikTok đang TẠM KHÓA NGẦM thao tác Bỏ lưu (Favorites) trên Web của nick này do chống spam (API trả status_code=0 & tt-ticket-guard=' + (tg || '0') + ' hợp lệ nhưng máy chủ lặng lẽ bỏ qua không ghi DB — kể cả bấm nút Bỏ lưu thủ công trên Web TikTok hiện cũng bị máy chủ phớt lờ, trong khi mục Hủy Likes ❤️ vẫn xóa bình thường). Cách xử lý: (1) Tạm nghỉ 24–72h KHÔNG chạy hay bấm Lưu/Bỏ lưu trên Web để TikTok tự gỡ khóa (hoặc bỏ lưu trực tiếp trên App điện thoại); (2) Sau đó bấm nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" bên dưới để kiểm tra an toàn — khi mở khóa lại hãy chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm".',
        logs: [
          '🛑 PHÁT HIỆN KHÓA GHI NGẦM TỪ MÁY CHỦ TIKTOK [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', status_code=0, tt-ticket-guard=' + (tg || '0') + ', method=' + via + ', bài thử #' + liveCount + ')',
          '🧊 CHẨN ĐOÁN: Khóa bảo mật trình duyệt hợp lệ 100% (KHÔNG phải lỗi đăng nhập 1104), nhưng tài khoản đang bị máy chủ TikTok tạm đóng băng ghi /api/item/collect/ trên Web sau đợt hủy số lượng lớn (tự tay bấm nút Bookmark trên Web cũng không ghi DB, còn Hủy Likes vẫn hoạt động bình thường). Hãy chờ 24–72h không gọi collect (hoặc gỡ trên App điện thoại), rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" và chạy ở nhịp Chậm Bền Bỉ.'
        ]
      };
    }
    return {
      kind: 'server_antispam_write_freeze',
      statusText: '🧊 Máy chủ TikTok đang TẠM KHÓA NGẦM thao tác Bỏ tim (Likes) trên Web của nick này do chống spam (API trả status_code=0 & tt-ticket-guard=' + (tg || '0') + ' nhưng chưa ghi DB). Hãy tạm nghỉ 24–72h không spam Likes, sau đó bấm "🔍 Kiểm tra mở khóa (Thử 1 bài)" để kiểm tra và chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm".',
      logs: [
        '🛑 PHÁT HIỆN KHÓA GHI NGẦM LIKES [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', tt-ticket-guard=' + (tg || '0') + ', method=' + via + ')'
      ]
    };
  }

  return {
    kind: 'unverified_no_sdk_header',
    statusText: '❌ Máy chủ TikTok trả status_code=0 nhưng chưa xóa thật trên điện thoại (chưa thấy header tt-ticket-guard hoặc nick đang bị tạm khóa ghi ngầm 24–72h). Hãy bấm F5 tải lại trang TikTok rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)"; nếu vẫn giữ nguyên thì tài khoản đang bị TikTok tạm đóng băng ghi trên Web 24–72h (mục Hủy Likes vẫn dùng bình thường).',
    logs: [
      '🛑 PHÁT HIỆN XÓA GIẢ [' + src + ']: ' + rawReason + ' (HTTP ' + httpSt + ', method=' + via + ', tt-ticket-guard=trống)'
    ]
  };
}
window.__tttBuildUnverifiedDiagnosis = __tttBuildUnverifiedDiagnosis;

async function __tttSleepInterruptible(ms){
  var st = window.__tttCleanupState;
  if(st.stopRequested) return;
  if(st.paused) await __tttWaitCleanupUnpaused();
  if(st.stopRequested) return;
  await window.__tttUnthrottledSleep(ms, function(){
    return st.stopRequested || st.paused;
  });
  if(st.paused && !st.stopRequested){
    await __tttWaitCleanupUnpaused();
  }
}

async function __tttHandleRateLimitCooldown(reasonText, targetHint){
  var st = window.__tttCleanupState;
  st.consecutiveRateLimits = (st.consecutiveRateLimits || 0) + 1;
  st.cooldownCount = (st.cooldownCount || 0) + 1;
  st.consecutiveOk = 0;
  st.adaptiveFactor = Math.min(2.5, Number(((st.adaptiveFactor || 1.0) * 1.25).toFixed(2)));

  var ladder = [90, 180, 360, 600];
  var waitSec = ladder[Math.min(ladder.length - 1, st.consecutiveRateLimits - 1)];
  if(typeof window.__tttRateLimitCooldownOverrideSec === 'number' && window.__tttRateLimitCooldownOverrideSec > 0){
    waitSec = Math.max(1, Math.round(window.__tttRateLimitCooldownOverrideSec));
  }

  __tttCleanupLog('⏳ ' + reasonText + ' -> Tự chờ nguội ' + waitSec + 's & giãn nhịp lên ' + st.adaptiveFactor + 'x rồi tự thử lại ' + targetHint + '...');
  __tttRefreshCleanupModalProgress();

  for(var cd = waitSec; cd > 0; cd--){
    if(st.stopRequested) break;
    if(st.paused) await __tttWaitCleanupUnpaused();
    if(st.stopRequested) break;
    st.cooldownLeft = cd;
    st.statusText = '⏳ Quá tốc độ — Tự chờ nguội còn ' + cd + 's (nhịp ' + st.adaptiveFactor + 'x), sẽ tự chạy tiếp ' + targetHint + '...';
    __tttRefreshCleanupModalProgress();
    await __tttSleepInterruptible(1000);
  }
  st.cooldownLeft = 0;
}

// Chế độ kiểm tra mở khóa an toàn 1-click: Chỉ thử đúng 1 bài hợp lệ (tôn trọng bộ lọc DB nếu đang bật) + đối chiếu máy chủ để kiểm tra TikTok đã gỡ khóa ghi chưa
window.__tttRunUnlockProbe = async function(){
  var st = window.__tttCleanupState;
  if(st.running) return;

  var dlSet = __tttGetDownloadedSetForCleanup(st.target);
  if(st.onlyDownloaded && dlSet.size === 0){
    st.statusText = '⚠️ Đang chọn "Tùy chọn lọc DB" nhưng chưa nạp thư mục kho! Hãy bấm "📂 Chọn kho D:\\dlvideott" trước khi thử 1 bài (hoặc chuyển sang Hủy tất cả).';
    __tttCleanupLog('⚠️ Kiểm tra 1 bài cần nạp thư mục DB khi đang bật chế độ Lọc DB.');
    __tttRenderCleanupModal();
    return;
  }

  st.running = true;
  st.probeMode = true;
  st.paused = false;
  st.stopRequested = false;
  st.userStopRequested = false;
  st.confirmStep = false;
  st.scanned = 0;
  st.removed = 0;
  st.skippedNotInDb = 0;
  st.failed = 0;
  st.cooldownLeft = 0;
  st.haltedByError = false;

  window.__tttSyncKeepAlive();
  __renderMiniBadge();

  var labelTarget = st.target === 'bookmarked' ? 'Favorites (Đã lưu)' : 'Likes (Đã tim)';
  st.statusText = '🔍 Đang kiểm tra mở khóa ' + labelTarget + ' (chỉ thử tối đa 1 bài sống, không chạy hàng loạt)...';
  __tttRenderCleanupModal();
  __tttCleanupLog('🔍 Bắt đầu Kiểm tra mở khóa (Thử 1 bài) cho ' + labelTarget + ' | Chế độ: ' + (st.onlyDownloaded ? ('Chỉ bài trong DB (' + dlSet.size + ' ID)') : 'Tất cả'));

  var cursor = '0';
  var visited = new Set();
  var maxProbePages = 15;
  var deadSkippedInProbe = 0;
  var finishedProbe = false;

  try {
    await __tttGetTikTokNativeHttp();
    for(var pIdx = 0; pIdx < maxProbePages && !st.stopRequested && !finishedProbe; pIdx++){
      if(__tttDetectCaptchaOnPage()){
        st.haltedByError = true;
        st.statusText = '🛡️ Phát hiện khung xác minh Captcha trên trang TikTok! Hãy giải Captcha trước rồi bấm Kiểm tra lại.';
        __tttCleanupLog('🛡️ Dừng kiểm tra 1 bài do đang có khung Captcha trên trang.');
        break;
      }

      var page = await __tttFetchTikTokListPage(st.target, cursor);
      if(st.stopRequested) break;
      if(page.authExpired){
        st.haltedByError = true;
        st.statusText = '⚠️ Phiên đăng nhập TikTok đã hết hạn hoặc bị đăng xuất (mã ' + page.code + '). Hãy tải lại trang và đăng nhập lại nick TikTok!';
        __tttCleanupLog('🛑 Phiên đăng nhập hết hạn khi tải danh sách kiểm tra (mã ' + page.code + ').');
        break;
      }
      if(page.captcha){
        st.haltedByError = true;
        st.statusText = '🛡️ TikTok yêu cầu xác minh Captcha khi tải danh sách (mã ' + page.code + '). Hãy giải Captcha rồi thử lại!';
        __tttCleanupLog('🛡️ Gặp Captcha khi tải danh sách kiểm tra (mã ' + page.code + ').');
        break;
      }
      if(page.rateLimited){
        st.haltedByError = true;
        st.statusText = '⏳ Máy chủ TikTok đang giới hạn tốc độ tải danh sách (mã ' + page.code + '). Hãy chờ vài phút rồi kiểm tra lại.';
        __tttCleanupLog('⏳ Giới hạn tốc độ khi tải danh sách kiểm tra (mã ' + page.code + ').');
        break;
      }
      if(page.error){
        st.haltedByError = true;
        st.statusText = '❌ Không tải được danh sách kiểm tra từ TikTok: ' + page.error + ' (Hãy bấm F5 tải lại trang TikTok rồi thử lại).';
        __tttCleanupLog('❌ Lỗi tải danh sách kiểm tra: ' + page.error);
        break;
      }

      var fresh = page.items.filter(function(it){ return it && it.id && !visited.has(String(it.id)); });
      if(fresh.length === 0){
        if(pIdx === 0 && st.scanned === 0){
          st.statusText = '✅ Danh sách ' + labelTarget + ' trên máy chủ hiện đã trống (0 bài)!';
          __tttCleanupLog('ℹ️ Danh sách ' + labelTarget + ' hiện không còn bài nào.');
        } else {
          st.statusText = 'ℹ️ Đã quét ' + st.scanned + ' bài đầu tiên nhưng không tìm thấy bài nào khớp điều kiện lọc DB để thử.';
          __tttCleanupLog('ℹ️ Không tìm thấy bài khớp DB trong ' + st.scanned + ' bài đã quét.');
        }
        break;
      }

      for(var i = 0; i < fresh.length && !st.stopRequested; i++){
        var it = fresh[i];
        var vidId = String(it.id);
        var authorName = (it.author && (it.author.uniqueId || it.author.unique_id || it.author.nickname)) || 'tiktok';
        visited.add(vidId);
        st.scanned++;

        if(st.onlyDownloaded && !dlSet.has(vidId)){
          st.skippedNotInDb++;
          __tttRefreshCleanupModalProgress();
          continue;
        }

        st.statusText = '🔍 Đang gửi thử lệnh hủy 1 bài: ' + vidId + ' (@' + authorName + ')...';
        __tttRefreshCleanupModalProgress();

        var res = await __tttApiUnmarkItem(it, st.target);
        if(st.stopRequested){
          st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
          finishedProbe = true;
          break;
        }
        if(res.authExpired){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⚠️ ' + res.reason;
          __tttCleanupLog('🛑 ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.ticketGuardFailed){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⚠️ Phiên đăng nhập TikTok bị lệch khóa bảo mật thao tác (tt-ticket-guard=' + res.tgCode + '). Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần, sau đó kiểm tra lại!';
          __tttCleanupLog('🛑 Kiểm tra 1 bài phát hiện lỗi khóa phiên: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.captcha){
          st.haltedByError = true;
          st.statusText = '🛡️ ' + res.reason + ' — Hãy giải Captcha trên trang TikTok rồi bấm Kiểm tra lại!';
          __tttCleanupLog('🛡️ Kiểm tra 1 bài gặp Captcha: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.rateLimited){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⏳ Tài khoản vẫn đang bị giới hạn tần suất trực tiếp (' + (res.reason || ('mã ' + res.code)) + '). Hãy nghỉ thêm rồi kiểm tra lại!';
          __tttCleanupLog('⏳ Kiểm tra 1 bài gặp giới hạn tốc độ: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(res.silentReject){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '🧊 Máy chủ TikTok vẫn đang từ chối ngầm thao tác Bỏ tim trên Web (status_code=0 nhưng is_digg=0). Hãy nghỉ 24–72h rồi kiểm tra lại!';
          __tttCleanupLog('🛑 Kiểm tra 1 bài bị từ chối ngầm Likes: ' + res.reason);
          finishedProbe = true;
          break;
        }
        if(!res.ok){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '❌ Thử hủy bài ' + vidId + ' thất bại: ' + (res.reason || 'unknown');
          __tttCleanupLog('❌ Kiểm tra 1 bài thất bại trên ' + vidId + ': ' + (res.reason || 'unknown'));
          finishedProbe = true;
          break;
        }

        if(res.alreadyGone){
          st.removed++;
          deadSkippedInProbe++;
          __tttCleanupLog('🗑️ Bài ' + vidId + ' đã bị xóa gốc trên TikTok (mã ' + (res.code || 'GONE') + ') -> Chuyển sang kiểm tra bài đang sống kế tiếp...');
          __tttRefreshCleanupModalProgress();
          if(deadSkippedInProbe >= 3){
            st.statusText = 'ℹ️ Đã dọn ' + deadSkippedInProbe + ' link video đã bị xóa sẵn trên TikTok. Bấm "🔍 Kiểm tra mở khóa (Thử 1 bài)" thêm 1 lần để kiểm tra tiếp bài đang sống.';
            finishedProbe = true;
            break;
          }
          continue;
        }

        // Đối chiếu máy chủ ngay cho bài sống duy nhất này
        st.statusText = '🔍 Đang đối chiếu máy chủ xem video ' + vidId + ' đã biến mất thật khỏi danh sách chưa...';
        __tttRefreshCleanupModalProgress();
        var vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, true);
        if(vCheck.aborted){
          st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
          finishedProbe = true;
          break;
        }
        if(vCheck.verifyUnavailable){
          st.failed++;
          st.haltedByError = true;
          st.statusText = '⚠️ Đã gửi lệnh hủy 1 bài (' + vidId + ') nhưng chưa tải lại được danh sách đối chiếu (' + vCheck.reason + '). Hãy bấm F5 tải lại trang TikTok để kiểm tra.';
          __tttCleanupLog('⚠️ Chưa xác minh được kết quả kiểm tra 1 bài: ' + vCheck.reason);
          finishedProbe = true;
          break;
        }
        if(!vCheck.verified){
          st.failed++;
          st.haltedByError = true;
          var diag = __tttBuildUnverifiedDiagnosis(st.target, vidId, res, vCheck, 1);
          st.statusText = diag.statusText;
          for(var dIdx = 0; dIdx < diag.logs.length; dIdx++){
            __tttCleanupLog(diag.logs[dIdx]);
          }
          finishedProbe = true;
          break;
        }

        st.removed++;
        st.statusText = '🟢 ĐÃ MỞ KHÓA THÀNH CÔNG! Đã thử hủy & xác minh video ' + vidId + ' (@' + authorName + ') biến mất thật khỏi máy chủ TikTok. Bạn có thể bắt đầu dọn (khuyên chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm" để bảo vệ tài khoản)!';
        __tttCleanupLog('🟢 KIỂM TRA MỞ KHÓA THÀNH CÔNG [' + (vCheck.source || 'server') + ']: Video ' + vidId + ' (@' + authorName + ') đã xóa thật 100%!');
        finishedProbe = true;
        break;
      }

      if(finishedProbe || st.stopRequested) break;
      if(page.hasMore && page.nextCursor && page.nextCursor !== cursor){
        cursor = page.nextCursor;
        await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(700, 1200));
      } else {
        st.statusText = 'ℹ️ Đã quét hết ' + st.scanned + ' bài nhưng không có bài nào nằm trong DB đã tải để thử hủy.';
        break;
      }
    }
    if(!finishedProbe && !st.haltedByError && !st.stopRequested && !st.statusText.startsWith('✅') && !st.statusText.startsWith('ℹ️') && !st.statusText.startsWith('🟢')){
      st.statusText = 'ℹ️ Đã quét ' + st.scanned + ' bài trên ' + maxProbePages + ' trang đầu nhưng chưa gặp bài khớp DB đã tải.';
    }
  } catch(err){
    st.haltedByError = true;
    st.statusText = '❌ Lỗi khi kiểm tra 1 bài: ' + String(err && err.message || err);
    __tttCleanupLog('❌ Ngoại lệ kiểm tra 1 bài: ' + String(err && err.message || err));
  } finally {
    var probeStoppedByUser = !!(st.stopRequested || st.userStopRequested);
    st.running = false;
    st.probeMode = false;
    st.paused = false;
    st.cooldownLeft = 0;
    window.__tttSyncKeepAlive();
    __tttNotifyCleanupStateChange();
    st.stopRequested = false;
    st.userStopRequested = false;
    if(probeStoppedByUser && !finishedProbe && !st.haltedByError){
      st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
    }
    __renderMiniBadge();
    __tttRenderCleanupModal();
  }
};

window.__tttRunCleanupJob = async function(){
  var st = window.__tttCleanupState;
  if(st.running) return;

  var dlSet = __tttGetDownloadedSetForCleanup(st.target);
  if(st.onlyDownloaded && dlSet.size === 0){
    __tttCleanupLog('⚠️ Chưa có dữ liệu DB đã tải! Hãy bấm "Chọn thư mục kho (D:\\dlvideott)" hoặc mở khóa "Hủy tất cả".');
    st.statusText = '⚠️ Cần chọn thư mục DB trước khi chạy (hoặc chuyển sang Hủy tất cả)';
    __tttRenderCleanupModal();
    return;
  }

  st.running = true;
  st.probeMode = false;
  st.paused = false;
  st.stopRequested = false;
  st.userStopRequested = false;
  st.confirmStep = false;
  st.scanned = 0;
  st.removed = 0;
  st.skippedNotInDb = 0;
  st.failed = 0;
  st.cooldownLeft = 0;
  st.adaptiveFactor = 1.0;
  st.consecutiveRateLimits = 0;
  st.consecutiveOk = 0;
  st.cooldownCount = 0;
  st.haltedByError = false;

  window.__tttSyncKeepAlive();
  __renderMiniBadge();

  var prof = __TTT_SPEED_PROFILES[st.speedProfile] || __TTT_SPEED_PROFILES.adaptive;
  var labelTarget = st.target === 'bookmarked' ? 'Favorites (Đã lưu)' : 'Likes (Đã tim)';
  st.statusText = 'Đang khởi tạo bộ ký bảo mật TikTok Web & quét ' + labelTarget + '...';
  __tttRenderCleanupModal();
  __tttCleanupLog('🚀 Bắt đầu dọn ' + labelTarget + ' | Chế độ: ' + (st.onlyDownloaded ? ('Chỉ bài đã tải (' + dlSet.size + ' ID trong DB)') : 'TẤT CẢ') + ' | Nhịp: ' + prof.label + ' | Kiểm chứng xóa thật (1, 5, mỗi 10 bài): BẬT');

  var readyNative = await __tttGetTikTokNativeHttp();
  if(readyNative){
    __tttCleanupLog('🔐 Đã kết nối bộ ký gốc TikTok Web (SecureSDK tt-ticket-guard + Cthulhu + SecSDK)');
  }

  var visitedIds = new Set();
  var cursor = '0';
  var removedInCurrentSweep = 0;
  var liveApiRemovedCount = 0;
  var consecutiveSilentRejects = 0;
  var consecutiveActionFailures = 0;

  try {
    while(!st.stopRequested){
      if(st.paused && !st.stopRequested){
        st.statusText = '⏸️ Đang tạm dừng (Bấm Tiếp tục để chạy tiếp)';
        __tttRefreshCleanupModalProgress();
        await __tttWaitCleanupUnpaused();
      }
      if(st.stopRequested) break;

      if(__tttDetectCaptchaOnPage()){
        st.paused = true;
        st.statusText = '🛡️ Phát hiện Captcha! Hãy giải Captcha rồi bấm Tiếp tục.';
        __tttCleanupLog('🛡️ Tạm dừng tự động do phát hiện khung Captcha trên TikTok.');
        __tttRenderCleanupModal();
        continue;
      }

      st.statusText = 'Đang tải trang danh sách ' + labelTarget + ' (cursor=' + cursor + ')...';
      __tttRefreshCleanupModalProgress();
      var page = await __tttFetchTikTokListPage(st.target, cursor);

      if(page.authExpired){
        st.haltedByError = true;
        st.stopRequested = true;
        st.statusText = '⚠️ Phiên đăng nhập TikTok đã hết hạn hoặc bị đăng xuất bảo vệ (mã ' + page.code + '). Hãy tải lại trang, đăng nhập lại nick TikTok rồi chạy lại!';
        __tttCleanupLog('🛑 DỪNG BẢO VỆ: Phiên đăng nhập hết hạn khi tải danh sách (mã ' + page.code + ').');
        break;
      }
      if(page.rateLimited){
        await __tttHandleRateLimitCooldown('TikTok giới hạn tốc độ khi tải danh sách (mã ' + page.code + ')', 'trang cursor=' + cursor);
        continue;
      }
      if(page.captcha){
        st.paused = true;
        st.statusText = '🛡️ TikTok yêu cầu xác minh Captcha — Hãy giải Captcha rồi bấm Tiếp tục!';
        __tttCleanupLog('🛡️ Gặp Captcha khi lấy danh sách (mã ' + (page.code || 10000) + ') -> Tự động tạm dừng bảo vệ nick.');
        __tttRenderCleanupModal();
        continue;
      }
      if(page.error){
        st.haltedByError = true;
        __tttCleanupLog('❌ Lỗi lấy danh sách: ' + page.error);
        st.statusText = '❌ Lỗi lấy danh sách từ TikTok: ' + page.error + ' (Hãy tải lại trang TikTok rồi thử lại)';
        break;
      }

      var freshItems = page.items.filter(function(it){ return it && it.id && !visitedIds.has(String(it.id)); });
      if(freshItems.length === 0){
        if(page.hasMore && page.nextCursor && page.nextCursor !== cursor){
          cursor = page.nextCursor;
          await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(1100, 2000));
          continue;
        }
        // Nếu vừa xóa nhiều mục trong lượt quét này, quét kiểm tra lại từ cursor='0' thêm 1 vòng sạch để không sót bài nào ở biên trang
        if(removedInCurrentSweep > 0 && cursor !== '0'){
          removedInCurrentSweep = 0;
          cursor = '0';
          await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(1400, 2400));
          continue;
        }
        break;
      }

      var removedOnThisPage = 0;
      var keptOnThisPage = 0;

      for(var i = 0; i < freshItems.length; i++){
        if(st.stopRequested) break;
        if(st.paused && !st.stopRequested){
          st.statusText = '⏸️ Đang tạm dừng';
          __tttRefreshCleanupModalProgress();
          await __tttWaitCleanupUnpaused();
        }
        if(st.stopRequested) break;

        var it = freshItems[i];
        var vidId = String(it.id);
        var authorName = (it.author && (it.author.uniqueId || it.author.unique_id || it.author.nickname)) || 'tiktok';
        visitedIds.add(vidId);
        st.scanned++;

        if(st.onlyDownloaded && !dlSet.has(vidId)){
          st.skippedNotInDb++;
          keptOnThisPage++;
          st.statusText = 'Giữ lại (chưa tải về máy): ' + vidId + ' (@' + authorName + ')';
          __tttRefreshCleanupModalProgress();
          continue;
        }

        st.statusText = 'Đang hủy #' + (st.removed + 1) + ': ' + vidId + ' (@' + authorName + ') [Nhịp ' + st.adaptiveFactor + 'x]...';
        __tttRefreshCleanupModalProgress();

        var res = await __tttApiUnmarkItem(it, st.target);
        if(st.stopRequested){
          st.statusText = '⏹️ Đã hủy lượt kiểm tra 1 bài theo yêu cầu.';
          finishedProbe = true;
          break;
        }
        if(res.authExpired){
          st.failed++;
          st.haltedByError = true;
          st.stopRequested = true;
          st.statusText = '⚠️ ' + res.reason;
          __tttCleanupLog('🛑 DỪNG BẢO VỆ: ' + res.reason);
          __tttRefreshCleanupModalProgress();
          break;
        }
        if(res.ticketGuardFailed){
          st.failed++;
          st.haltedByError = true;
          st.stopRequested = true;
          st.statusText = '⚠️ Phiên đăng nhập TikTok thiếu/lệch khóa bảo mật thao tác (tt-ticket-guard=' + res.tgCode + '). Hãy bấm Đăng xuất (Log out) rồi Đăng nhập lại nick TikTok trên trình duyệt này 1 lần, sau đó chạy lại là xóa thật 100%!';
          __tttCleanupLog('🛑 DỪNG BẢO VỆ: ' + res.reason);
          __tttRefreshCleanupModalProgress();
          break;
        }

        // TUYỆT ĐỐI KHÔNG click mù DOM khi nativeHttp đang hoạt động (tránh tự bật lại Bookmark/Tim hoặc che giấu lỗi từ chối của API!)
        var nativeActive = !!(readyNative || window.__tttNativeWpHttp || res.usedNativeHttp);
        if(!nativeActive && !res.ok && !res.captcha && !res.rateLimited && !res.silentReject){
          var uiRes = await __tttUiFallbackUnmarkItem(vidId, st.target);
          if(uiRes.ok) res = uiRes;
        }

        if(res.rateLimited){
          await __tttHandleRateLimitCooldown(res.reason || 'TikTok báo quá tốc độ', 'video ' + vidId);
          visitedIds.delete(vidId);
          st.scanned = Math.max(0, st.scanned - 1);
          i--;
          continue;
        }

        if(res.captcha){
          visitedIds.delete(vidId);
          st.scanned = Math.max(0, st.scanned - 1);
          st.paused = true;
          st.statusText = '🛡️ ' + res.reason + ' — Đã tự tạm dừng chờ giải Captcha! Hãy giải Captcha rồi bấm Tiếp tục chạy.';
          __tttCleanupLog('🛡️ ' + res.reason + ' -> Đã tạm dừng tại video ' + vidId);
          __tttRenderCleanupModal();
          await __tttWaitCleanupUnpaused();
          if(st.stopRequested) break;
          i--;
          continue;
        }

        if(res.silentReject){
          consecutiveSilentRejects++;
          st.failed++;
          keptOnThisPage++;
          __tttCleanupLog('🛑 Máy chủ từ chối ngầm Bỏ tim ' + vidId + ' (@' + authorName + '): ' + res.reason);
          if(st.removed === 0 || consecutiveSilentRejects >= 2){
            st.haltedByError = true;
            st.stopRequested = true;
            st.statusText = '🧊 Máy chủ TikTok đang TẠM KHÓA NGẦM thao tác Bỏ tim (Likes) trên Web của nick này (API trả status_code=0 nhưng is_digg=0 — từ chối ghi DB). Hãy tạm nghỉ 24–72h rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" và chọn nhịp "🐢 Chậm Bền Bỉ Qua Đêm".';
            __tttRefreshCleanupModalProgress();
            break;
          }
          __tttRefreshCleanupModalProgress();
          continue;
        }

        if(res.ok){
          consecutiveSilentRejects = 0;
          consecutiveActionFailures = 0;
          // Kiểm chứng chéo thực tế với máy chủ tại bài #1, #5 và mỗi 10 bài (1, 5, 10, 20, 30...) để dừng sớm nếu TikTok kích hoạt khóa ngầm giữa chừng!
          if(!res.alreadyGone){
            liveApiRemovedCount++;
            if(__tttShouldVerifyRemovalAt(liveApiRemovedCount)){
              st.statusText = '🔍 Đang đối chiếu máy chủ xác nhận video ' + vidId + ' (mốc #' + liveApiRemovedCount + ') đã xóa thật...';
              __tttRefreshCleanupModalProgress();
              var vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, liveApiRemovedCount === 1);
              var verifyRateRetried = false;
              while(!st.stopRequested && vCheck && vCheck.verifyUnavailable && (vCheck.captcha || (vCheck.rateLimited && !verifyRateRetried))){
                if(vCheck.captcha){
                  st.paused = true;
                  st.statusText = '🛡️ TikTok yêu cầu xác minh Captcha khi đối chiếu danh sách — Hãy giải Captcha rồi bấm Tiếp tục chạy!';
                  __tttCleanupLog('🛡️ Tạm dừng chờ giải Captcha khi đối chiếu video ' + vidId);
                  __tttRenderCleanupModal();
                  await __tttWaitCleanupUnpaused();
                  if(st.stopRequested) break;
                  st.statusText = '🔍 Đang đối chiếu lại máy chủ xác nhận video ' + vidId + ' (mốc #' + liveApiRemovedCount + ') sau khi giải Captcha...';
                  __tttRefreshCleanupModalProgress();
                  vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, liveApiRemovedCount === 1);
                } else {
                  verifyRateRetried = true;
                  await __tttHandleRateLimitCooldown('Giới hạn tốc độ khi đối chiếu máy chủ', 'xác minh video ' + vidId);
                  if(st.stopRequested) break;
                  vCheck = await __tttVerifyRemovedOnServer(st.target, vidId, cursor, liveApiRemovedCount === 1);
                }
              }
              if(st.stopRequested || (vCheck && vCheck.aborted)){
                break;
              }
              if(vCheck.verifyUnavailable){
                st.failed++;
                st.haltedByError = true;
                st.stopRequested = true;
                st.statusText = vCheck.authExpired
                  ? '⚠️ Phiên đăng nhập TikTok đã hết hạn khi đối chiếu máy chủ. Hãy tải lại trang, đăng nhập lại rồi thử lại!'
                  : ('⚠️ Đã dừng bảo vệ tại mốc #' + liveApiRemovedCount + ': ' + vCheck.reason + '. Hãy bấm F5 tải lại trang TikTok rồi dùng nút "🔍 Kiểm tra mở khóa (Thử 1 bài)" để kiểm tra an toàn (không cộng đếm ảo)!');
                __tttCleanupLog('🛑 DỪNG BẢO VỆ (không xác minh được danh sách): ' + vCheck.reason);
                __tttRefreshCleanupModalProgress();
                break;
              }
              if(!vCheck.verified){
                st.failed++;
                st.haltedByError = true;
                st.stopRequested = true;
                var diagInfo = __tttBuildUnverifiedDiagnosis(st.target, vidId, res, vCheck, liveApiRemovedCount);
                st.statusText = diagInfo.statusText;
                for(var dlIdx = 0; dlIdx < diagInfo.logs.length; dlIdx++){
                  __tttCleanupLog(diagInfo.logs[dlIdx]);
                }
                __tttRefreshCleanupModalProgress();
                break;
              }
              __tttCleanupLog('✔️ Đã xác minh máy chủ (mốc #' + liveApiRemovedCount + '): video ' + vidId + ' đã biến mất thật khỏi danh sách!');
            }
          }

          st.removed++;
          removedInCurrentSweep++;
          removedOnThisPage++;
          st.consecutiveOk = (st.consecutiveOk || 0) + 1;
          if(st.consecutiveOk >= 5){
            st.consecutiveRateLimits = 0;
          }
          if(st.consecutiveOk >= 25 && st.adaptiveFactor > 1.0){
            st.adaptiveFactor = Math.max(1.0, Number((st.adaptiveFactor * 0.9).toFixed(2)));
            st.consecutiveOk = 0;
          }
          __tttCleanupLog((res.alreadyGone ? '🗑️ Đã xóa sẵn trên TikTok [' : '✅ Đã hủy [') + res.method + '] ' + vidId + ' (@' + authorName + ')');
          __renderMiniBadge();
        } else {
          consecutiveActionFailures++;
          st.failed++;
          keptOnThisPage++;
          __tttCleanupLog('❌ Không hủy được ' + vidId + ' (@' + authorName + '): ' + (res.reason || 'unknown'));
          if(consecutiveActionFailures >= 5){
            st.haltedByError = true;
            st.stopRequested = true;
            st.statusText = '🛑 Đã dừng bảo vệ tài khoản sau ' + consecutiveActionFailures + ' lỗi liên tiếp (' + (res.reason || 'unknown') + '). Hãy kiểm tra mạng hoặc bấm F5 tải lại trang TikTok rồi thử lại!';
            __tttCleanupLog('🛑 DỪNG BẢO VỆ: Gặp ' + consecutiveActionFailures + ' lỗi hủy liên tiếp (' + (res.reason || 'unknown') + ').');
            __tttRefreshCleanupModalProgress();
            break;
          }
        }
        __tttRefreshCleanupModalProgress();

        if(st.batchLimit > 0 && st.removed >= st.batchLimit){
          st.statusText = '🎉 Đã đạt giới hạn đợt (' + st.removed + '/' + st.batchLimit + ' bài)!';
          __tttCleanupLog('🎉 Hoàn thành đúng giới hạn đợt: ' + st.removed + ' bài.');
          st.stopRequested = true;
          break;
        }

        var curProf = __TTT_SPEED_PROFILES[st.speedProfile] || __TTT_SPEED_PROFILES.adaptive;
        if(st.removed > 0 && st.removed % curProf.breakEvery === 0 && !st.stopRequested){
          var brkSec = Math.round(curProf.breakSec * (st.adaptiveFactor || 1.0));
          for(var cd = brkSec; cd > 0; cd--){
            if(st.stopRequested) break;
            if(st.paused) await __tttWaitCleanupUnpaused();
            if(st.stopRequested) break;
            st.cooldownLeft = cd;
            st.statusText = '☕ Nghỉ bảo vệ nick sau ' + curProf.breakEvery + ' bài... còn ' + cd + 's';
            __tttRefreshCleanupModalProgress();
            await __tttSleepInterruptible(1000);
          }
          st.cooldownLeft = 0;
        } else {
          var baseDelay = curProf.minMs + Math.floor(Math.random() * (curProf.maxMs - curProf.minMs + 1));
          var actualDelay = Math.round(baseDelay * (st.adaptiveFactor || 1.0));
          if(res.alreadyGone) actualDelay = Math.min(actualDelay, 800);
          if(typeof window.__tttCleanupMinDelayOverrideMs === 'number' && window.__tttCleanupMinDelayOverrideMs >= 0){
            actualDelay = window.__tttCleanupMinDelayOverrideMs;
          }
          await __tttSleepInterruptible(actualDelay);
        }
      }

      if(st.stopRequested) break;
      var pageDelay = __tttComputeJitteredPageDelayMs(1100, 2100);
      // Khi toàn bộ bài trên trang đầu (cursor='0') đã bị xóa hết, các bài kế tiếp tự dồn lên cursor='0' -> giữ nguyên cursor='0' để không nhảy cóc bỏ sót bài!
      if(cursor === '0' && removedOnThisPage > 0 && keptOnThisPage === 0){
        cursor = '0';
        await __tttSleepInterruptible(pageDelay);
      } else if(page.hasMore && page.nextCursor){
        var numNext = Number(page.nextCursor);
        if(!isNaN(numNext) && numNext > 0 && numNext < 100000000 && removedOnThisPage > 0){
          cursor = String(Math.max(0, numNext - removedOnThisPage));
        } else {
          cursor = page.nextCursor;
        }
        await __tttSleepInterruptible(pageDelay);
      } else if(removedInCurrentSweep > 0 && cursor !== '0'){
        removedInCurrentSweep = 0;
        cursor = '0';
        await __tttSleepInterruptible(__tttComputeJitteredPageDelayMs(1400, 2400));
      } else {
        break;
      }
    }
  } catch(err){
    st.haltedByError = true;
    __tttCleanupLog('❌ Lỗi ngoại lệ: ' + String(err && err.message || err));
    st.statusText = 'Dừng do lỗi: ' + String(err && err.message || err);
  } finally {
    var batchStoppedByUser = !!st.userStopRequested;
    st.running = false;
    st.probeMode = false;
    st.paused = false;
    st.cooldownLeft = 0;
    window.__tttSyncKeepAlive();
    __tttNotifyCleanupStateChange();
    st.stopRequested = false;
    st.userStopRequested = false;
    __renderMiniBadge();
    if(
      !st.haltedByError
      && !st.statusText.startsWith('🎉')
      && !st.statusText.startsWith('Dừng do lỗi')
      && !st.statusText.startsWith('❌')
      && !st.statusText.startsWith('🛑')
      && !st.statusText.startsWith('⚠️')
      && !st.statusText.startsWith('🧊')
      && !st.statusText.startsWith('🛡️')
    ){
      if(batchStoppedByUser){
        st.statusText = '⏹️ Đã dừng theo yêu cầu! Đã hủy thật: ' + st.removed + ' | Giữ lại: ' + st.skippedNotInDb + ' | Lỗi: ' + st.failed;
      } else {
        st.statusText = '✅ Hoàn tất! Đã hủy thật: ' + st.removed + ' | Giữ lại: ' + st.skippedNotInDb + ' | Lỗi: ' + st.failed + (st.cooldownCount > 0 ? (' | Tự vượt quá tốc độ: ' + st.cooldownCount + ' lần') : '');
      }
    }
    __tttCleanupLog('🏁 Kết thúc phiên dọn: Đã hủy thật=' + st.removed + ', Giữ lại=' + st.skippedNotInDb + ', Lỗi=' + st.failed + ', Lần tự chờ nguội=' + st.cooldownCount);
    __tttRenderCleanupModal();
  }
};

function __tttResolveStatusTextColor(txt){
  var s = String(txt || '');
  if(s.startsWith('❌') || s.startsWith('🛑') || s.startsWith('Dừng do lỗi')) return '#ff6b81';
  if(s.startsWith('🧊') || s.startsWith('⚠️') || s.startsWith('⏳') || s.startsWith('🛡️')) return '#ffa502';
  if(s.startsWith('🟢') || s.startsWith('✅') || s.startsWith('🎉')) return '#2ed573';
  return '#70a1ff';
}

function __tttRefreshCleanupModalProgress(){
  var stEl = document.getElementById('ttt-cl-status');
  if(stEl){
    stEl.textContent = window.__tttCleanupState.statusText;
    stEl.style.color = __tttResolveStatusTextColor(window.__tttCleanupState.statusText);
  }
  var numScan = document.getElementById('ttt-cl-scanned');
  if(numScan) numScan.textContent = String(window.__tttCleanupState.scanned);
  var numRem = document.getElementById('ttt-cl-removed');
  if(numRem) numRem.textContent = String(window.__tttCleanupState.removed);
  var numSkip = document.getElementById('ttt-cl-skipped');
  if(numSkip) numSkip.textContent = String(window.__tttCleanupState.skippedNotInDb);
  var numFail = document.getElementById('ttt-cl-failed');
  if(numFail) numFail.textContent = String(window.__tttCleanupState.failed);
  var kaBar = document.getElementById('ttt-cl-keepalive-bar');
  if(kaBar){
    var st = window.__tttCleanupState;
    kaBar.innerHTML = st.running
      ? ('🟢 <b>Chạy ngầm chống đóng băng tab: ĐANG BẬT</b> (Chuyển tab / thu nhỏ thoải mái) | Nhịp: <b>' + st.adaptiveFactor + 'x</b>' + (st.cooldownCount > 0 ? (' | Tự vượt quá tốc độ: <b>' + st.cooldownCount + '</b> lần') : ''))
      : '🛡️ Đã tích hợp chống ngủ đông tab, đối chiếu xóa thật (mốc 1, 5, mỗi 10 bài) & tự chờ nguội (2150 / 2210 / 429)';
  }
  var logBox = document.getElementById('ttt-cl-logs');
  if(logBox){
    logBox.textContent = window.__tttCleanupState.logs.join('\n') || 'Chưa có nhật ký hoạt động.';
  }
}

function __tttRenderCleanupModal(){
  var modal = document.getElementById('myfaveTTT-cleanup-modal');
  if(!modal){
    modal = document.createElement('div');
    modal.id = 'myfaveTTT-cleanup-modal';
    modal.style.cssText = 'position:fixed;top:12px;right:405px;z-index:2147483647;width:460px;max-width:calc(100vw - 30px);font-family:system-ui,-apple-system,sans-serif;color:#161823;';
    document.body.appendChild(modal);
  }
  if(window.innerWidth < 900){
    modal.style.right = '15px';
  } else {
    var asideEl = document.getElementById('myfaveTTT-container');
    modal.style.right = (asideEl && asideEl.offsetWidth > 100) ? '402px' : '20px';
  }
  modal.style.display = 'block';

  var st = window.__tttCleanupState;
  var dlSet = __tttGetDownloadedSetForCleanup(st.target);
  var targetLabel = st.target === 'bookmarked' ? '⭐ Favorites (Video đã lưu)' : '❤️ Likes (Video đã thả tim)';
  var dbSourceName = ( __tttGetRootDir() && __tttGetRootDir().name ) || st.localDb.folderName || '';
  var stColor = __tttResolveStatusTextColor(st.statusText);

  modal.innerHTML = '<div style="background:#1e1e2e;color:#f1f2f6;border:1px solid #ff6b81;border-radius:12px;padding:13px 14px;box-shadow:0 12px 38px rgba(0,0,0,0.55);max-height:calc(100vh - 24px);overflow-y:auto;box-sizing:border-box;">'
    + '<div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:8px;border-bottom:1px solid #33354d;margin-bottom:9px;">'
    + '<div style="font-weight:700;font-size:14px;color:#ff6b81;">🧹 DỌN FAVORITES / LIKES TRÊN NICK TIKTOK</div>'
    + '<button id="ttt-cl-close" style="border:none;background:none;color:#aaa;font-size:18px;cursor:pointer;padding:0 4px;">✕</button>'
    + '</div>'

    // Chọn danh mục: Favorites vs Likes
    + '<div style="display:flex;gap:8px;margin-bottom:8px;">'
    + '<button id="ttt-cl-tab-fav" ' + (st.running ? 'disabled' : '') + ' style="flex:1;padding:8px;border-radius:7px;border:1px solid ' + (st.target === 'bookmarked' ? '#f1c40f' : '#3d3d5c') + ';background:' + (st.target === 'bookmarked' ? '#3a3318' : '#2a2a3d') + ';color:#fff;font-weight:700;font-size:12px;cursor:pointer;">⭐ Hủy Favorites (Đã lưu)</button>'
    + '<button id="ttt-cl-tab-like" ' + (st.running ? 'disabled' : '') + ' style="flex:1;padding:8px;border-radius:7px;border:1px solid ' + (st.target === 'likes' ? '#ff4757' : '#3d3d5c') + ';background:' + (st.target === 'likes' ? '#3b1c24' : '#2a2a3d') + ';color:#fff;font-weight:700;font-size:12px;cursor:pointer;">❤️ Hủy Likes (Đã tim)</button>'
    + '</div>'

    // Khối chọn chế độ phạm vi (Mặc định: Dọn trắng TẤT CẢ 100%)
    + '<div style="background:#26263a;border:1px solid #39395a;border-radius:8px;padding:10px;margin-bottom:9px;font-size:12px;">'
    + '<label style="display:flex;align-items:center;gap:7px;cursor:pointer;margin-bottom:6px;">'
    + '<input type="radio" name="ttt-cl-scope" id="ttt-cl-scope-all" ' + (!st.onlyDownloaded ? 'checked' : '') + ' ' + (st.running ? 'disabled' : '') + ' />'
    + '<span style="color:#ff9f43;">🔥 <b>Mặc định: Hủy sạch TẤT CẢ 100% trên TikTok</b> (Không cần chọn DB)</span>'
    + '</label>'
    + '<label style="display:flex;align-items:center;gap:7px;cursor:pointer;margin-bottom:6px;">'
    + '<input type="radio" name="ttt-cl-scope" id="ttt-cl-scope-safe" ' + (st.onlyDownloaded ? 'checked' : '') + ' ' + (st.running ? 'disabled' : '') + ' />'
    + '<span>🔒 <b>Tùy chọn lọc DB:</b> Chỉ hủy bài ĐÃ TẢI trong DB máy tính (' + dlSet.size.toLocaleString() + ' ID)</span>'
    + '</label>'
    + (st.onlyDownloaded
        ? ('<div style="display:flex;justify-content:space-between;align-items:center;margin-top:4px;padding-top:6px;border-top:1px dashed #3d3d5c;">'
           + '<span>📦 Đã nạp: <b style="color:#2ed573;">' + dlSet.size.toLocaleString() + '</b> ID ' + (dbSourceName ? ('(' + __esc(dbSourceName) + ')') : '(chưa kết nối)') + '</span>'
           + '<button id="ttt-cl-pick-db" ' + (st.running ? 'disabled' : '') + ' style="padding:4px 8px;background:#0984e3;color:#fff;border:none;border-radius:5px;font-size:11px;font-weight:600;cursor:pointer;">📂 Chọn kho D:\\dlvideott</button>'
           + '</div>')
        : '')
    + '<div style="font-size:10.5px;color:#a4b0be;margin-top:5px;">💡 Dữ liệu video & lịch sử DB trên ổ cứng máy tính luôn được giữ nguyên 100%.</div>'
    + '</div>'

    // Chọn giới hạn mỗi đợt (Mặc định: TẤT CẢ KHÔNG GIỚI HẠN)
    + '<div style="display:flex;align-items:center;justify-content:space-between;background:#26263a;border-radius:8px;padding:7px 10px;margin-bottom:7px;font-size:12px;">'
    + '<span>♾️ Số lượng hủy:</span>'
    + '<select id="ttt-cl-limit" ' + (st.running ? 'disabled' : '') + ' style="background:#161622;color:#2ed573;font-weight:600;border:1px solid #555;border-radius:5px;padding:4px 8px;font-size:11.5px;">'
    + '<option value="0" ' + (st.batchLimit === 0 ? 'selected' : '') + '>Tất cả — Không giới hạn (Hủy hết sạch một mạch)</option>'
    + '<option value="500" ' + (st.batchLimit === 500 ? 'selected' : '') + '>500 bài</option>'
    + '<option value="1000" ' + (st.batchLimit === 1000 ? 'selected' : '') + '>1.000 bài</option>'
    + '</select>'
    + '</div>'

    // Chọn nhịp tốc độ chống giới hạn tần suất (Mặc định: Chuẩn Thích Ứng)
    + '<div style="display:flex;align-items:center;justify-content:space-between;background:#26263a;border-radius:8px;padding:7px 10px;margin-bottom:8px;font-size:12px;gap:8px;">'
    + '<span style="white-space:nowrap;">⏱️ Nhịp tốc độ:</span>'
    + '<select id="ttt-cl-speed" ' + (st.running ? 'disabled' : '') + ' style="flex:1;background:#161622;color:#70a1ff;font-weight:600;border:1px solid #555;border-radius:5px;padding:4px 6px;font-size:11.5px;">'
    + '<option value="adaptive" ' + (st.speedProfile === 'adaptive' ? 'selected' : '') + '>' + __esc(__TTT_SPEED_PROFILES.adaptive.label) + '</option>'
    + '<option value="overnight" ' + (st.speedProfile === 'overnight' ? 'selected' : '') + '>' + __esc(__TTT_SPEED_PROFILES.overnight.label) + '</option>'
    + '<option value="fast" ' + (st.speedProfile === 'fast' ? 'selected' : '') + '>' + __esc(__TTT_SPEED_PROFILES.fast.label) + '</option>'
    + '</select>'
    + '</div>'

    // Thanh trạng thái Chạy ngầm & Chống quá tốc độ
    + '<div id="ttt-cl-keepalive-bar" style="background:' + (st.running ? '#143026' : '#1f2438') + ';border:1px solid ' + (st.running ? '#2ed573' : '#3742fa') + ';color:' + (st.running ? '#7bed9f' : '#a4b0be') + ';border-radius:7px;padding:6px 9px;margin-bottom:9px;font-size:11px;line-height:1.4;">'
    + (st.running
        ? ('🟢 <b>Chạy ngầm chống đóng băng tab: ĐANG BẬT</b> (Chuyển tab / thu nhỏ thoải mái) | Nhịp: <b>' + st.adaptiveFactor + 'x</b>' + (st.cooldownCount > 0 ? (' | Tự vượt quá tốc độ: <b>' + st.cooldownCount + '</b> lần') : ''))
        : '🛡️ Đã tích hợp chống ngủ đông tab, đối chiếu xóa thật (mốc 1, 5, mỗi 10 bài) & tự chờ nguội (2150 / 2210 / 429)')
    + '</div>'

    // Bảng thống kê tiến độ trực tiếp (hiển thị trọn vẹn nhiều dòng, không cắt cụt ellipsis!)
    + '<div style="background:#151521;border:1px solid #2f3542;border-radius:8px;padding:9px 10px;margin-bottom:9px;">'
    + '<div id="ttt-cl-status" style="font-size:12px;font-weight:600;color:' + stColor + ';margin-bottom:8px;white-space:normal;word-break:break-word;line-height:1.45;max-height:118px;overflow-y:auto;">' + __esc(st.statusText) + '</div>'
    + '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px;text-align:center;font-size:11px;">'
    + '<div style="background:#222236;padding:5px;border-radius:5px;">Đã quét<br><b id="ttt-cl-scanned" style="font-size:14px;color:#fff;">' + st.scanned + '</b></div>'
    + '<div style="background:#1b3326;padding:5px;border-radius:5px;">Đã hủy<br><b id="ttt-cl-removed" style="font-size:14px;color:#2ed573;">' + st.removed + '</b></div>'
    + '<div style="background:#2c2c44;padding:5px;border-radius:5px;">Giữ lại<br><b id="ttt-cl-skipped" style="font-size:14px;color:#ffa502;">' + st.skippedNotInDb + '</b></div>'
    + '<div style="background:#3a1c24;padding:5px;border-radius:5px;">Lỗi<br><b id="ttt-cl-failed" style="font-size:14px;color:#ff4757;">' + st.failed + '</b></div>'
    + '</div>'
    + '</div>'

    // Nhật ký chi tiết mở rộng dễ đọc
    + '<pre id="ttt-cl-logs" style="background:#11111b;color:#ced6e0;border:1px solid #2a2a3c;border-radius:6px;padding:8px;height:132px;overflow-y:auto;font-size:10.5px;line-height:1.42;word-break:break-word;margin:0 0 10px 0;white-space:pre-wrap;font-family:Consolas,monospace;">'
    + __esc(st.logs.join('\n') || 'Chưa có nhật ký hoạt động.')
    + '</pre>'

    // Khu vực nút hành động, Kiểm tra mở khóa 1 bài & Xác nhận 2 bước
    + (st.running
        ? (st.probeMode
            ? ('<div style="display:flex;gap:8px;">'
               + '<button id="ttt-cl-stop" style="flex:1;padding:9px;background:#ff4757;color:#fff;border:none;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;">⏹️ Hủy kiểm tra 1 bài</button>'
               + '</div>')
            : ('<div style="display:flex;gap:8px;">'
               + '<button id="ttt-cl-pause" style="flex:1;padding:9px;background:' + (st.paused ? '#2ed573' : '#ffa502') + ';color:#111;border:none;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;">' + (st.paused ? '▶️ Tiếp tục chạy' : '⏸️ Tạm dừng') + '</button>'
               + '<button id="ttt-cl-stop" style="flex:1;padding:9px;background:#ff4757;color:#fff;border:none;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;">⏹️ Dừng hẳn</button>'
               + '</div>'))
        : (st.confirmStep
            ? ('<div style="background:#3b1c24;border:1px solid #ff4757;border-radius:8px;padding:10px;">'
               + '<div style="font-size:12px;font-weight:700;color:#ff6b81;margin-bottom:6px;">⚠️ XÁC NHẬN LẦN 2 TRƯỚC KHI CHẠY:</div>'
               + '<div style="font-size:11.5px;margin-bottom:8px;line-height:1.45;">Bạn sắp gỡ <b>' + targetLabel + '</b> trên tài khoản TikTok '
               + (st.onlyDownloaded ? ('(chỉ các bài nằm trong <b>' + dlSet.size.toLocaleString() + '</b> ID đã tải)') : '(<b style="color:#ff4757;">TOÀN BỘ KỂ CẢ BÀI CHƯA TẢI!</b>)')
               + ', tối đa <b>' + (st.batchLimit || 'Tất cả') + '</b> bài.</div>'
               + '<div style="display:flex;gap:8px;">'
               + '<button id="ttt-cl-confirm-yes" style="flex:1;padding:8px;background:#ff4757;color:#fff;border:none;border-radius:6px;font-weight:700;font-size:12px;cursor:pointer;">✅ Đồng ý, Bắt đầu Hủy</button>'
               + '<button id="ttt-cl-confirm-no" style="padding:8px 14px;background:#57606f;color:#fff;border:none;border-radius:6px;font-weight:600;font-size:12px;cursor:pointer;">Quay lại</button>'
               + '</div></div>')
            : ('<div style="display:flex;flex-direction:column;gap:7px;">'
               + '<button id="ttt-cl-probe" style="width:100%;padding:8px 10px;background:#1e3799;border:1px solid #4a69bd;color:#fff;border-radius:7px;font-weight:700;font-size:12px;cursor:pointer;" title="Chỉ thử hủy đúng 1 bài và đối chiếu máy chủ để kiểm tra TikTok đã mở khóa ghi chưa (không chạy hàng loạt)">🔍 Kiểm tra mở khóa (Thử 1 bài)</button>'
               + '<button id="ttt-cl-start" style="width:100%;padding:10px;background:linear-gradient(90deg,#ff4757,#ff6b81);color:#fff;border:none;border-radius:8px;font-weight:700;font-size:13px;cursor:pointer;">🧹 Chuẩn bị Hủy ' + targetLabel + ' (Qua bước xác nhận)</button>'
               + '</div>')))
    + '</div>';

  var btnClose = document.getElementById('ttt-cl-close');
  if(btnClose) btnClose.onclick = function(){ modal.style.display = 'none'; };

  var btnTabFav = document.getElementById('ttt-cl-tab-fav');
  if(btnTabFav){
    btnTabFav.onclick = function(){
      if(!st.running){
        if(st.target !== 'bookmarked') st.statusText = 'Sẵn sàng (Favorites)';
        st.target = 'bookmarked';
        st.confirmStep = false;
        __tttRenderCleanupModal();
      }
    };
  }

  var btnTabLike = document.getElementById('ttt-cl-tab-like');
  if(btnTabLike){
    btnTabLike.onclick = function(){
      if(!st.running){
        if(st.target !== 'likes') st.statusText = 'Sẵn sàng (Likes)';
        st.target = 'likes';
        st.confirmStep = false;
        __tttRenderCleanupModal();
      }
    };
  }

  var btnPickDb = document.getElementById('ttt-cl-pick-db');
  if(btnPickDb) btnPickDb.onclick = function(){ window.__tttPickLocalDbForCleanup(); };

  var rdSafe = document.getElementById('ttt-cl-scope-safe');
  if(rdSafe){
    rdSafe.onchange = function(){
      if(this.checked){
        st.onlyDownloaded = true;
        st.confirmStep = false;
        __tttRenderCleanupModal();
      }
    };
  }

  var rdAll = document.getElementById('ttt-cl-scope-all');
  if(rdAll){
    rdAll.onchange = function(){
      if(this.checked){
        st.onlyDownloaded = false;
        st.confirmStep = false;
        if(!st.running && /chưa nạp thư mục kho|Cần chọn thư mục DB/i.test(String(st.statusText || ''))){
          st.statusText = 'Sẵn sàng';
        }
        __tttRenderCleanupModal();
      }
    };
  }

  var selLim = document.getElementById('ttt-cl-limit');
  if(selLim) selLim.onchange = function(){ st.batchLimit = Number(this.value) || 0; st.confirmStep = false; };

  var selSpeed = document.getElementById('ttt-cl-speed');
  if(selSpeed){
    selSpeed.onchange = function(){
      var val = String(this.value || 'adaptive');
      if(__TTT_SPEED_PROFILES[val]){
        st.speedProfile = val;
        try { localStorage.setItem('ttt_cleanup_speed', val); } catch(_){}
      }
      st.confirmStep = false;
    };
  }

  var btnProbe = document.getElementById('ttt-cl-probe');
  if(btnProbe){
    btnProbe.onclick = function(){
      window.__tttRunUnlockProbe();
    };
  }

  var btnStart = document.getElementById('ttt-cl-start');
  if(btnStart){
    btnStart.onclick = function(){
      if(st.onlyDownloaded && __tttGetDownloadedSetForCleanup(st.target).size === 0){
        alert('Chế độ An toàn cần đối chiếu DB máy tính: Hãy bấm nút "📂 Chọn kho D:\\dlvideott" trước (hoặc chuyển sang chế độ Dọn trắng).');
        return;
      }
      st.confirmStep = true;
      __tttRenderCleanupModal();
    };
  }

  var btnYes = document.getElementById('ttt-cl-confirm-yes');
  if(btnYes) btnYes.onclick = function(){ window.__tttRunCleanupJob(); };

  var btnNo = document.getElementById('ttt-cl-confirm-no');
  if(btnNo) btnNo.onclick = function(){ st.confirmStep = false; __tttRenderCleanupModal(); };

  var btnPause = document.getElementById('ttt-cl-pause');
  if(btnPause){
    btnPause.onclick = function(){
      st.paused = !st.paused;
      __tttNotifyCleanupStateChange();
      __tttCleanupLog(st.paused ? '⏸️ Người dùng tạm dừng.' : '▶️ Người dùng tiếp tục.');
      __tttRenderCleanupModal();
    };
  }

  var btnStop = document.getElementById('ttt-cl-stop');
  if(btnStop){
    btnStop.onclick = function(){
      st.stopRequested = true;
      st.userStopRequested = true;
      st.paused = false;
      __tttNotifyCleanupStateChange();
      __tttCleanupLog(st.probeMode ? '⏹️ Đã hủy kiểm tra 1 bài.' : '⏹️ Đã gửi lệnh dừng hẳn.');
      __tttRenderCleanupModal();
    };
  }
}

window.__tttOpenCleanupModal = function(){
  __tttRenderCleanupModal();
};

// Lắng nghe lệnh mở bảng Dọn dẹp từ nút bên trong Sidebar iframe (qua r.js -> direction: 3)
window.addEventListener('message', function(ev){
  if(!ev || !ev.data || typeof ev.data !== 'object') return;
  if(ev.data.direction === 3 && ev.data.type === 'open_cleanup_manager'){
    window.__tttOpenCleanupModal();
  }
});

})();
