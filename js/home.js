(function(){var s=SN.load().sessions;if(!s.length)return;var r=0,t=0;s.forEach(function(x){r+=x.score;t+=x.total;});
document.getElementById("sum").textContent=s.length+" sessions, "+Math.round(100*r/t)+"% overall accuracy.";})();
