(function(){
  function getToken(){return localStorage.getItem('pv_token')||''}
  function setToken(t){ if(t){ localStorage.setItem('pv_token', t); } else { localStorage.removeItem('pv_token'); } updateUI(); }
  function updateUI(){
    const displays = document.querySelectorAll('.token-display')
    const val = getToken()
    displays.forEach(d=>{ d.textContent = val ? val : '(nenhum)'; })
    const input = document.getElementById('global_token')
    if(input) input.value = val
  }
  async function authFetch(input, init){
    init = init || {}
    init.headers = init.headers || {}
    const token = getToken()
    if(token) init.headers['Authorization'] = 'Bearer ' + token
    return fetch(input, init)
  }
  window.pv = window.pv || {}
  window.pv.getToken = getToken
  window.pv.setToken = setToken
  window.authFetch = authFetch
  window.addEventListener('DOMContentLoaded', ()=>{
    // attach set/clear actions if exist
    const btn = document.getElementById('global_token_set')
    const btnc = document.getElementById('global_token_clear')
    if(btn){ btn.addEventListener('click', ()=>{ const v = document.getElementById('global_token').value.trim(); setToken(v); }) }
    if(btnc){ btnc.addEventListener('click', ()=>{ setToken(''); }) }
    updateUI()
  })
})();
