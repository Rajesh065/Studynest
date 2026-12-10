(function(){
var KEY="studynest.v1";
function def(){return{sessions:[],tasks:[],focus:[]};}
var SN=window.SN={
SUBJECTS:{
math:{name:"Mathematics",icon:"➗",grades:[1,2,3,4,5,6,7,8,9,10],blurb:"Arithmetic to algebra, geometry, probability and coordinate geometry."},
physics:{name:"Physics",icon:"⚡",grades:[6,7,8,9,10],blurb:"Numerical problems on motion, force, work, electricity and heat."},
chemistry:{name:"Chemistry",icon:"🧪",grades:[8,9,10],blurb:"Molar mass, moles, atomic structure, gas volume and pH."},
cs:{name:"Computer Science",icon:"💻",grades:[6,7,8,9,10],blurb:"Binary, hex, logic gates, loops, Python and networking."}},
load:function(){try{return Object.assign(def(),JSON.parse(localStorage.getItem(KEY))||{});}catch(e){return def();}},
save:function(d){try{localStorage.setItem(KEY,JSON.stringify(d));return true;}catch(e){return false;}},
h:function(tag,props){var e=document.createElement(tag);props=props||{};
for(var k in props){var v=props[k];if(k==="class")e.className=v;else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),v);else if(v===true)e.setAttribute(k,"");else if(v!==false&&v!=null)e.setAttribute(k,v);}
for(var i=2;i<arguments.length;i++){var c=arguments[i];if(c==null||c===false)continue;if(Array.isArray(c))c.forEach(function(x){if(x!=null)e.append(x);});else e.append(c);}return e;},
today:function(){var d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");}};
var NAV=[["index.html","Home"],["subjects.html","Subjects"],["practice.html","Practice"],["formulas.html","Formulas"],["planner.html","Planner"],["dashboard.html","Dashboard"],["about.html","About"]];
var here=location.pathname.split("/").pop()||"index.html";
var hd=document.createElement("header");hd.className="site";
hd.innerHTML='<div class="wrap bar"><a class="brand" href="index.html">📚 StudyNest</a><button id="menu" aria-label="Toggle menu" aria-expanded="false">☰</button><nav id="nav">'+NAV.map(function(n){return '<a href="'+n[0]+'"'+(n[0]===here?' aria-current="page"':'')+'>'+n[1]+'</a>';}).join("")+'</nav></div>';
document.body.prepend(hd);
var ft=document.createElement("footer");ft.className="site";
ft.innerHTML='<div class="wrap">StudyNest: free practice for school students. Progress stays on this device.</div>';
document.body.append(ft);
document.getElementById("menu").addEventListener("click",function(){var n=document.getElementById("nav"),o=n.classList.toggle("open");this.setAttribute("aria-expanded",o);});
})();
