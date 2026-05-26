// Lightweight global helpers (no token storage)
(function(){
  function plainFetch(input, init){
    init = init || {}
    init.headers = init.headers || {}
    return fetch(input, init)
  }
  window.authFetch = plainFetch
  window.pv = window.pv || {}
  window.pv.getToken = ()=>''
  window.pv.setToken = ()=>{}
})();
