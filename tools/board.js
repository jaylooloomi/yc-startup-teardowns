const boardKey='yc-idea-board-v1', states={active:'未決定',saved:'已收藏',testing:'驗證中',rejected:'已淘汰'};
let board=new Map();
function unpack(data){
 if(data?.version!==1||!data.items||typeof data.items!=='object'||Array.isArray(data.items))throw Error();
 const entries=Object.entries(data.items);
 for(const [key,r] of entries){
  if(!key.trim()||!Object.hasOwn(states,r.state)||!Number.isInteger(r.rating)||r.rating<0||r.rating>5||typeof r.note!=='string')throw Error();
 }
 return new Map(entries);
}
function pack(){return JSON.stringify({version:1,items:Object.fromEntries(board)},null,2)}
function storeBoard(){
 try{localStorage.setItem(boardKey,pack());$('notice').textContent='已儲存在本機瀏覽器'}
 catch{$('notice').textContent='瀏覽器無法儲存，關閉前請匯出備份'}
}
try{const cached=localStorage.getItem(boardKey);if(cached)board=unpack(JSON.parse(cached))}
catch{$('notice').textContent='無法讀取本機資料。可從備份匯入。'}
const record=key=>board.get(key)||{state:'active',rating:0,note:''};
const keys=r=>[r.title,...r.ideas.map(i=>i.title)];
function visible(r){
 const filter=$('boardFilter').value;
 if(filter==='open')return record(r.title).state!=='rejected';
 if(filter==='all')return true;
 return keys(r).some(k=>filter==='rated'?record(k).rating>0:record(k).state===filter);
}
function personal(r){return Math.max(...keys(r).map(k=>record(k).rating))}
function editor(title){
 const r=record(title);
 return `<div class="editor" data-title="${esc(title)}">
 <label>狀態<select data-key="state">${Object.entries(states).map(([v,t])=>`<option value="${v}" ${r.state===v?'selected':''}>${t}</option>`).join('')}</select></label>
 <label>個人評分<select data-key="rating">${[0,1,2,3,4,5].map(v=>`<option value="${v}" ${r.rating===v?'selected':''}>${v?v+' / 5':'未評分'}</option>`).join('')}</select></label>
 <label>備註或淘汰原因<input data-key="note" value="${esc(r.note)}" placeholder="只儲存於本機"></label></div>`;
}
$('detail').addEventListener('input',e=>{
 const key=e.target.dataset.key;
 if(!key)return;
 const title=e.target.closest('.editor').dataset.title;
 board.set(title,{...record(title),[key]:key==='rating'?Number(e.target.value):e.target.value,updated:new Date().toISOString()});
 storeBoard();
 if(key!=='note')update();
});
function download(name,content,type){
 const url=URL.createObjectURL(new Blob([content],{type}));
 const a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),3000);
}
$('exportBoard').onclick=()=>download('yc-board.json',pack(),'application/json');
$('importBoard').onchange=async e=>{
 const file=e.target.files[0];if(!file)return;
 try{
  const incoming=unpack(JSON.parse(await file.text()));
  let conflicts=0;
  for(const [key,r] of incoming){
   if(board.has(key)&&board.get(key).updated>=r.updated){conflicts++;continue}
   board.set(key,r);
  }
  storeBoard();refresh();$('notice').textContent+='。匯入 '+(incoming.size-conflicts)+' 筆，保留 '+conflicts+' 筆較新或相同紀錄。';
 }catch{$('notice').textContent='格式不符，未匯入。'}
 e.target.value='';
};
$('boardFilter').onchange=refresh;
