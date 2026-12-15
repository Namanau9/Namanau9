const $ = id => document.getElementById(id)
const key = 'codebound:outer-ring:1'
const stations = [null,3,2,4,6,null,5,0,1,null]
const puzzles = [
  ['Hunter','The clean score looks great. What comparison is missing?', 'Accuracy on changed inputs','The size of the report'],
  ['Archivist','A voice sample gets a high score. What can I report?', 'A research prediction with limitations','A clinical diagnosis'],
  ['Lens keeper','The labels flicker between frames. What should I smooth?', 'A window of recent predictions','The CSV filename'],
  ['Cartographer','People need historical context for a chart. What do I connect?', 'A dated timeline','A second copy of the latest value'],
  ['Operator','How should I update typing indicators?', 'Send live Socket.IO events','Wait for the next login'],
  ['Guild clerk','A table changes. When should we run regression checks?', 'During CI before integration','After users report a problem'],
  ['Stenographer','The last word arrived. When can I tell the speaker it’s saved?', 'After the database confirms the commit','As soon as the microphone stops']
]
let pos = 0, found = new Set(), secret = false
try {
  const state = JSON.parse(localStorage.getItem(key))
  if (state && Array.isArray(state.found)) {
    found = new Set(state.found.filter(i => Number.isInteger(i) && puzzles[i]))
    secret = !!state.secret
    if (world.coords[state.pos]) pos = Number(state.pos)
  }
} catch {}
function save() {
  try { localStorage.setItem(key, JSON.stringify({pos,found:[...found],secret})) } catch {}
}
const stops = world.coords.map(([x,y],i) => {
  const b = document.createElement('button')
  b.className = 'stop'
  b.title = world.places[i]
  b.setAttribute('aria-label',b.title)
  b.style.left = x/10+'%'
  b.style.top = (y-16)/5.6+'%'
  b.onclick = () => visit(i)
  $('map').append(b)
  return b
})
function action(text,callback) {
  const b = document.createElement('button')
  b.textContent = text
  b.onclick = callback
  $('card').append(b)
}
function visit(i) {
  pos = i
  const id = stations[i], p = world.projects[id]
  if (i===9 && !found.size) secret = true
  save()
  const [x,y] = world.coords[pos]
  $('player').style.left = x/10+'%'
  $('player').style.top = (y+24)/5.6+'%'
  $('score').textContent = found.size+' / 7 SIGNALS'
  stops.forEach((b,j) => {
    b.classList.toggle('here',i===j)
    b.classList.toggle('done',found.has(stations[j]))
    b.setAttribute('aria-pressed',String(i===j))
  })
  const branch = world.skills[[0,0,2,1,3,5,3,2,2,4][i]]
  const notes = p ? p.work+' '+p.result : [
    'I’m Naman AU, a software engineer studying CSE (AI & ML) at Global Academy of Technology in Bengaluru. Recover all seven project signals. First stop, Python Forest.',
    'The studio frontend runs on Vercel. The local Docker setup brings up a database, migrations and the API. Follow the road north to the Database Mines, or visit the Guild to the west.',
    'You found the old west gate. The next expedition heads into distributed systems and failure recovery.'
  ][i===0?0:i===5?1:2]
  const complete = i===9 && found.size===7
  const image = p ? id+1 : i===9 ? 9 : 8
  $('panel').innerHTML = `<img src="art/print${image}.jpg" alt=""><article id="card">
    <small>${String(i+1).padStart(2,'0')} // ${world.places[i].toUpperCase()}</small>
    <h2>${p?.name || (i===0?'Welcome, courier':i===5?'Supply depot':complete?'Relay online':'Rooftop relay')}</h2>
    <p>${p ? p.problem : notes}</p>
    ${p ? '<details><summary>Field notes + links</summary><p>'+notes+'</p>'+ (p.repo ? '<a href="'+world.github+'/'+p.repo+'">Repository ↗</a> ' : 'Internship · Aug–Oct 2026')+(p.demo?' <a href="'+p.demo+'">Open app ↗</a>':'')+'</details>':''}
    <details><summary>${branch[0]}</summary><p>${branch.slice(1).join(' · ')}</p></details></article>`
  const card = $('card')
  if (complete) {
    card.insertAdjacentHTML('beforeend',`<p>Seven signals, one city. Every legendary campaign begins with a conversation.</p><a href="${world.github}">GitHub</a> · <a href="${world.linkedin}">LinkedIn</a> · <a href="mailto:${world.email}">Email</a>`)
    return
  }
  if (i===9) card.insertAdjacentHTML('beforeend','<p>'+(secret?'★ West Gate sketchbook unlocked. ':'')+(7-found.size)+' signals missing.</p>')
  if (p && !found.has(id)) {
    const [npc,q,yes,no] = puzzles[id]
    card.insertAdjacentHTML('beforeend',`<p><b>${npc}</b> / ${q}</p><div role="status" id="feedback"></div>`)
    for (const answer of ([1,3,4,6].includes(id)?[no,yes]:[yes,no])) {
      action(answer,() => {
        if (answer===yes) {
          found.add(id)
          visit(i)
          $('card').querySelector('button').focus({preventScroll:true})
        } else {
          $('feedback').textContent = 'Signal lost. Check the field notes and retry.'
          card.querySelector('details').open = true
        }
      })
    }
    return
  }
  if (p) card.insertAdjacentHTML('beforeend','<p>✓ Signal restored · '+world.items[id][0]+' acquired.</p>')
  let next = stations.findIndex((v,j) => j>i && v!==null && !found.has(v))
  if (next<0) next = stations.findIndex(v=>v!==null && !found.has(v))
  if (next<0) next=9
  action('Travel to '+world.places[next]+' →',()=>visit(next))
}
function inventory() {
  const acquired = [...found,7,8,9,10,...(secret?[11]:[])]
  $('items').innerHTML = '<img src="art/gear.svg" alt="Equipment catalogue">'+acquired.map(i=>'<details><summary>'+world.items[i][0]+'</summary>'+world.items[i][1]+'</details>').join('')
  document.querySelector('dialog').showModal()
}
$('bag').onclick = inventory
$('relay').onclick = () => visit(9)
$('reset').onclick = () => {
  if (confirm('Erase local progress and return to the Citadel?')) {
    found.clear()
    secret=false
    visit(0)
  }
}
document.addEventListener('keydown',e=>{
  if (e.altKey || e.ctrlKey || e.metaKey || document.querySelector('dialog').open) return
  const k=e.key.toLowerCase()
  if(k==='i') return inventory()
  const dir = {arrowright:[200,0],d:[200,0],arrowleft:[-200,0],a:[-200,0],arrowup:[0,-270],w:[0,-270],arrowdown:[0,270],s:[0,270]}[k]
  if(!dir) return
  e.preventDefault()
  const [x,y]=world.coords[pos]
  const next=world.coords.findIndex(([a,b])=>a===x+dir[0] && b===y+dir[1])
  if(next>=0) {
    visit(next)
    stops[next].focus({preventScroll:true})
  }
})
visit(pos)

