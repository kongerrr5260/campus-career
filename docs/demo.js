const setup = document.querySelector('#prompt')
const notice = document.querySelector('#notice')
let timer
document.querySelector('#dismiss').onclick=()=>notice.hidden=true
document.querySelector('#install').onclick=async()=>{
 clearTimeout(timer)
 const message=document.querySelector('#message')
 notice.hidden=false
 setup.hidden=true
 try{
  await navigator.clipboard.writeText(setup.value)
  message.textContent='Copied! Paste into Codex to start setup.'
  timer=setTimeout(()=>notice.hidden=true,5500)
 }catch{
  message.textContent='Select and copy this prompt, then paste it into Codex.'
  setup.hidden=false
  setup.focus()
  setup.select()
 }
}

;(()=>{
const root=document.getElementById('campus'),get=id=>root.querySelector('#cc'+id),data=JSON.parse(get('Data').textContent),list=get('List'),filter=get('Filter'),sort=get('Sort')

const initial=()=>({'sample-0':{star:true,0:true,1:true},'sample-1':{0:true}});let state=initial()
try{state=JSON.parse(localStorage.getItem('campus-career-demo-v1')||'null')||initial()}catch{}
function save(){
try{localStorage.setItem('campus-career-demo-v1',JSON.stringify(state))}catch{}
progress()
}
function progress(){
let n=0,total=0
for(let j of data.jobs)j.tasks.forEach((t,i)=>{total++;if(state[j.url]?.[i])n++})
get('Count').textContent=n+' / '+total
get('Stars').textContent=data.jobs.filter(j=>state[j.url]?.star).length
get('Bar').style.width=(total?100*n/total:0)+'%'
}
function draw(pick=false){
list.replaceChildren()
let rows=data.jobs.filter(j=>{let s=state[j.url]??={};return [true,s.star,!s.applied&&j.tasks.some((_,i)=>s[i]),s.applied][filter.selectedIndex]})
rows.sort((a,b)=>[a.rank-b.rank,(a.deadline||'z').localeCompare(b.deadline||'z'),a.company.localeCompare(b.company),b.seen.localeCompare(a.seen)][sort.selectedIndex])
list.classList.toggle('solo',pick||rows.length===1);if(pick&&rows.length)rows=[rows[Math.floor(Math.random()*rows.length)]]
if(!rows.length)list.textContent='No matches here yet. Try another filter or reset the demo.'
for(let j of rows){
let s=state[j.url],add=(parent,tag,value='')=>{let x=document.createElement(tag);x.textContent=value;parent.append(x);return x},box=add(list,'article'),row=add(box,'div')
box.id=j.url;row.className='row'
add(row,'small',j.company+'  /  '+j.fit)
let star=add(row,'button')
function paint(){star.textContent=s.star?'★ Starred':'☆ Save';star.className=s.star?'hot':''}
paint();star.onclick=()=>{s.star=!s.star;paint();save();if(filter.selectedIndex===1)draw()}
add(box,'h3',j.role);add(box,'div',j.info);add(box,'p',j.reason)
let d=add(box,'details');add(d,'summary','Next steps  ·  '+j.tasks.length);d.open=pick||!!s.open;d.ontoggle=()=>{if(d.isConnected&&!pick&&!!s.open!==d.open){s.open=d.open;save()}}
function check(k,t){let l=add(d,'label'),c=add(l,'input');c.type='checkbox';c.checked=!!s[k];add(l,'span',t);c.onchange=()=>{s[k]=c.checked;save();if(filter.selectedIndex>1)draw()}}
j.tasks.forEach((t,i)=>check(i,t));check('applied','Mark as applied in this demo')
let letter=add(box,'details');add(letter,'summary','Read draft');add(letter,'pre',j.draft)
let brief=add(box,'details');add(brief,'summary','Sample role description');add(brief,'p',j.brief)
}
if(pick){let back=document.createElement('button');back.textContent='Show all matches';back.onclick=()=>draw();list.append(back)}
progress()
}
get('Reset').onclick=()=>{state=initial();rotate(0);filter.selectedIndex=sort.selectedIndex=0;save();draw()}
const fan=document.querySelector('#fan'),jobs=data.jobs
let current=0
function showRole(){
 filter.selectedIndex=sort.selectedIndex=0
 draw()
 const selected=document.getElementById(jobs[current].url)
 selected.querySelector('details').open=true
 selected.querySelector('summary').focus({preventScroll:true})
 selected.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'})
}
function rotate(index){
 current=(index+jobs.length)%jobs.length
 fan.replaceChildren()
 for(let offset=-2;offset<=2;offset++){
  const id=(current+offset+jobs.length)%jobs.length,j=jobs[id]
  const card=document.createElement('button')
  card.style.setProperty('--i',offset)
  card.style.setProperty('--side',Math.sign(offset))
  card.style.setProperty('--edge',offset>0?'flex-end':'flex-start')
  card.style.zIndex=5-Math.abs(offset)
  card.dataset.num=String(id+1).padStart(2,'0')
  card.setAttribute('aria-label',(offset?'Preview ':'View ')+j.role+' at '+j.company)
  if(!offset)card.className='active'
  const title=document.createElement('strong')
  title.textContent=j.role
  card.append(j.company,title,j.info.split('·')[2].trim()+' ↘')
  card.onclick=()=>offset?rotate(id):showRole()
  fan.append(card)
 }
}
let start
fan.addEventListener('touchstart',e=>{start=e.touches[0]},{passive:true})
fan.addEventListener('touchend',e=>{
 if(!start)return
 const end=e.changedTouches[0],dx=end.clientX-start.clientX,dy=end.clientY-start.clientY
 if(Math.abs(dx)>Math.max(40,Math.abs(dy)*1.5)){
  if(e.cancelable)e.preventDefault()
  rotate(current-Math.sign(dx))
 }
 start=null
},{passive:false})
document.querySelector('#prev').onclick=()=>rotate(current-1)
document.querySelector('#next').onclick=()=>rotate(current+1)
document.querySelector('#focus').onclick=showRole
rotate(0)
filter.onchange=sort.onchange=()=>draw();get('Pick').onclick=()=>draw(true)
draw()
})()
