import { tools } from "./tools.config";
type Input = Record<string, unknown>;
const num=(input:Input,key:string)=>{const value=Number(input[key]);if(!Number.isFinite(value)||value<0)throw new Error(`${key} must be a non-negative number.`);return value;};
const bool=(input:Input,key:string)=>input[key]===true||input[key]==="true"||input[key]===1;
const clamp=(v:number,min:number,max:number)=>Math.min(max,Math.max(min,v));
const round=(v:number,digits=2)=>Number(v.toFixed(digits));
const pct=(a:number,b:number)=>b===0?0:round(a/b*100,1);
const scale=(input:Input,key:string)=>{const v=num(input,key);if(v<1||v>5)throw new Error(`${key} must be between 1 and 5.`);return v;};
export function runDomainTool(key:string,input:Input){
  if(!tools.some(tool=>tool.key===key))throw new Error("Unknown tool.");
  switch(key){
    case "attendance_rate": {
      const enrolled=num(input,"enrolledLearners"); const present=num(input,"presentToday"); const absent=num(input,"absentToday"); const threshold=clamp(num(input,"riskThresholdPct"),0,100);
      if(present+absent>enrolled) throw new Error("Present plus absent cannot exceed enrolled learners.");
      const rate=pct(present,present+absent);
      return {attendancePct:rate,present,absent,notMarked:Math.max(0,enrolled-present-absent),riskFlag:rate<threshold,cohortStatus:rate<threshold?"Follow-up required":"On track"};
    }
    default: throw new Error("Tool is not implemented.");
  }
}
