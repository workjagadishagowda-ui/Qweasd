# New articles: software consulting and government contracting.
# Each body uses the same building blocks as the original articles:
# intro <p>, <h3> sections, <div class="case"> worked example, <div class="money"> tables, checklist <ul>, source links.

POSTS = [
dict(
slug="ffp-software-revenue", sector="Software consulting", topic="Revenue recognition",
title="Fixed-price software project: when is the revenue earned?",
deck="Recognize a $600,000 firm-fixed-price build as the work progresses, not when each milestone invoice goes out.",
body="""<p>A software consulting firm signs a $600,000 firm-fixed-price (FFP) contract to build a case-management system for a state agency. It invoices $150,000 at each of four milestones. At the end of the first quarter it has delivered the first milestone and spent $180,000 of an estimated $480,000 total cost. Booking revenue only when invoices go out would show $150,000. Under GAAP, the answer is different.</p>
<h3>Accounting guidance</h3><p>Under ASC 606, revenue on a custom build is often recognized over time. That applies when the software has no alternative use to the developer and the contract gives an enforceable right to payment for work completed to date. Government contracts commonly provide that right through their termination-for-convenience terms. Many firms measure progress with the cost-to-cost method: costs incurred to date divided by total estimated costs. Under FAR 16.202, an FFP price does not change with the contractor’s actual costs, so every overrun comes out of the margin.</p>
<div class="case"><b>Worked example · Quarter 1</b><p>Progress is $180,000 ÷ $480,000 = 37.5%. Revenue to date is 37.5% × $600,000 = $225,000. The firm has invoiced $150,000, so the other $75,000 is a contract asset (unbilled revenue) on the balance sheet. If it had invoiced more than it had earned, the excess would be a contract liability (deferred revenue).</p></div>
<div class="money"><table><thead><tr><th>Quarter 1 profit and loss</th><th>Amount</th></tr></thead><tbody>
<tr><td>Contract revenue (37.5% of $600,000)</td><td>$225,000</td></tr>
<tr><td>Cost of revenue: labor, subcontractors, licenses</td><td>($180,000)</td></tr>
<tr class="total"><td>Gross profit (20%)</td><td>$45,000</td></tr>
<tr><td colspan="2" class="lead">Balance sheet at quarter end</td></tr>
<tr><td>Accounts receivable (milestone 1 invoice, unpaid)</td><td>$150,000</td></tr>
<tr><td>Contract asset (earned but not yet invoiced)</td><td>$75,000</td></tr>
</tbody></table></div>
<h3>When the estimate changes</h3><p>Update the total cost estimate every period. Suppose that by the end of quarter 2 the firm has spent $330,000 in total and now expects the project to cost $550,000. Progress becomes 60%, so cumulative revenue is $360,000. Quarter 2 revenue is $360,000 − $225,000 = $135,000 against $150,000 of quarter 2 cost: a $15,000 gross loss for the quarter. The whole effect of the new estimate is recorded in the period it changes. If the estimated total cost ever exceeds the $600,000 price, the entire expected loss is generally recorded right away.</p>
<div class="money"><table><thead><tr><th>Cumulative view</th><th>Q1</th><th>Q2</th><th>To date</th></tr></thead><tbody>
<tr><td>Revenue</td><td>$225,000</td><td>$135,000</td><td>$360,000</td></tr>
<tr><td>Cost of revenue</td><td>($180,000)</td><td>($150,000)</td><td>($330,000)</td></tr>
<tr class="total"><td>Gross profit</td><td>$45,000</td><td>($15,000)</td><td>$30,000</td></tr>
</tbody></table></div>
<h3>Bookkeeping checklist</h3><ul><li>Keep an estimate of the cost to complete each contract, reviewed and signed off by the project manager every month.</li><li>Leave out costs that do not reflect progress, such as licenses bought but not yet used on the project.</li><li>Each period, check that invoiced amounts plus the contract asset equal cumulative revenue, or that invoiced amounts minus the contract liability do.</li><li>Leave change orders out of the contract price until the modification is approved.</li></ul>
<p class="sources"><a href="https://www.acquisition.gov/far/16.202-1">FAR 16.202-1 · Firm-fixed-price contracts ↗</a><a href="https://asc.fasb.org/">FASB Accounting Standards Codification · Topic 606 ↗</a></p>"""),

dict(
slug="time-and-materials-billing", sector="Software consulting", topic="T&M billing",
title="Time-and-materials billing: from timesheets to the invoice",
deck="Turn approved hours into a T&M invoice and see how much of each hourly rate is cost and how much is profit.",
body="""<p>A firm provides a senior developer and a developer to a federal agency under a time-and-materials (T&amp;M) task order. In March they work 320 and 480 approved hours. The firm also buys $3,000 of software licenses that the task order lists as materials. Before the invoice goes out, the bookkeeper has to tie three things together: timesheets, contract rates and the ceiling.</p>
<h3>Contract and accounting guidance</h3><p>Under FAR 16.601, T&amp;M labor is billed at fixed hourly rates that already include wages, overhead, general and administrative (G&amp;A) expense and profit. Materials are generally billed at cost, with no profit. Every T&amp;M contract also has a ceiling price, and the contractor works past it at its own risk. Under ASC 606, firms usually recognize T&amp;M revenue as they invoice, because the hourly invoice matches the value of the work done. This is the “right to invoice” practical expedient.</p>
<div class="money"><table><thead><tr><th>March invoice</th><th>Hours</th><th>Rate</th><th>Amount</th></tr></thead><tbody>
<tr><td>Senior developer</td><td>320</td><td>$165</td><td>$52,800</td></tr>
<tr><td>Developer</td><td>480</td><td>$120</td><td>$57,600</td></tr>
<tr><td>Materials at cost (licenses)</td><td></td><td></td><td>$3,000</td></tr>
<tr class="total"><td>Total invoice</td><td></td><td></td><td>$113,400</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · where the margin comes from</b><p>The senior developer is paid $70 an hour and the developer $50, so March direct labor costs $22,400 + $24,000 = $46,400. With the $3,000 of materials, direct costs are $49,400 and the contribution before indirect costs is $64,000. The senior developer’s rate is 2.36 times wages ($165 ÷ $70). That multiplier, often called the wrap rate, has to cover fringe benefits, overhead, G&amp;A and profit. With fringe at 30%, overhead at 40% and G&amp;A at 15%, the fully burdened cost is $70 × 1.30 × 1.40 × 1.15 = $146.51 an hour. That leaves $18.49, about 11% of the rate, as profit.</p></div>
<h3>Month-end cut-off</h3><p>Hours worked in March belong to March, even if the invoice goes out on April 5. Record the $113,400 as March revenue with an unbilled receivable, then move it to accounts receivable when the invoice is issued. Without that entry, March looks like a loss month and April looks unusually profitable.</p>
<h3>Bookkeeping checklist</h3><ul><li>Reconcile approved timesheet hours to the invoice by employee and labor category.</li><li>Check that each person meets the qualifications for the labor category you bill them under.</li><li>Track the amount billed to date against the ceiling every month, and warn the contracting officer well before you reach it.</li><li>Keep supplier invoices for materials billed at cost, and do not add a markup.</li></ul>
<p class="sources"><a href="https://www.acquisition.gov/far/16.601">FAR 16.601 · Time-and-materials contracts ↗</a></p>"""),

dict(
slug="subcontract-agreements", sector="Software consulting", topic="Subcontracts",
title="Prime or sub: how a subcontract shows up in the books",
deck="Follow one $1 million task order through the prime contractor’s P&L and the subcontractor’s P&L.",
body="""<p>A small-business prime contractor wins a $1,000,000 small-business set-aside task order for software development. It brings in a subcontractor (a “sub-K”) to do the testing. Over the year the subcontractor invoices the prime $280,000, and the prime invoices the government the full $1,000,000. The same work then shows up in two sets of books.</p>
<h3>Accounting and contract guidance</h3><p>ASC 606 asks whether the prime is the principal, controlling the service before the customer receives it, or an agent. A prime that is responsible to the government for the whole deliverable, directs the sub’s work and bears the delivery risk is generally the principal. It reports the full $1,000,000 as revenue and records the sub’s charges as cost of revenue. Set-aside contracts add a limit under FAR 52.219-14. For services, the prime may not pay more than 50% of the amount the government pays it to subcontractors that are not similarly situated small businesses. The subcontract must also carry the required flow-down clauses from the prime contract, and some contracts need the contracting officer’s consent under FAR 44.2 before the subcontract is awarded.</p>
<div class="money"><table><thead><tr><th>Profit and loss for the year</th><th>Prime</th><th>Subcontractor</th></tr></thead><tbody>
<tr><td>Contract revenue</td><td>$1,000,000</td><td>$280,000</td></tr>
<tr><td>Subcontract costs</td><td>($280,000)</td><td>—</td></tr>
<tr><td>Direct labor</td><td>($390,000)</td><td>($170,000)</td></tr>
<tr class="total"><td>Gross profit</td><td>$330,000</td><td>$110,000</td></tr>
<tr><td>Gross margin</td><td>33%</td><td>39%</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · the 50% limit and cut-off</b><p>Subcontract costs are $280,000 ÷ $1,000,000 = 28% of what the government paid, comfortably below the 50% limit. Track this from the start, because the limit applies across the period of performance and adding scope late in the year can push you over it. At year end the sub has finished $30,000 of December testing but has not yet invoiced it. The prime accrues the $30,000 as a cost in December. A pay-when-paid clause changes when cash goes out, not when the expense is recorded.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Keep the signed subcontract, its flow-down clauses and any consent from the contracting officer in the contract file.</li><li>Before paying, match each sub invoice to approved hours or accepted deliverables and to the rates in the subcontract.</li><li>Accrue costs for work the sub has done but not yet invoiced at each month end.</li><li>Report the subcontracting percentage to management every quarter, alongside the contract’s revenue and margin.</li></ul>
<p class="sources"><a href="https://www.acquisition.gov/far/52.219-14">FAR 52.219-14 · Limitations on subcontracting ↗</a><a href="https://www.acquisition.gov/far/subpart-44.2">FAR subpart 44.2 · Consent to subcontracts ↗</a></p>"""),

dict(
slug="government-contractor-pl", sector="Government contracts", topic="Financial reporting",
title="How a government contractor’s P&L is laid out",
deck="Group costs into direct, indirect and unallowable so your financial statements and your billing rates agree.",
body="""<p>A software contractor with $5 million of revenue works under fixed-price, T&amp;M and cost-plus contracts. A standard P&amp;L with lines like “salaries” and “rent” cannot tell it what its indirect rates are, or whether a cost-plus invoice is right. Government contractors usually lay out the P&amp;L the way their cost accounting works. Direct costs come first, then the indirect cost pools, and unallowable costs are kept on a separate line.</p>
<h3>Cost accounting guidance</h3><p>FAR Part 31 sets out which costs can be charged to government contracts. FAR 31.201-6 requires unallowable costs to be identified and excluded from billings, proposals and rate calculations. A common structure has three indirect pools. Fringe covers benefits and payroll taxes. Overhead covers costs that support project work, such as project tools and team leads’ time on non-project work. G&amp;A covers running the company. Pools and allocation bases vary by firm, so choose them deliberately, apply them consistently and write them down.</p>
<div class="money"><table><thead><tr><th>Profit and loss for the year</th><th>Amount</th></tr></thead><tbody>
<tr><td colspan="2" class="lead">Revenue by contract type</td></tr>
<tr class="sub"><td>Firm-fixed-price</td><td>$1,200,000</td></tr>
<tr class="sub"><td>Time-and-materials</td><td>$2,300,000</td></tr>
<tr class="sub"><td>Cost-plus-fixed-fee</td><td>$1,500,000</td></tr>
<tr class="total"><td>Total revenue</td><td>$5,000,000</td></tr>
<tr><td colspan="2" class="lead">Direct costs</td></tr>
<tr class="sub"><td>Direct labor</td><td>($1,600,000)</td></tr>
<tr class="sub"><td>Subcontracts</td><td>($900,000)</td></tr>
<tr class="sub"><td>Other direct costs (travel, licenses)</td><td>($150,000)</td></tr>
<tr class="total"><td>Gross profit after direct costs</td><td>$2,350,000</td></tr>
<tr><td colspan="2" class="lead">Indirect cost pools</td></tr>
<tr class="sub"><td>Fringe</td><td>($480,000)</td></tr>
<tr class="sub"><td>Overhead</td><td>($560,000)</td></tr>
<tr class="sub"><td>General and administrative (G&amp;A)</td><td>($820,000)</td></tr>
<tr><td>Unallowable costs</td><td>($40,000)</td></tr>
<tr class="total"><td>Operating profit (9%)</td><td>$450,000</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · rates from the ledger</b><p>This is simplified: in practice, fringe on indirect labor is carried into the overhead and G&amp;A pools. Total labor is $2,000,000: $1,600,000 direct and $400,000 indirect. The fringe rate is $480,000 ÷ $2,000,000 = 24%. The overhead rate is $560,000 ÷ $1,600,000 of direct labor = 35%. G&amp;A is spread over total cost input, which is all direct costs plus fringe and overhead: $2,650,000 + $480,000 + $560,000 = $3,690,000. That gives a G&amp;A rate of $820,000 ÷ $3,690,000 = 22.2%. The $40,000 of unallowable costs stays out of every pool, so it never reaches a government invoice.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Map every general ledger account to a direct cost type, one indirect pool, or unallowable.</li><li>Reconcile the labor distribution (hours by contract and by indirect activity) to the payroll register every pay period.</li><li>Compare actual year-to-date rates with your billing rates every quarter, and investigate big gaps.</li><li>Show revenue and gross profit by contract type, so management can see which kinds of work earn the margin.</li></ul>
<p class="sources"><a href="https://www.acquisition.gov/far/part-31">FAR Part 31 · Contract cost principles and procedures ↗</a><a href="https://www.acquisition.gov/far/31.201-6">FAR 31.201-6 · Accounting for unallowable costs ↗</a></p>"""),

dict(
slug="cost-plus-fixed-fee", sector="Government contracts", topic="Cost-type billing",
title="Cost-plus-fixed-fee: billing on provisional rates",
deck="Bill a CPFF contract during the year at provisional rates, then settle up once your actual indirect rates are known.",
body="""<p>A contractor holds a cost-plus-fixed-fee (CPFF) contract to modernize a federal agency’s legacy software. The contract has $2,000,000 of estimated cost and a $140,000 fixed fee (7%). The final indirect rates won’t be known until after year end, so during the year the contractor invoices using provisional rates the government has approved.</p>
<h3>Contract guidance</h3><p>Under FAR 16.306, the fee is set at the start and does not go up or down with actual cost. Only a change in the work can change it. The government reimburses allowable costs under the payment clause in FAR 52.216-7. Interim invoices use provisional billing rates. Within six months after its fiscal year ends, the contractor submits a final indirect cost rate proposal. Any gap between provisional and final rates is then billed or refunded. Under the Limitation of Cost clause, the contractor must notify the contracting officer when it expects costs over the next 60 days to exceed 75% of the estimated cost.</p>
<div class="money"><table><thead><tr><th>Costs billed for the year</th><th>Provisional</th><th>Actual</th></tr></thead><tbody>
<tr><td>Direct labor</td><td>$700,000</td><td>$700,000</td></tr>
<tr><td>Overhead (40% provisional, 43% actual)</td><td>$280,000</td><td>$301,000</td></tr>
<tr><td>Other direct costs</td><td>$20,000</td><td>$20,000</td></tr>
<tr class="total"><td>Total cost</td><td>$1,000,000</td><td>$1,021,000</td></tr>
<tr><td>Fixed fee earned (50% of $140,000)</td><td>$70,000</td><td>$70,000</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · the year-end true-up</b><p>The contractor invoiced $1,000,000 of cost plus $70,000 of fee, billing fee in proportion to the 50% of estimated cost spent so far. Actual overhead came in at 43%, so it under-billed $21,000 of allowable overhead. If it expects to recover that amount, it records revenue on the actual cost and books the $21,000 as an unbilled receivable until rates are settled. The fee stays at $140,000 in total: higher costs do not earn extra fee, which is why overruns reduce the margin on a CPFF contract. If actual rates had come in below provisional rates, the difference would be a liability to the government.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Keep the government’s letter that sets the provisional billing rates, and apply exactly those rates on invoices.</li><li>Calculate actual rates every quarter, and ask for revised provisional rates if the gap is large.</li><li>Track costs incurred against the funded amount and the 75% notice threshold.</li><li>Leave unallowable costs out of both interim invoices and the final rate proposal.</li></ul>
<p class="sources"><a href="https://www.acquisition.gov/far/16.306">FAR 16.306 · Cost-plus-fixed-fee contracts ↗</a><a href="https://www.acquisition.gov/far/52.216-7">FAR 52.216-7 · Allowable cost and payment ↗</a></p>"""),

dict(
slug="unallowable-costs", sector="Government contracts", topic="Cost accounting",
title="Unallowable costs: what to pull out of your G&A pool",
deck="Find the interest, entertainment, alcohol and lobbying costs hiding in G&A before they inflate the rates you bill.",
body="""<p>A contractor’s G&amp;A pool shows $820,000 at year end. During review, the controller finds costs that FAR does not allow, booked to accounts like “Bank charges,” “Business development” and “Professional fees.” Left in the pool, they raise the G&amp;A rate on every cost-plus invoice and on the final rate proposal.</p>
<h3>Cost accounting guidance</h3><p>FAR 31.201-6 requires contractors to identify unallowable costs and exclude them from billings and proposals, along with any costs directly associated with them, such as staff time spent on a lobbying effort. Including expressly unallowable costs in a final indirect cost rate proposal can lead to penalties under FAR 42.709. The costs are still real business expenses, so they stay in the P&amp;L, in their own accounts.</p>
<div class="money"><table><thead><tr><th>Found in the G&amp;A pool</th><th>FAR reference</th><th>Amount</th></tr></thead><tbody>
<tr><td>Interest on the bank line of credit</td><td>31.205-20</td><td>$18,000</td></tr>
<tr><td>Lobbying firm retainer</td><td>31.205-22</td><td>$10,000</td></tr>
<tr><td>Sports tickets for prospective clients</td><td>31.205-14</td><td>$4,000</td></tr>
<tr><td>Wine at client dinners</td><td>31.205-51</td><td>$1,200</td></tr>
<tr><td>IRS late-filing penalty</td><td>31.205-15</td><td>$800</td></tr>
<tr class="total"><td>Moved to unallowable accounts</td><td></td><td>$34,000</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · effect on the rate</b><p>With a total cost input base of $3,690,000, the G&amp;A rate including these items is $820,000 ÷ $3,690,000 = 22.2%. After moving $34,000 out, it is $786,000 ÷ $3,690,000 = 21.3%. On a cost-plus contract with $1,000,000 of total cost input, the higher rate would have overbilled the government by about $9,200, money the contractor would have to refund once rates were audited.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Create separate unallowable accounts next to each indirect pool, so the P&amp;L still shows every cost.</li><li>Give expense approvers a short list of costs that are always unallowable, and code them correctly when they are entered.</li><li>Review pool accounts every quarter, not just at year end.</li><li>Leave unallowable costs out of billing rate calculations and the final indirect cost rate proposal, and keep a schedule showing how you did it.</li></ul>
<p class="sources"><a href="https://www.acquisition.gov/far/31.201-6">FAR 31.201-6 · Accounting for unallowable costs ↗</a><a href="https://www.acquisition.gov/far/31.205-14">FAR 31.205-14 · Entertainment costs ↗</a></p>"""),
]
