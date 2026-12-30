const el=id=>document.getElementById(id),fmt=new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'}),usd=v=>fmt.format(v)
function fields(id,items){el(id).innerHTML=items.map(([key,label,v,max=100000000,min=0,step='0.01'])=>'<label>'+label+'<input type="number" required id="'+key+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+v+'"></label>').join('');return items.map(([k])=>el(k))}
const rents=fields('rentFields',[['gross','Scheduled rent ($)',6000],['vac','Vacancy (%)',5,100],['other','Other income ($)',100],['cost','Operating costs ($)',1900],['debt','Debt service ($)',2100,1000000000],['cash','Cash invested ($)',90000]])
const loans=fields('loanFields',[['principal','Loan amount ($)',320000,100000000,1],['rate','Annual rate (%)',6.5,100,0,'0.001'],['years','Term (years)',30,50,1,1],['extra','Extra per month ($)',0]])
let schedule=[]
function rental(){
if(rents.some(x=>!x.validity.valid)){el('rental').textContent='Check the highlighted fields. Use nonnegative amounts and 0–100% vacancy.';return}
const [g,v,o,c,d,k]=rents.map(x=>x.valueAsNumber),noi=g*(1-v/100)+o-c,flow=noi-d
el('rental').innerHTML='Monthly cash flow<strong>'+usd(flow)+'</strong><div>Monthly NOI <b>'+usd(noi)+'</b></div><div>Annual cash flow <b>'+usd(flow*12)+'</b></div><div>Cash-on-cash return <b>'+(k?(flow*1200/k).toFixed(2)+'%':'Not applicable')+'</b></div>'}
function amortize(p,rate,years,extra){
let m=years*12,r=rate/1200,pmt=r?p*r/-Math.expm1(-m*Math.log1p(r)):p/m,balance=p,interest=0,rows=[]
for(let i=1;i<=m&&balance>0;i++){
let fee=balance*r,paid=i===m?balance:Math.min(balance,pmt+extra-fee)
if(balance-paid<1e-7)paid=balance
balance-=paid;interest+=fee;rows.push([i,paid+fee,paid,fee,balance])}
return {rows,interest,pmt}}
function calc(){
let invalid=loans.some(x=>!x.validity.valid)
el('feedback').textContent='';el('csv').disabled=el('apply').disabled=invalid
if(invalid){el('loan').textContent='Check the highlighted fields. Use a positive loan, a rate from 0 to 100% and 1–50 whole years.';el('rows').innerHTML='';schedule=[];return}
let {rows,interest,pmt}=amortize(...loans.map(x=>x.valueAsNumber));schedule=rows
el('loan').innerHTML='First payment including extra<strong>'+usd(rows[0][1])+'</strong><div>Scheduled payment <b>'+usd(pmt)+'</b></div><div>Total interest <b>'+usd(interest)+'</b></div><div>Paid off in <b>'+rows.length+' months</b></div>'
el('rows').innerHTML=rows.map(r=>'<tr>'+r.map((v,j)=>'<td>'+(j?usd(v):v)+'</td>').join('')+'</tr>').join('')}
el('csv').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['Month,Payment,Principal,Interest,Balance\r\n'+schedule.map(r=>r.map((v,j)=>j?v.toFixed(2):v).join(',')).join('\r\n')],{type:'text/csv'}));a.download='Finviora-Amortization.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)}
el('apply').onclick=()=>{el('debt').value=schedule[0][1].toFixed(2);rental();el('feedback').textContent='First payment copied to monthly debt service. Reapply after changing the loan.';el('rental').scrollIntoView({block:'center'})}
el('resetRent').onclick=()=>{rents.forEach(x=>x.value=x.defaultValue);el('feedback').textContent='';rental()}
el('loanFields').oninput=calc;el('rentFields').oninput=rental;rental();calc()
