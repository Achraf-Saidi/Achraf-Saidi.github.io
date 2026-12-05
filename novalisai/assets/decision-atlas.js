/* Synthetic case. EUR, annual hours, three-year horizon. No client data. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;else root.NovalisDecision=api})(typeof globalThis!=="undefined"?globalThis:this,function(){
"use strict";
const projects=[
{id:"A",cost:3500,annual:600,hours:0,requires:[],exclusive:[],risk:"low"},
{id:"B",cost:5000,annual:1200,hours:536,requires:["A"],exclusive:["F"],risk:"low"},
{id:"C",cost:4500,annual:900,hours:288,requires:["A"],exclusive:["F"],risk:"medium"},
{id:"D",cost:3000,annual:600,hours:216,requires:["A"],exclusive:["F"],risk:"low"},
{id:"E",cost:6500,annual:1800,hours:360,requires:["A"],exclusive:[],risk:"medium"},
{id:"F",cost:22000,annual:4000,hours:1040,requires:["A"],exclusive:["B","C","D"],risk:"high"}];
const rate=.08, ramp=[.6,1,1], hourly=45;
function evaluate(ids,adoption=.6){
if(!Number.isFinite(adoption)||adoption<0||adoption>1)throw new RangeError("Invalid adoption");
const selected=projects.filter(p=>ids.includes(p.id)),set=new Set(ids);
if(selected.length!==set.size||ids.length!==set.size)throw new Error("Unknown or duplicate project");
if(selected.some(p=>p.requires.some(x=>!set.has(x))||p.exclusive.some(x=>set.has(x))))return null;
const initial=selected.reduce((s,p)=>s+p.cost,0),annual=selected.reduce((s,p)=>s+p.annual,0),hours=selected.reduce((s,p)=>s+p.hours,0);
const flows=ramp.map(r=>hours*hourly*adoption*r-annual);
const npv=flows.reduce((s,x,i)=>s+x/Math.pow(1+rate,i+1),-initial);
return {ids:selected.map(p=>p.id),initial,annual,hours,flows,npv,steady:flows[2]};
}
function optimize(budget,adoption=.6,allowERP=true){
if(!Number.isFinite(budget)||budget<0)throw new RangeError("Invalid budget");
let candidates=[];for(let mask=0;mask<2**projects.length;mask++){const ids=projects.filter((_,i)=>mask&(1<<i)).map(p=>p.id);if(!allowERP&&ids.includes("F"))continue;const p=evaluate(ids,adoption);if(p&&p.initial<=budget)candidates.push(p)}
candidates.sort((a,b)=>b.npv-a.npv||a.initial-b.initial||a.ids.join("").localeCompare(b.ids.join("")));
return {best:candidates[0],alternatives:candidates.slice(1,4),count:candidates.length};
}
return {projects,rate,ramp,hourly,evaluate,optimize};
});
