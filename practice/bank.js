const main = document.querySelector('main')
const key = 'python-practice:done:'
const shop = location.pathname.endsWith('/shop.html')
const memory = new Set()
let offline = false
function done(i) {
  if (!offline) {
    try { return localStorage.getItem(key+i) === '1' }
    catch { offline = true }
  }
  return memory.has(i)
}
function toggle(i) {
  const value = !done(i)
  if (value) memory.add(i)
  else memory.delete(i)
  try {
    if (value) localStorage.setItem(key+i,'1')
    else localStorage.removeItem(key+i)
  } catch { offline = true }
  refresh()
}
const num = i => String(i+1).padStart(2,'0')
const url = i => i===9 ? 'shop.html' : './#task-'+(i+1)
const group = i => Math.floor(i/5)
const escapeCode = s => s.replaceAll('&','&amp;').replaceAll('<','&lt;')
const levels = ['Начальный','Начальный','Средний','Средний','Средний','Продвинутый']
const minutes = ['5–10','10–20','10–20','15–20','15–25','25–40']
const note = '<small class="save"></small>'
const mark = i => `<button class="mark" data-id="${i}" aria-pressed="false"></button>`
const actions = i => `<div class="actions">${mark(i)}<a class="go" href="${i===29?'./':url(i+1)}">${i===29?'К списку': 'Дальше · '+num(i+1)} →</a></div>${note}`
function refresh() {
  const flags = tasks.map((_,i)=>done(i))
  const count = flags.filter(Boolean).length
  document.querySelectorAll('.mark').forEach(b=>{
    const checked = flags[+b.dataset.id]
    b.setAttribute('aria-pressed',String(checked))
    b.textContent = checked ? '✓ Выполнено' : 'Отметить выполненным'
  })
  document.querySelectorAll('[data-row]').forEach(a=>{
    const i = +a.dataset.row
    a.classList.toggle('checked',flags[i])
    a.querySelector('b').textContent = flags[i]?'✓':num(i)
    a.setAttribute('aria-label',num(i)+' '+tasks[i][0]+(flags[i]?', выполнено':''))
  })
  const info = document.querySelector('#progress')
  if (info) {
    info.textContent = 'Готово '+count+' из '+tasks.length
    document.querySelector('progress').value=count
    const next = flags.indexOf(false)
    const start = document.querySelector('#start')
    start.href = next<0?'#group-0':url(next)
    start.textContent = next<0?'Все задания пройдены ✓':(count?'Продолжить':'Начать')+' · '+num(next)+' →'
  }
  document.querySelectorAll('.save').forEach(el=>{
    el.textContent = offline?'Хранилище недоступно. Отметки действуют только на этой странице.':'Отметки сохраняются в этом браузере на этом устройстве.'
  })
}
function catalog(active) {
  document.title='Практика Python · 30 заданий'
  main.innerHTML = `<header class="hero">
    <strong>PYTHON &nbsp; / &nbsp; 30 ЗАДАНИЙ</strong>
    <h1>Практика Python</h1>
    <p>От первой строки кода до своей игры</p>
    <a class="go" id="start"></a>
    </header>
    <div class="meter"><b id="progress"></b><progress aria-labelledby="progress" max="30"></progress></div>${note}
    <nav aria-label="Темы">${['Все',...topics].map((t,j)=>`<a href="#group-${j}" ${active===j?'aria-current="page"':''}>${t}</a>`).join('')}</nav>
    <div class="groups">${topics.map((topic,j)=>active && active!==j+1?'':`
    <section><div class="caption"><strong>0${j+1} / ${levels[j]}</strong><span>${minutes[j]} мин</span></div>
    <h2>${topic}</h2>
    ${tasks.map(([name],i)=>group(i)!==j?'':`<a class="row" data-row="${i}" href="${url(i)}"><b></b>${name}<span aria-hidden="true">→</span></a>`).join('')}</section>`).join('')}</div>`
}
function drawing(i) {
  const repeats = (n, shape) => Array.from({length:n}, (_,k)=>
    `<g transform="rotate(${k*360/n})">${shape}</g>`).join('')
  const shapes = [
    '<path d="M-60 80V-80H60V-10H-60"/>',
    '<path d="M0 -79L46.44 63.91L-75.09 -24.41H75.09L-46.44 63.91Z"/>',
    repeats(12,'<circle r="60" cy="-60"/>'),
    '<path d="M0 0'+Array.from({length:40},(_,k)=>
      (k%2?'v':'h')+((k%4<2?1:-1)*5*(k+1))).join('')+'"/>',
    repeats(6,'<path d="M0 0H100"/><circle cx="100" r="4" fill="currentColor"/>')
  ]
  return `<svg viewBox="-130 -130 260 260" width="220" height="220" style="display:block;margin:auto;color:#12604d" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true">${shapes[i-20]}</svg>`
}
function page(i) {
  const [name,goal,example,test,hint,code,extra] = tasks[i]
  const j = group(i)
  document.title=name+' · Практика Python'
  main.innerHTML=`<article>
  <a class="back" href="#group-0">← Все задания</a>
  <header><strong>${num(i)} / 30 &nbsp; · &nbsp; ${topics[j]} &nbsp; · &nbsp; ${minutes[j]} мин</strong>
  <h1>${name}</h1><p>${goal}</p></header>
  <section><h2>Проверь себя</h2>
  <div class="example">${j===4?drawing(i):''}${example}</div><p>${test}</p>
  <p class="file">Создай файл <code>task${num(i)}.py</code> и запусти его в ${j===4?'редакторе Python на компьютере с поддержкой Turtle':'Python 3'}.</p>
  ${j===4?'<pre>import turtle as t\n\n# Здесь твой рисунок\n\nt.done()</pre>':''}
  <details><summary>Подсказка</summary><p>${hint}</p></details>
  <details><summary>Шпаргалка · пример кода</summary>${j===4?'<p>Попробуй эти команды перед t.done().</p>':''}<pre>${escapeCode(code)}</pre></details>
  <details><summary>★ Задание со звёздочкой</summary><p>${extra}</p></details></section>
  ${actions(i)}</article>`
}
function render() {
  if (shop) {
    main.insertAdjacentHTML('afterbegin','<a class="back" href="./">← Все задания · 10 из 30</a>')
    main.insertAdjacentHTML('beforeend',actions(9))
  } else {
    const id = Number(location.hash.match(/^#task-(\d+)$/)?.[1])
    const tab = Number(location.hash.match(/^#group-([0-6])$/)?.[1] || 0)
    if(id===10) return location.replace('shop.html')
    if(id>=1 && id<=tasks.length) page(id-1)
    else catalog(tab)
  }
  refresh()
}
main.addEventListener('click',e=>{
  if(e.target.matches('.mark')) toggle(+e.target.dataset.id)
})
if(!shop) window.addEventListener('hashchange',()=>{
  const wasList = !!main.querySelector('nav')
  render()
  const current = main.querySelector('[aria-current]')
  const focus = current || main.querySelector('h1')
  focus.tabIndex = current?0:-1
  focus.focus({preventScroll:true})
  if (!wasList || !current) window.scrollTo(0,0)
})
window.addEventListener('storage',refresh)
window.addEventListener('pageshow',refresh)
render()
