(function(){var h=SN.h,box=document.getElementById("d"),S=SN.SUBJECTS;
function bar(p){return h("div",{class:"bar2"},h("i",{class:p<50?"low":"",style:"width:"+p+"%"}));}
function render(){var d=SN.load(),s=d.sessions;
if(!s.length){box.replaceChildren(h("div",{class:"card"},h("p",{},"No practice yet. Your results will appear here."),h("a",{class:"btn",href:"subjects.html"},"Start a quiz")));return;}
var r=0,t=0,bySub={},byTop={},days={};
s.forEach(function(x){r+=x.score;t+=x.total;var b=bySub[x.subject]=bySub[x.subject]||[0,0];b[0]+=x.score;b[1]+=x.total;days[x.date]=1;
for(var k in x.topics){var a=byTop[k]=byTop[k]||[0,0];a[0]+=x.topics[k][0];a[1]+=x.topics[k][1];}});
var streak=0,c=new Date();if(!days[SN.today()])c.setDate(c.getDate()-1);
for(;;){var ds=c.getFullYear()+"-"+String(c.getMonth()+1).padStart(2,"0")+"-"+String(c.getDate()).padStart(2,"0");if(days[ds]){streak++;c.setDate(c.getDate()-1);}else break;}
var focus=d.focus.reduce(function(a,x){return a+x.min;},0);
function stat(n,l){return h("div",{class:"card"},h("div",{class:"stat"},String(n)),h("div",{class:"muted"},l));}
var weak=Object.keys(byTop).map(function(k){return[k,byTop[k]];}).sort(function(a,b){return a[1][0]/a[1][1]-b[1][0]/b[1][1];});
var reset=h("button",{class:"btn alt",onclick:function(){if(reset.dataset.arm){var n=SN.load();n.sessions=[];SN.save(n);render();}else{reset.dataset.arm=1;reset.textContent="Click again to erase quiz history";}}},"Reset quiz history");
box.replaceChildren(h("div",{class:"grid"},stat(s.length,"quiz sessions"),stat(Math.round(100*r/t)+"%","overall accuracy"),stat(streak,"day streak"),stat(focus,"focus minutes")),
h("h2",{style:"margin-top:1.5rem"},"By subject"),h("div",{class:"card"},Object.keys(bySub).map(function(k){var p=Math.round(100*bySub[k][0]/bySub[k][1]);return h("div",{style:"margin:.6rem 0"},h("div",{},(S[k]?S[k].name:k)+": "+p+"% ("+bySub[k][0]+"/"+bySub[k][1]+")"),bar(p));})),
h("h2",{style:"margin-top:1.5rem"},"Topics to revisit"),h("div",{class:"card"},weak.slice(0,6).map(function(w){var p=Math.round(100*w[1][0]/w[1][1]);return h("div",{style:"margin:.6rem 0"},h("div",{},w[0]+": "+p+"%"),bar(p));})),
h("h2",{style:"margin-top:1.5rem"},"Recent sessions"),
h("div",{style:"overflow-x:auto"},h("table",{},h("thead",{},h("tr",{},["Date","Subject","Grade","Score"].map(function(x){return h("th",{},x);}))),
h("tbody",{},s.slice(-10).reverse().map(function(x){return h("tr",{},h("td",{},x.date),h("td",{},S[x.subject]?S[x.subject].name:x.subject),h("td",{},String(x.grade)),h("td",{},x.score+"/"+x.total));})))),
h("p",{style:"margin-top:1rem"},reset));}
render();})();
