const C='urgi-v22';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','./index.html','./manifest.json','./icon-192.png'])))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('urgi-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request)))});
self.addEventListener('push',e=>{let d={};try{d=e.data.json()}catch(x){}
  e.waitUntil(Promise.all([
    self.registration.showNotification(d.titulo||'URGI',{body:d.corpo||'Abra o app para ver.',icon:'icon-192.png',badge:'icon-192.png',tag:d.tag||'urgi',renotify:true,vibrate:[200,100,200],data:{url:d.url||self.registration.scope}}),
    self.clients.matchAll({type:'window'}).then(l=>l.forEach(c=>c.postMessage('urgi-atualizar')))]))});
self.addEventListener('notificationclick',e=>{e.notification.close();const url=self.registration.scope;
  e.waitUntil(self.clients.matchAll({type:'window',includeUncontrolled:true}).then(l=>{const c=l.find(x=>x.url.startsWith(url)&&!x.url.includes('/central'));return c?c.focus():self.clients.openWindow(url)}))});
