
const menu=document.querySelector('#menu'), burger=document.querySelector('.burger');
function closeMenu(){menu.classList.remove('open');burger.setAttribute('aria-expanded','false')}
burger.onclick=()=>burger.setAttribute('aria-expanded',menu.classList.toggle('open'));
menu.onclick=closeMenu;
document.addEventListener('keydown',event=>{if(event.key==='Escape')closeMenu()});
function showPage(){const pages=[...document.querySelectorAll('main section')];const current=pages.find(page=>page.id===location.hash.slice(1))||pages[0];for(const page of pages)page.hidden=page!==current;document.querySelectorAll('a[href^="#"]').forEach(link=>{if(link.hash==='#'+current.id)link.setAttribute('aria-current','page');else link.removeAttribute('aria-current')});closeMenu();window.scrollTo(0,0)}
window.addEventListener('hashchange',showPage);showPage();
const words=[...document.querySelectorAll('[data-ru]')];for(const word of words)word.dataset.uz=word.textContent;
for(const button of document.querySelectorAll('[data-lang]'))button.onclick=()=>{const language=button.dataset.lang;document.documentElement.lang=language;for(const word of words)word.textContent=word.dataset[language];for(const option of document.querySelectorAll('[data-lang]'))option.setAttribute('aria-pressed',option===button);burger.setAttribute('aria-label',language==='ru'?'Меню':'Menyu')};
const byId=id=>document.getElementById(id);
const plants=[...document.querySelectorAll('.plant')],chipButtons=[...document.querySelectorAll('.chips button')];
let currentCat='0',likes=new Set();
try{likes=new Set(JSON.parse(localStorage.getItem('archa.likes')||'[]'))}catch{}
function updateCatalog(){
 const q=byId('findplant').value.trim().toLowerCase(),sort=byId('sorting').value;
 const holder=document.querySelector('.plants');let total=0;
 for(const p of [...plants].sort((a,b)=>sort==='price'?a.dataset.price-b.dataset.price:b.dataset[sort]-a.dataset[sort])){
 const liked=likes.has(p.dataset.id),heart=p.querySelector('.heart');heart.textContent=liked?'♥':'♡';heart.setAttribute('aria-pressed',liked);
 p.hidden=!(currentCat==='0'||p.dataset.cat===currentCat)||!p.querySelector('h2').textContent.toLowerCase().includes(q)||(byId('saved').checked&&!liked);
 holder.append(p);if(!p.hidden)total++}
 byId('matchcount').textContent=total;byId('none').hidden=total!==0;
 byId('findplant').placeholder=document.documentElement.lang==='ru'?'Поиск по названию':'Nomi bo‘yicha qidirish';
}
for(const b of chipButtons)b.onclick=()=>{currentCat=b.dataset.cat;chipButtons.forEach(c=>c.setAttribute('aria-pressed',b===c));updateCatalog()};
for(const p of plants)p.querySelector('.heart').onclick=()=>{const id=p.dataset.id;if(likes.has(id))likes.delete(id);else likes.add(id);try{localStorage.setItem('archa.likes',JSON.stringify([...likes]))}catch{}updateCatalog();p.querySelector('.heart').focus({preventScroll:true})};
byId('filters').onclick=()=>{byId('extra').hidden=!byId('extra').hidden;byId('filters').setAttribute('aria-expanded',!byId('extra').hidden)};
byId('saved').onchange=byId('sorting').onchange=byId('findplant').oninput=updateCatalog;
document.querySelectorAll('[data-lang]').forEach(b=>b.addEventListener('click',updateCatalog));updateCatalog();
function loadVisitMap(){const map=document.querySelector('.map iframe');if(location.hash==='#contact'&&!map.hasAttribute('src')&&navigator.onLine)map.src=map.dataset.src}
window.addEventListener('hashchange',loadVisitMap);window.addEventListener('online',loadVisitMap);loadVisitMap();
document.querySelectorAll('.thumbs').forEach(group=>{group.addEventListener('click',event=>{const button=event.target.closest('button');if(!button)return;group.parentElement.querySelector('.cover').src=button.querySelector('img').src;group.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b===button))})});

document.querySelectorAll(".compare input").forEach(input => {
    input.addEventListener("input", () => {
        input.closest(".compare").style.setProperty("--pos", input.value + "%");
    });
});
