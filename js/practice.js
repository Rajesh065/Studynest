(function(){
var h=SN.h,S=SN.SUBJECTS,app=document.getElementById("app");
var qs=new URLSearchParams(location.search),subj=qs.get("subject"),grade=parseInt(qs.get("grade"),10);
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function load(key){return new Promise(function(res,rej){
if(window.QB&&window.QB[key])return res(window.QB[key]);
var s=document.createElement("script");s.src="data/"+key+".js";
s.onload=function(){window.QB&&window.QB[key]?res(window.QB[key]):rej();};s.onerror=rej;document.head.appendChild(s);});}
function chooser(){
var ss=h("select",{id:"ss"},Object.keys(S).map(function(k){return h("option",{value:k},S[k].name);}));
var gs=h("select",{id:"gs"});
function fill(){gs.replaceChildren.apply(gs,S[ss.value].grades.map(function(g){return h("option",{value:g},"Grade "+g);}));}
ss.addEventListener("change",fill);fill();
app.replaceChildren(h("h1",{},"Start practising"),h("div",{class:"form card"},h("label",{for:"ss"},"Subject"),ss,h("label",{for:"gs"},"Grade"),gs,
h("p",{},""),h("button",{class:"btn",onclick:function(){location.href="practice.html?subject="+ss.value+"&grade="+gs.value;}},"Continue")));}
function setup(data){
var counts={};data.forEach(function(x){counts[x.t]=(counts[x.t]||0)+1;});
var ts=h("select",{id:"tp"},h("option",{value:""},"All topics"),Object.keys(counts).sort().map(function(t){return h("option",{value:t},t);}));
var ns=h("select",{id:"nq"},[5,10,15,20].map(function(n){return h("option",{value:n,selected:n===10},n+" questions");}));
app.replaceChildren(h("h1",{},S[subj].icon+" "+S[subj].name+", Grade "+grade),
h("div",{class:"form card"},h("label",{for:"tp"},"Topic"),ts,h("label",{for:"nq"},"Length"),ns,h("p",{}),
h("button",{class:"btn",onclick:function(){var pool=data.filter(function(x){return !ts.value||x.t===ts.value;});run(shuffle(pool).slice(0,+ns.value),data);}},"Start quiz")),
h("p",{style:"margin-top:1rem"},h("a",{href:"subjects.html"},"Choose another subject or grade")));}
function run(list,data){
var i=0,score=0,locked=false,wrong=[],ts={},box=h("div"),done=false;
app.replaceChildren(box);
function key(e){if(done)return;if(!locked&&/^[1-4]$/.test(e.key)){pick(+e.key-1);}else if(locked&&(e.key==="Enter"||e.key==="ArrowRight")){e.preventDefault();next();}}
document.addEventListener("keydown",key);
function show(){var it=list[i];locked=false;
var opts=it.o.map(function(t,k){return h("button",{class:"opt",type:"button",onclick:function(){pick(k);}},h("span",{class:"key"},String(k+1)),t);});
var fb=h("div",{id:"fb","aria-live":"polite"});
box.replaceChildren(h("p",{class:"muted"},"Question "+(i+1)+" of "+list.length+" · "+it.t),
h("div",{class:"progress"},h("i",{style:"width:"+(100*i/list.length)+"%"})),
h("div",{class:"qtext"},it.q),h("div",{id:"opts"},opts),fb);}
function pick(k){if(locked)return;locked=true;var it=list[i],ok=k===it.a,btns=box.querySelectorAll(".opt");
btns.forEach(function(b,j){b.disabled=true;if(j===it.a)b.classList.add("right");else if(j===k)b.classList.add("wrong");});
ts[it.t]=ts[it.t]||[0,0];ts[it.t][1]++;if(ok){score++;ts[it.t][0]++;}else wrong.push({it:it,k:k});
var last=i===list.length-1;
document.getElementById("fb").append(h("div",{class:"fb"},h("strong",{},ok?"Correct. ":"Not quite. "),it.e),
h("button",{class:"btn",id:"nx",onclick:next},last?"See results":"Next question"));document.getElementById("nx").focus();}
function next(){if(!locked)return;i++;if(i>=list.length)finish();else show();}
function finish(){done=true;document.removeEventListener("keydown",key);
var d=SN.load();d.sessions.push({date:SN.today(),ts:Date.now(),subject:subj,grade:grade,score:score,total:list.length,topics:ts});
var saved=SN.save(d);
var pct=Math.round(100*score/list.length);
app.replaceChildren(h("h1",{},"Results"),h("div",{class:"card"},h("div",{class:"stat"},score+" / "+list.length+" ("+pct+"%)"),
h("p",{class:"muted"},saved?"Saved to your dashboard.":"Could not save progress (browser storage is blocked)."),
h("div",{class:"row"},h("button",{class:"btn",onclick:function(){setup(data);}},"Practise again"),h("a",{class:"btn alt",href:"dashboard.html"},"Open dashboard"),h("a",{class:"btn alt",href:"subjects.html"},"Other subjects"))),
wrong.length?h("h2",{style:"margin-top:1.5rem"},"Review your mistakes"):h("p",{style:"margin-top:1rem"},"Perfect run. Try a harder grade next."),
wrong.map(function(w){return h("div",{class:"card",style:"margin:.8rem 0"},h("div",{class:"qtext"},w.it.q),h("p",{},"Your answer: "+w.it.o[w.k]),h("p",{},h("strong",{},"Correct: "+w.it.o[w.it.a])),h("p",{class:"muted"},w.it.e));}));}
show();}
if(!S[subj]||S[subj].grades.indexOf(grade)<0){chooser();return;}
app.replaceChildren(h("p",{},"Loading questions…"));
load(subj+"-"+grade).then(setup,function(){app.replaceChildren(h("h1",{},"Could not load questions"),h("p",{},"The file data/"+subj+"-"+grade+".js is missing or blocked. Make sure the data folder is next to this page."),h("a",{href:"subjects.html"},"Back to subjects"));});
})();
