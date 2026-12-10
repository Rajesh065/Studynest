(function(){var h=SN.h,$=function(i){return document.getElementById(i);};
var focusMode=true,running=false,end=0,left=25*60,tick=null;
function fmt(s){return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");}
function mins(id,d){var v=parseInt($(id).value,10);return v>0?v:d;}
function paint(){$("t").textContent=fmt(left);$("mode").textContent=focusMode?"Focus session":"Break time";$("go").textContent=running?"Pause":"Start";document.title=(running?fmt(left)+" · ":"")+"Planner · StudyNest";}
function todayMin(){return SN.load().focus.filter(function(x){return x.date===SN.today();}).reduce(function(a,x){return a+x.min;},0);}
function showToday(){$("today").textContent="Focused today: "+todayMin()+" minutes";}
function stop(){running=false;clearInterval(tick);}
function finish(){stop();if(focusMode){var d=SN.load();d.focus.push({date:SN.today(),min:mins("fm",25)});SN.save(d);showToday();}
focusMode=!focusMode;left=60*(focusMode?mins("fm",25):mins("bm",5));paint();}
$("go").addEventListener("click",function(){if(running){left=Math.max(0,Math.round((end-Date.now())/1000));stop();}else{running=true;end=Date.now()+left*1000;tick=setInterval(function(){left=Math.max(0,Math.round((end-Date.now())/1000));paint();if(left<=0)finish();},250);}paint();});
$("reset").addEventListener("click",function(){stop();focusMode=true;left=60*mins("fm",25);paint();});
$("fm").addEventListener("change",function(){if(!running&&focusMode){left=60*mins("fm",25);paint();}});
function tasks(){var d=SN.load(),box=$("tasks");
if(!d.tasks.length){box.replaceChildren(h("p",{class:"muted",style:"margin-top:1rem"},"No tasks yet. Add your first homework item above."));return;}
box.replaceChildren.apply(box,d.tasks.map(function(t,i){return h("div",{class:"task"+(t.done?" done":"")},
h("input",{type:"checkbox","aria-label":"Mark done",checked:t.done,onchange:function(){var n=SN.load();n.tasks[i].done=this.checked;SN.save(n);tasks();}}),
h("span",{},t.text+(t.due?" (due "+t.due+")":"")),h("button",{class:"chip","aria-label":"Delete task",onclick:function(){var n=SN.load();n.tasks.splice(i,1);SN.save(n);tasks();}},"Delete"));}));}
function add(){var v=$("tt").value.trim();if(!v){$("tt").focus();return;}var d=SN.load();d.tasks.push({text:v,due:$("td").value,done:false});SN.save(d);$("tt").value="";$("td").value="";tasks();}
$("add").addEventListener("click",add);$("tt").addEventListener("keydown",function(e){if(e.key==="Enter")add();});
left=25*60;paint();showToday();tasks();})();
