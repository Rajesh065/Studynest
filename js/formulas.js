(function(){var h=SN.h,S=SN.SUBJECTS;
var F=[
["math","Rectangle","Area = l × w; Perimeter = 2(l + w)","l = length, w = width"],
["math","Triangle area","Area = ½ × b × h","b = base, h = height"],
["math","Circle","Area = πr²; Circumference = 2πr","Use π ≈ 22/7 or 3.14"],
["math","Percentage","p% of n = p × n ÷ 100","Discount price = n − p% of n"],
["math","Mean","Mean = sum of values ÷ number of values","Median is the middle value when sorted"],
["math","Pythagoras","a² + b² = c²","c is the hypotenuse of a right triangle"],
["math","Arithmetic progression","nth term = a + (n − 1)d; Sₙ = n/2 × (2a + (n − 1)d)","a = first term, d = common difference"],
["math","Quadratic","If x² − (p + q)x + pq = 0 then x = p or x = q","Sum of roots = p + q, product = pq"],
["math","Slope","m = (y₂ − y₁) ÷ (x₂ − x₁)","Gradient of a line through two points"],
["math","Distance between points","d = √[(x₂ − x₁)² + (y₂ − y₁)²]","Pythagoras on the coordinate plane"],
["math","Probability","P(event) = favourable outcomes ÷ total outcomes","Always between 0 and 1"],
["physics","Speed","v = d ÷ t","m/s when d in metres and t in seconds"],
["physics","Density","ρ = m ÷ V","g/cm³ or kg/m³"],
["physics","Newton's second law","F = m × a","Force in newtons (N)"],
["physics","Weight","W = m × g","g ≈ 10 m/s² in these quizzes"],
["physics","Pressure","P = F ÷ A","Pascal (Pa) = N/m²"],
["physics","Work and power","W = F × d; P = W ÷ t","Joule (J) and watt (W)"],
["physics","Ohm's law","V = I × R","Volts, amperes, ohms"],
["physics","Momentum","p = m × v","kg m/s"],
["physics","Equation of motion","v = u + at","u = initial velocity"],
["physics","Kinetic energy","KE = ½ m v²","Joules"],
["physics","Heat energy","Q = m × c × ΔT","c of water ≈ 4200 J/kg°C"],
["chemistry","Moles","n = mass ÷ molar mass","Molar mass in g/mol"],
["chemistry","Gas volume at STP","V = n × 22.4 L","One mole of any gas"],
["chemistry","Atomic structure","Neutrons = mass number − atomic number","Neutral atom: electrons = protons"],
["chemistry","pH scale","pH = −log₁₀[H⁺]; pH + pOH = 14","Below 7 acidic, above 7 basic"],
["cs","Binary to decimal","Add the powers of 2 where the bit is 1","1011₂ = 8 + 2 + 1 = 11"],
["cs","Storage units","1 byte = 8 bits; 1 KB = 1024 bytes","1 MB = 1024 KB"],
["cs","Bit patterns","n bits give 2ⁿ values; largest unsigned = 2ⁿ − 1","8 bits: 0 to 255"],
["cs","Logic gates","AND: 1 only if both are 1; OR: 1 if either is 1; XOR: 1 if they differ","Applied bit by bit"],
["cs","Binary search","Worst-case steps = ⌈log₂(n + 1)⌉","The list must be sorted"],
["cs","IPv4 subnet","Usable hosts = 2^(32 − prefix) − 2","Prefix is the number after /"]];
var cur="all",q="",list=document.getElementById("list"),chips=document.getElementById("chips");
function draw(){chips.replaceChildren.apply(chips,[["all","All"]].concat(Object.keys(S).map(function(k){return[k,S[k].name];})).map(function(c){return h("button",{class:"chip"+(cur===c[0]?" on":""),type:"button","aria-pressed":cur===c[0],onclick:function(){cur=c[0];draw();}},c[1]);}));
var r=F.filter(function(f){return(cur==="all"||f[0]===cur)&&(f[1]+f[2]+f[3]).toLowerCase().indexOf(q)>=0;});
list.replaceChildren.apply(list,r.length?r.map(function(f){return h("div",{class:"card"},h("h3",{},f[1]),h("div",{class:"formula"},f[2]),h("p",{class:"muted"},f[3]),h("a",{href:"subjects.html"},S[f[0]].name));}):[h("p",{},"No formulas match. Try a different word or clear the filter.")]);}
document.getElementById("s").addEventListener("input",function(){q=this.value.toLowerCase().trim();draw();});draw();})();
