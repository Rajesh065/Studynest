(function(){var h=SN.h,list=document.getElementById("list");
Object.keys(SN.SUBJECTS).forEach(function(k){var s=SN.SUBJECTS[k];
list.append(h("div",{class:"card"},h("h2",{},s.icon+" "+s.name),h("p",{class:"muted"},s.blurb),
s.grades.map(function(g){return h("a",{class:"chip",href:"practice.html?subject="+k+"&grade="+g},"Grade "+g);})));});})();
