// HUD-1 settlement statement calculator: buyer and seller columns, prorations and a cash proof.
// Conventions: 365-day year, the buyer owns the day of closing, property taxes are paid in arrears.
(()=>{
const $=id=>document.getElementById(id),fmt=new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'}),usd=v=>fmt.format(v)
const r2=v=>Math.round((v+Number.EPSILON)*100)/100
const F=[
['h_close','Closing date','2026-09-18','date'],
['h_price','Contract sales price ($)',640000],
['h_earnest','Earnest money deposit ($)',20000],
['h_loan','New loan amount ($)',480000],
['h_rate','Loan interest rate (%)',7,'rate'],
['h_bcost','Buyer closing costs, excluding prepaid interest ($)',19600],
['h_comm','Broker commission (% of price)',5,'rate'],
['h_scost','Other seller closing costs ($)',4380],
['h_payoff','Seller loan payoffs ($)',354250.25],
['h_credit','Seller credit for repairs ($)',5000],
['h_tax','Annual property tax, unpaid ($)',9600],
['h_rent','Rent collected by seller for closing month ($)',5400],
['h_dep','Tenant security deposits held by seller ($)',7150],
['h_util','Utility bill prepaid by seller ($)',720],
['h_us','Prepaid bill covers from','2026-07-01','date'],
['h_ue','Prepaid bill covers through','2026-09-30','date']]
$('hudFields').innerHTML=F.map(([k,l,v,t])=>'<label>'+l+'<input id="'+k+'" required '+(t==='date'?'type="date"':'type="number" min="0" step="'+(t==='rate'?'0.001':'0.01')+'"'+(t==='rate'?' max="100"':''))+' value="'+v+'"></label>').join('')
const inputs=F.map(([k])=>$(k))
const day=s=>{const [y,m,d]=s.split('-').map(Number);return Date.UTC(y,m-1,d)/864e5}
const row=(n,l,v,cls='')=>'<tr'+(cls?' class="'+cls+'"':'')+'><td>'+n+'</td><td>'+l+'</td><td>'+usd(v)+'</td></tr>'
function calc(){
if(inputs.some(x=>!x.validity.valid||x.value==='')){$('hudOut').innerHTML='<p class="note">Check the highlighted fields: use nonnegative amounts, rates from 0 to 100% and valid dates.</p>';return}
const v=Object.fromEntries(F.map(([k],i)=>[k,inputs[i].type==='date'?inputs[i].value:inputs[i].valueAsNumber]))
const c=day(v.h_close),cd=new Date(c*864e5),Y=cd.getUTCFullYear(),M=cd.getUTCMonth()
const monthDays=new Date(Date.UTC(Y,M+1,0)).getUTCDate(),buyerDaysInMonth=monthDays-cd.getUTCDate()+1
const yearDays=(Date.UTC(Y+1,0,1)-Date.UTC(Y,0,1))/864e5,sellerTaxDays=c-Date.UTC(Y,0,1)/864e5
const us=day(v.h_us),ue=day(v.h_ue),utilDays=ue-us+1,utilBuyerDays=Math.max(0,Math.min(ue,ue)-Math.max(us,c)+1)
if(utilDays<1){$('hudOut').innerHTML='<p class="note">The prepaid bill must end on or after the day it starts.</p>';return}
const interest=r2(v.h_loan*v.h_rate/100/yearDays*buyerDaysInMonth)
const taxes=r2(v.h_tax/yearDays*sellerTaxDays),rent=r2(v.h_rent*buyerDaysInMonth/monthDays),util=r2(v.h_util*utilBuyerDays/utilDays)
const buyer1400=r2(v.h_bcost+interest),comm=r2(v.h_price*v.h_comm/100),seller1400=r2(comm+v.h_scost)
const b120=r2(v.h_price+buyer1400+util),b220=r2(v.h_earnest+v.h_loan+v.h_credit+v.h_dep+rent+taxes),b303=r2(b120-b220)
const s420=r2(v.h_price+util),s520=r2(seller1400+v.h_payoff+v.h_credit+v.h_dep+rent+taxes),s603=r2(s420-s520)
const cashIn=r2(Math.max(b303,0)+v.h_earnest+v.h_loan+Math.max(-s603,0)),cashOut=r2(Math.max(s603,0)+v.h_payoff+buyer1400+seller1400+Math.max(-b303,0))
const end=new Date((c-1)*864e5).toISOString().slice(5,10).replace('-','/')
$('hudOut').innerHTML='<div class="hud-cols"><div class="money"><table><thead><tr><th colspan="2">J. Borrower (buyer)</th><th>Amount</th></tr></thead><tbody>'+
row(101,'Contract sales price',v.h_price)+row(103,'Settlement charges to borrower (line 1400)',buyer1400)+row(106,'Utility paid by seller in advance, buyer’s '+utilBuyerDays+' days',util)+
row(120,'Gross amount due from borrower',b120,'total')+row(201,'Deposit or earnest money',v.h_earnest)+row(202,'Principal amount of new loan',v.h_loan)+row(204,'Seller credit for repairs',v.h_credit)+row(205,'Tenant security deposits',v.h_dep)+row(206,'Rent collected by seller, buyer’s '+buyerDaysInMonth+' of '+monthDays+' days',rent)+row(211,'Property taxes 01/01–'+end+' ('+sellerTaxDays+' days)',taxes)+
row(220,'Total paid by or for borrower',b220,'total')+row(303,b303>=0?'Cash from borrower':'Cash to borrower',Math.abs(b303),'grand')+
'</tbody></table></div><div class="money"><table><thead><tr><th colspan="2">K. Seller</th><th>Amount</th></tr></thead><tbody>'+
row(401,'Contract sales price',v.h_price)+row(406,'Utility paid by seller in advance, buyer’s '+utilBuyerDays+' days',util)+row(420,'Gross amount due to seller',s420,'total')+
row(502,'Settlement charges to seller (line 1400)',seller1400)+row(504,'Payoff of seller’s loans',v.h_payoff)+row(506,'Seller credit for repairs',v.h_credit)+row(507,'Tenant security deposits',v.h_dep)+row(508,'Rent for buyer’s days',rent)+row(511,'Property taxes 01/01–'+end,taxes)+
row(520,'Total reduction in amount due seller',s520,'total')+row(603,s603>=0?'Cash to seller':'Cash from seller',Math.abs(s603),'grand')+
'</tbody></table></div></div><p class="hud-proof '+(cashIn===cashOut?'ok':'bad')+'">Settlement agent’s proof: cash in '+usd(cashIn)+' (buyer’s cash, earnest money and loan) = cash out '+usd(cashOut)+' (seller, payoffs and both sides’ charges). '+(cashIn===cashOut?'Balanced.':'Out of balance.')+'</p>'+
'<p class="note">Prepaid interest '+usd(interest)+' = '+usd(v.h_loan)+' × '+v.h_rate+'% ÷ '+yearDays+' × '+buyerDaysInMonth+' days, included in line 1400. Seller charges include the '+usd(comm)+' broker commission. Credits between buyer and seller appear on both sides and cancel out in the proof.</p>'}
inputs.forEach(x=>x.addEventListener('input',calc))
$('hudReset').onclick=()=>{F.forEach(([k,,d],i)=>inputs[i].value=d);calc()}
calc()})()
