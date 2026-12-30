# New articles: software consulting and government contracting.
# Each body uses the same building blocks as the original articles:
# intro <p>, <h3> sections, <div class="case"> worked example, <div class="money"> tables, checklist <ul>, source links.

POSTS = [
dict(
slug="hud-1-settlement-statement", sector="Real estate", topic="HUD-1 closing",
title="Reading a complex HUD-1: a fourplex sale with payoffs, prorations and tenant deposits",
deck="Walk line by line through a HUD-1 for a rental building sale, prove the cash, and record the closing in both the buyer’s and the seller’s books.",
body="""<p>An LLC buys a four-unit rental building for $640,000. Closing day is September 18, 2026. The seller has two loans to pay off, has already collected most of September’s rent, holds four tenants’ security deposits, owes this year’s property taxes, and agreed to a $5,000 roof credit. Every one of those items lands on the settlement statement, and every one needs a different journal entry. This walkthrough rebuilds the whole statement and then books it.</p>
<p>The HUD-1 was replaced by the Closing Disclosure for most consumer home loans in October 2015. It is still used for reverse mortgages, and many settlement agents use the HUD-1 or an ALTA settlement statement, which follows the same buyer-and-seller layout, for business-purpose and cash closings like this one. You can rerun every number below with the <a href="/tools#hud">HUD-1 settlement calculator</a>.</p>
<h3>How the HUD-1 is organized</h3><p>Page 1 has two columns. Section J, the borrower’s (buyer’s) transaction, adds up what the buyer owes (the 100 lines), subtracts what has been paid by or for the buyer (the 200 lines), and shows the cash the buyer brings on line 303. Section K, the seller’s transaction, adds up what the seller is owed (the 400 lines), subtracts what comes out of the seller’s proceeds (the 500 lines), and shows the seller’s cash on line 603. Page 2 itemizes the closing costs; its line 1400 totals feed line 103 for the buyer and line 502 for the seller.</p>
<p>Two rules make the statement readable. A credit to one party is a charge to the other: a $5,000 seller credit appears on line 204 for the buyer and on line 506 for the seller. And items the seller paid in advance raise the price (lines 106 and 406), while items the seller owes but hasn’t paid reduce it (the 210s and 510s).</p>
<h3>Step 1: the prorations</h3><p>This contract uses a 365-day year and gives the buyer the day of closing, so the seller owns September 1–17 (17 days) and the buyer owns September 18–30 (13 days). Local custom and the contract decide these conventions, so always check them.</p>
<div class="money"><table><thead><tr><th>Proration</th><th>Calculation</th><th>Amount</th></tr></thead><tbody>
<tr><td>Property taxes, paid in arrears (seller owes)</td><td>$9,600 ÷ 365 × 260 days (Jan 1–Sep 17)</td><td>$6,838.36</td></tr>
<tr><td>September rent already collected by seller</td><td>$5,400 × 13 ÷ 30 days</td><td>$2,340.00</td></tr>
<tr><td>Water and sewer bill prepaid by seller for Jul 1–Sep 30</td><td>$720 × 13 ÷ 92 days</td><td>$101.74</td></tr>
<tr><td>Buyer’s prepaid loan interest, Sep 18–30</td><td>$480,000 × 7% ÷ 365 × 13 days</td><td>$1,196.71</td></tr>
</tbody></table></div>
<p>Unit D’s $1,750 September rent hasn’t been paid, so it isn’t prorated. The buyer won’t credit the seller for rent nobody has collected; the contract should say who keeps it if the tenant pays later. The tenants’ security deposits aren’t a proration at all: they belong to the tenants, so the full $7,150 moves to the buyer, who now owes it back to them.</p>
<h3>Step 2: closing costs (page 2)</h3>
<div class="money"><table class="desc"><thead><tr><th>Line</th><th>Charge</th><th>Buyer</th><th>Seller</th></tr></thead><tbody>
<tr><td>700</td><td>Broker commission, 5% of $640,000, split $16,000 / $16,000</td><td>—</td><td>$32,000.00</td></tr>
<tr><td>801–804</td><td>Origination 1% $4,800, discount points 0.5% $2,400, appraisal $650, credit report $50</td><td>$7,900.00</td><td>—</td></tr>
<tr><td>901, 903</td><td>Prepaid interest $1,196.71; first-year hazard insurance $3,600</td><td>$4,796.71</td><td>—</td></tr>
<tr><td>1001, 1004</td><td>Escrow reserves: insurance 2 months $600, taxes 4 months $3,200</td><td>$3,800.00</td><td>—</td></tr>
<tr><td>1100</td><td>Settlement fee (buyer $1,200, seller $600); lender’s title policy $1,100; owner’s title policy $2,400</td><td>$2,300.00</td><td>$3,000.00</td></tr>
<tr><td>1200</td><td>Recording deed $150 and mortgage $200; transfer tax $1,280; recording releases $100</td><td>$350.00</td><td>$1,380.00</td></tr>
<tr><td>1300</td><td>Survey $900; property inspection $750</td><td>$1,650.00</td><td>—</td></tr>
<tr class="total"><td>1400</td><td>Total settlement charges</td><td>$20,796.71</td><td>$36,380.00</td></tr>
</tbody></table></div>
<h3>Step 3: page 1, both columns</h3>
<div class="money"><table><thead><tr><th>J. Buyer</th><th>Amount</th></tr></thead><tbody>
<tr><td>101 Contract sales price</td><td>$640,000.00</td></tr>
<tr><td>103 Settlement charges to borrower (line 1400)</td><td>$20,796.71</td></tr>
<tr><td>106 Water and sewer prepaid by seller, Sep 18–30</td><td>$101.74</td></tr>
<tr class="total"><td>120 Gross amount due from borrower</td><td>$660,898.45</td></tr>
<tr class="sub"><td>201 Earnest money</td><td>$20,000.00</td></tr>
<tr class="sub"><td>202 Principal amount of new loan</td><td>$480,000.00</td></tr>
<tr class="sub"><td>204 Seller credit for roof repairs</td><td>$5,000.00</td></tr>
<tr class="sub"><td>205 Tenant security deposits</td><td>$7,150.00</td></tr>
<tr class="sub"><td>206 September rent, Sep 18–30</td><td>$2,340.00</td></tr>
<tr class="sub"><td>211 County taxes, Jan 1–Sep 17</td><td>$6,838.36</td></tr>
<tr class="total"><td>220 Total paid by or for borrower</td><td>$521,328.36</td></tr>
<tr class="total"><td>303 Cash from borrower</td><td>$139,570.09</td></tr>
</tbody></table></div>
<div class="money"><table><thead><tr><th>K. Seller</th><th>Amount</th></tr></thead><tbody>
<tr><td>401 Contract sales price</td><td>$640,000.00</td></tr>
<tr><td>406 Water and sewer prepaid by seller, Sep 18–30</td><td>$101.74</td></tr>
<tr class="total"><td>420 Gross amount due to seller</td><td>$640,101.74</td></tr>
<tr class="sub"><td>502 Settlement charges to seller (line 1400)</td><td>$36,380.00</td></tr>
<tr class="sub"><td>504 Payoff of first mortgage, including $1,450.25 interest</td><td>$312,450.25</td></tr>
<tr class="sub"><td>505 Payoff of home equity line</td><td>$41,800.00</td></tr>
<tr class="sub"><td>506 Seller credit for roof repairs</td><td>$5,000.00</td></tr>
<tr class="sub"><td>507 Tenant security deposits</td><td>$7,150.00</td></tr>
<tr class="sub"><td>508 September rent, Sep 18–30</td><td>$2,340.00</td></tr>
<tr class="sub"><td>511 County taxes, Jan 1–Sep 17</td><td>$6,838.36</td></tr>
<tr class="total"><td>520 Total reduction in amount due seller</td><td>$411,958.61</td></tr>
<tr class="total"><td>603 Cash to seller</td><td>$228,143.13</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · proving the statement</b><p>The settlement agent balances the escrow account before anyone signs. Money in: the buyer’s $139,570.09, the $20,000 earnest money and the lender’s $480,000, a total of $639,570.09. Money out: $228,143.13 to the seller, $354,250.25 to the two lenders being paid off, $20,796.71 of buyer charges and $36,380.00 of seller charges, also $639,570.09. The roof credit, deposits, rent, taxes and water bill don’t appear in the proof, because each is a charge to one party and an equal credit to the other.</p></div>
<h3>Recording the purchase in the buyer’s books</h3><p>Start from the HUD-1, not the bank statement: the bank shows only the $139,570.09 wire, but the entry has to capture everything that changed hands. Under IRS Publication 551, the settlement fee, deed recording and survey are part of the property’s basis. The pre-purchase inspection is generally capitalized too, as a cost of acquiring the property. A repair credit given instead of a price cut reduces the basis. Costs of getting the loan (points, appraisal, credit report, lender’s title policy and recording the mortgage) are not part of the property’s basis. For a rental property they’re amortized over the life of the loan, and on GAAP financial statements they’re shown as a reduction of the loan balance. Land isn’t depreciable, so the cost is split using the assessor’s ratio, here 20% land.</p>
<div class="money"><table><thead><tr><th>Buyer’s closing entry</th><th>Debit</th><th>Credit</th></tr></thead><tbody>
<tr><td>Land (20% of $638,000: $640,000 price + $3,000 capitalized costs − $5,000 credit)</td><td>$127,600.00</td><td></td></tr>
<tr><td>Building (80% of $638,000)</td><td>$510,400.00</td><td></td></tr>
<tr><td>Loan costs (points, appraisal, credit report, lender’s title, mortgage recording)</td><td>$9,200.00</td><td></td></tr>
<tr><td>Interest expense, Sep 18–30</td><td>$1,196.71</td><td></td></tr>
<tr><td>Prepaid insurance</td><td>$3,600.00</td><td></td></tr>
<tr><td>Escrow held by lender</td><td>$3,800.00</td><td></td></tr>
<tr><td>Utilities expense (water, Sep 18–30)</td><td>$101.74</td><td></td></tr>
<tr><td>Mortgage payable</td><td></td><td>$480,000.00</td></tr>
<tr><td>Earnest money deposit (paid at contract)</td><td></td><td>$20,000.00</td></tr>
<tr><td>Tenant security deposits payable</td><td></td><td>$7,150.00</td></tr>
<tr><td>Rental income, Sep 18–30</td><td></td><td>$2,340.00</td></tr>
<tr><td>Accrued property taxes (seller’s share)</td><td></td><td>$6,838.36</td></tr>
<tr><td>Cash</td><td></td><td>$139,570.09</td></tr>
<tr class="total"><td>Totals</td><td>$655,898.45</td><td>$655,898.45</td></tr>
</tbody></table></div>
<p>When the $9,600 tax bill arrives, debit accrued property taxes $6,838.36 and property tax expense $2,761.64. Many states require the $7,150 of tenant deposits to sit in a separate account, so move that cash promptly.</p>
<h3>Recording the sale in the seller’s books</h3><p>The seller’s adjusted basis is $500,000 of land and building ($90,000 land, $410,000 building) less $118,000 of accumulated depreciation, or $382,000. The amount realized is $640,000 less the $5,000 credit and $36,380 of selling costs, or $598,620, so the gain is $216,620. The payoff on line 504 includes $1,450.25 of interest, which is an expense, not a reduction of principal. Because the seller already recorded all of September’s rent as income, the $2,340 given to the buyer comes back out of rental income.</p>
<div class="money"><table><thead><tr><th>Seller’s closing entry</th><th>Debit</th><th>Credit</th></tr></thead><tbody>
<tr><td>Cash (line 603)</td><td>$228,143.13</td><td></td></tr>
<tr><td>Mortgage payable, principal</td><td>$311,000.00</td><td></td></tr>
<tr><td>Interest expense in the payoff</td><td>$1,450.25</td><td></td></tr>
<tr><td>Home equity line payable</td><td>$41,800.00</td><td></td></tr>
<tr><td>Tenant security deposits payable</td><td>$7,150.00</td><td></td></tr>
<tr><td>Rental income, buyer’s share of September</td><td>$2,340.00</td><td></td></tr>
<tr><td>Property tax expense, Jan 1–Sep 17</td><td>$6,838.36</td><td></td></tr>
<tr><td>Accumulated depreciation</td><td>$118,000.00</td><td></td></tr>
<tr><td>Land</td><td></td><td>$90,000.00</td></tr>
<tr><td>Building</td><td></td><td>$410,000.00</td></tr>
<tr><td>Utilities expense, reimbursed by buyer</td><td></td><td>$101.74</td></tr>
<tr><td>Gain on sale of property</td><td></td><td>$216,620.00</td></tr>
<tr class="total"><td>Totals</td><td>$716,721.74</td><td>$716,721.74</td></tr>
</tbody></table></div>
<p>If the seller had been accruing property taxes monthly, debit the accrued tax liability instead of expense. On the tax return, the sale goes on Form 4797, and the part of the gain equal to the $118,000 of depreciation is generally unrecaptured section 1250 gain, taxed at up to 25%. The settlement agent reports the gross proceeds to the IRS on Form 1099-S.</p>
<h3>HUD-1 review checklist</h3><ul><li>Confirm the proration conventions in the contract: 365 or 360-day year, and who owns the closing day.</li><li>Prorate only rent the seller actually collected, and transfer security deposits in full.</li><li>Check that payoff amounts match the lenders’ payoff letters for the closing date, and split principal from interest.</li><li>Tie each credit on the buyer side to the same amount on the seller side.</li><li>Run the cash proof: buyer’s cash, deposit and loan in must equal seller’s cash, payoffs and charges out.</li><li>Separate capitalized costs, loan costs and expenses before posting, and keep the signed HUD-1 with the property file.</li></ul>
<p class="sources"><a href="https://www.irs.gov/publications/p551">IRS · Publication 551, Basis of Assets ↗</a> <a href="https://www.irs.gov/publications/p527">IRS · Publication 527, Residential Rental Property ↗</a> <a href="https://www.irs.gov/forms-pubs/about-form-4797">IRS · About Form 4797 ↗</a> <a href="https://www.consumerfinance.gov/rules-policy/regulations/1024/">CFPB · Regulation X (RESPA) ↗</a></p>"""),

dict(
slug="ar-reconciliation", sector="AR & AP", topic="AR reconciliation",
title="Why the AR aging doesn’t match the balance sheet",
deck="Reconcile the accounts receivable aging report to the general ledger and clean up unapplied payments before month-end.",
body="""<p>At month-end, the accounts receivable (AR) aging report totals $142,300, but the balance sheet shows $145,100 of accounts receivable. The aging is what the collections team works from. The balance sheet is what the owner, lender and tax preparer rely on. Until the $2,800 gap is explained, neither can be trusted.</p>
<h3>Accounting guidance</h3><p>The AR account in the general ledger is a control account. Its balance should equal the total of open customer invoices less unapplied credits, as shown on the aging. In QuickBooks, the two usually disagree only when a journal entry posts straight to AR, when the reports are run for different dates or on different bases (cash or accrual), or when a transaction is entered after one report was exported.</p>
<div class="money"><table><thead><tr><th>AR reconciliation at month-end</th><th>Amount</th></tr></thead><tbody>
<tr><td>Balance sheet: accounts receivable</td><td>$145,100</td></tr>
<tr><td>AR aging report total</td><td>$142,300</td></tr>
<tr class="total"><td>Difference to explain</td><td>$2,800</td></tr>
<tr class="sub"><td>Year-end journal entry for unbilled work, posted to AR</td><td>$2,000</td></tr>
<tr class="sub"><td>Invoice dated the 31st, entered after the aging was exported</td><td>$800</td></tr>
<tr class="total"><td>Unexplained</td><td>$0</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · cleaning it up</b><p>Move the $2,000 of unbilled work to a separate “Unbilled receivables” account. It is real revenue, but no customer can be asked to pay it until it is invoiced. Re-run the aging and the balance sheet together on the accrual basis, as of the same date, and the $800 timing difference disappears. While reviewing the aging, the team also finds a $1,500 customer payment sitting as an unapplied credit next to the invoice it paid. The totals already agree, but the aging shows the invoice as overdue. Apply the payment, so nobody chases a customer who has already paid.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Run the AR aging and the balance sheet for the same date and the same accounting basis.</li><li>Don’t post journal entries to the AR control account. Use invoices and credit memos instead.</li><li>Apply every customer payment and credit memo to a specific invoice.</li><li>Keep a signed reconciliation each month, with every difference explained.</li></ul>
<p class="sources"><a href="https://www.irs.gov/publications/p538">IRS · Publication 538, Accounting Periods and Methods ↗</a></p>"""),

dict(
slug="ar-collections", sector="AR & AP", topic="Collections",
title="A collections process that gets invoices paid",
deck="Use the AR aging to set a follow-up schedule, estimate bad debts and decide when to stop extending credit.",
body="""<p>A services company has $142,300 of accounts receivable. Most of it is current, but $12,300 is more than 60 days past due. Collections work best as a routine that starts before an invoice is due, not as a scramble when cash runs short.</p>
<h3>Accounting and tax guidance</h3><p>Under U.S. GAAP (ASC 326), businesses estimate expected credit losses on receivables and record an allowance for doubtful accounts. A common method applies loss rates to each aging bucket, based on past experience adjusted for current conditions. For federal income tax, most businesses deduct a bad debt only when a specific account becomes worthless and is written off, not when the allowance is recorded.</p>
<div class="money"><table><thead><tr><th>Aging bucket</th><th>Balance</th><th>Loss rate</th><th>Allowance</th></tr></thead><tbody>
<tr><td>Current</td><td>$80,000</td><td>1%</td><td>$800</td></tr>
<tr><td>1–30 days past due</td><td>$35,000</td><td>3%</td><td>$1,050</td></tr>
<tr><td>31–60 days</td><td>$15,000</td><td>10%</td><td>$1,500</td></tr>
<tr><td>61–90 days</td><td>$8,000</td><td>25%</td><td>$2,000</td></tr>
<tr><td>Over 90 days</td><td>$4,300</td><td>50%</td><td>$2,150</td></tr>
<tr class="total"><td>Total</td><td>$142,300</td><td></td><td>$7,500</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · the follow-up schedule</b><p>Send a friendly reminder 3 days before the due date, a second notice at 7 days past due, and a phone call at 30 days. At 60 days, pause new work for that customer until a payment plan is agreed. At 90 days, send a final written notice before referring the account to an agency or attorney. With $390,000 of revenue in the quarter, days sales outstanding (DSO) is $142,300 ÷ $390,000 × 90 = about 33 days. Track it monthly: a rising DSO is an early warning that cash will tighten.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Review the aging weekly, and record every contact (date, person, promise to pay) in the customer’s notes.</li><li>Confirm the billing contact and the customer’s invoice approval process when you take on a new client.</li><li>Update the allowance each month, and get approval before writing off any account.</li><li>Keep evidence of collection efforts for every write-off, to support the tax deduction.</li></ul>
<p class="sources"><a href="https://www.irs.gov/taxtopics/tc453">IRS · Topic 453, Bad debt deduction ↗</a></p>"""),

dict(
slug="ap-reconciliation", sector="AR & AP", topic="AP reconciliation",
title="AP reconciliation: matching your books to the vendor statement",
deck="Explain the gap between a vendor’s statement and your payables, and use a three-way match before paying.",
body="""<p>A key supplier’s month-end statement says you owe $24,600. Your accounts payable (AP) ledger shows $21,350 for that vendor. Before paying anything, find out which side is missing what. Paying the statement total could mean paying an invoice twice, and paying your ledger total could leave a real bill unpaid.</p>
<h3>Accounting guidance</h3><p>Expenses belong in the period the goods or services were received, whether or not the invoice has arrived, so month-end needs accruals for received but unbilled items. Before payment, a three-way match compares the purchase order, the receiving record and the vendor invoice. That way you only pay for what was ordered, at the agreed price, and what actually arrived.</p>
<div class="money"><table><thead><tr><th>Vendor statement reconciliation</th><th>Amount</th></tr></thead><tbody>
<tr><td>Balance per vendor statement</td><td>$24,600</td></tr>
<tr class="sub"><td>Our payment sent on the 30th, not yet on their statement</td><td>($1,200)</td></tr>
<tr class="total"><td>Adjusted vendor balance</td><td>$23,400</td></tr>
<tr><td>Balance per our AP ledger</td><td>$21,350</td></tr>
<tr class="sub"><td>Invoice #4471 for goods received on the 29th, not yet entered</td><td>$2,400</td></tr>
<tr class="sub"><td>Vendor credit memo for a pricing error, not yet entered</td><td>($350)</td></tr>
<tr class="total"><td>Adjusted AP balance</td><td>$23,400</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · the three-way match</b><p>Before entering invoice #4471, compare it with the purchase order and the receiving report. The invoice bills 100 units at $24, but the warehouse received only 96. Enter the bill for $2,304 (96 × $24) and ask the vendor for a $96 credit or the missing 4 units. Record the $350 credit memo against the vendor so it reduces the next payment. Your books will then show $96 less than the vendor’s statement. List that difference on the reconciliation until the vendor sends the credit or the missing units.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Reconcile statements from your main vendors every month, not just when they call about late payments.</li><li>Accrue goods and services received but not yet billed at each month-end.</li><li>Check for duplicate invoices (same vendor, amount and invoice number) before each payment run.</li><li>Make sure the AP aging total agrees with the AP balance on the balance sheet.</li></ul>
<p class="sources"><a href="https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping">IRS · Recordkeeping for businesses ↗</a></p>"""),

dict(
slug="payroll-employees-contractors", sector="Payroll", topic="Employees & contractors",
title="Paying 90 employees and 45 contractors without mixing them up",
deck="Run W-2 payroll and contractor payments as two separate processes, and reconcile both every period.",
body="""<p>A growing company pays 90 employees through payroll every two weeks and 45 independent contractors through accounts payable each month. The two groups are paid differently, taxed differently and reported on different forms. Most errors happen at the boundary: a contractor who should be an employee, a contractor paid through payroll, or a contractor with no tax ID on file.</p>
<h3>Federal tax guidance</h3><p>Whether someone is an employee or an independent contractor depends on the working relationship, mainly how much the company controls the work, not on what the contract calls them. Employees are paid through payroll with income tax and FICA withheld and receive a Form W-2. Contractors give you a Form W-9 and are paid without withholding. If a contractor doesn’t provide a taxpayer identification number, you generally must withhold backup withholding at 24% and report it on Form 945. Payments of $2,000 or more in 2026 are reported on Form 1099-NEC (the threshold was $600 before 2026), so check the current instructions each year.</p>
<div class="money"><table><thead><tr><th>Monthly control check</th><th>Employees (W-2)</th><th>Contractors (1099)</th></tr></thead><tbody>
<tr><td>Active people on the master list</td><td>90</td><td>45</td></tr>
<tr><td>Paid this month</td><td>90</td><td>45</td></tr>
<tr><td>Required onboarding form on file</td><td>90 Forms W-4</td><td>43 Forms W-9</td></tr>
<tr class="total"><td>Exceptions to resolve</td><td>0</td><td>2 missing W-9s</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · the missing W-9</b><p>One of the two contractors without a W-9 submits a $5,000 invoice. Ask again for the W-9 before paying. If it still hasn’t arrived, pay $3,800 and withhold $1,200 (24%) as backup withholding, deposit it with the IRS and report it on Form 945. Separately, the review finds a “contractor” who works set hours under a manager, using company equipment, much like an employee. Refer that case for a classification review rather than continuing to pay through AP.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Keep one master list for employees and one for contractors, and reconcile each to the people actually paid every period.</li><li>Don’t pay contractors through payroll or employees through AP.</li><li>Collect a W-9 before the first contractor payment, and track 1099 totals by contractor throughout the year.</li><li>Report new hires to your state, and check state rules for contractor reporting and classification.</li></ul>
<p class="sources"><a href="https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee">IRS · Independent contractor or employee? ↗</a><a href="https://www.irs.gov/businesses/small-businesses-self-employed/backup-withholding">IRS · Backup withholding ↗</a></p>"""),

dict(
slug="event-company-accounting", sector="Event management", topic="Deposits & event P&L",
title="Event company accounting: deposits, vendor costs and event profit",
deck="Treat client deposits as deferred revenue, vendor deposits as prepaid costs, and track profit event by event.",
body="""<p>An event management company signs a $60,000 contract for a corporate gala in June. The client pays a $30,000 deposit in March, with the balance due a week before the event. In March the company also pays $14,000 in deposits to the venue and caterer. If every deposit hits the P&amp;L when the cash moves, March looks like a $16,000 profit and June looks wildly profitable, while neither number reflects the event.</p>
<h3>Accounting guidance</h3><p>Under ASC 606, revenue is recognized when the company delivers what it promised. If the promise is the event itself, that is generally when the event takes place. Separately priced planning services may be recognized as they are performed. Until then, client deposits are a liability (deferred revenue), and vendor deposits are an asset (prepaid expenses) until the event happens. For federal tax, an accrual-method business can generally defer advance payments only until the following tax year.</p>
<div class="money"><table><thead><tr><th>June gala · event P&amp;L</th><th>Amount</th></tr></thead><tbody>
<tr><td>Event revenue</td><td>$60,000</td></tr>
<tr class="sub"><td>Venue</td><td>($16,000)</td></tr>
<tr class="sub"><td>Catering</td><td>($18,000)</td></tr>
<tr class="sub"><td>Audio-visual</td><td>($4,500)</td></tr>
<tr class="sub"><td>Event-day staff</td><td>($3,500)</td></tr>
<tr class="total"><td>Event gross profit (30%)</td><td>$18,000</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · March and June entries</b><p>In March, debit cash $30,000 and credit deferred revenue $30,000. Debit prepaid event costs $14,000 and credit cash $14,000. The March P&amp;L shows nothing from this event, which is correct. In June, when the gala takes place, move the $60,000 into revenue and the $14,000 of prepaid deposits, plus the remaining $28,000 of vendor bills, into event costs. Tag every transaction with the event (a class or project in QuickBooks) so the event P&amp;L above comes straight from the books. If the client cancels and the deposit is non-refundable under the contract, recognize it as revenue once the company has no further obligation.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Set up deferred revenue and prepaid event cost accounts, and reconcile them to a schedule of upcoming events every month.</li><li>Create a class or project for each event, and code every deposit and vendor bill to it.</li><li>Compare each event’s actual costs with its budget within two weeks of the event.</li><li>Check state sales tax rules for event services, admission and food. They vary widely.</li></ul>
<p class="sources"><a href="https://asc.fasb.org/">FASB Accounting Standards Codification · Topic 606 ↗</a><a href="https://www.irs.gov/publications/p538">IRS · Publication 538, Accounting Periods and Methods ↗</a></p>"""),

dict(
slug="product-company-accounting", sector="Product companies", topic="Inventory & COGS",
title="Product company accounting: inventory, landed cost and gross margin",
deck="Build inventory cost correctly, calculate cost of goods sold and reconcile the books to a physical count.",
body="""<p>A company sells one main product for $45. It starts the quarter with 1,200 units in stock at $20 each and buys 3,000 more at $21, paying $3,000 of inbound freight. It sells 3,400 units. Gross margin depends on getting three things right: what each unit cost, which units were sold, and how many are really left on the shelf.</p>
<h3>Accounting guidance</h3><p>Inventory cost includes the purchase price plus costs to bring the goods to their saleable location, such as inbound freight and duties. Shipping to customers is a selling expense, not inventory cost. Choose a cost-flow method, such as first-in, first-out (FIFO), and use it consistently. Write inventory down when it is damaged or obsolete, or when it can no longer be sold for more than its cost.</p>
<div class="money"><table><thead><tr><th>Quarter results (FIFO)</th><th>Units</th><th>Amount</th></tr></thead><tbody>
<tr><td>Revenue (3,400 × $45)</td><td>3,400</td><td>$153,000</td></tr>
<tr class="sub"><td>Cost of goods sold: opening stock (1,200 × $20)</td><td>1,200</td><td>($24,000)</td></tr>
<tr class="sub"><td>Cost of goods sold: new stock (2,200 × $22 landed)</td><td>2,200</td><td>($48,400)</td></tr>
<tr class="sub"><td>Shrinkage found at count (20 × $22)</td><td>20</td><td>($440)</td></tr>
<tr class="total"><td>Gross profit (52.4%)</td><td></td><td>$80,160</td></tr>
<tr><td>Ending inventory on the balance sheet (780 × $22)</td><td>780</td><td>$17,160</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · landed cost and the count</b><p>The new stock’s landed cost is ($63,000 + $3,000 freight) ÷ 3,000 units = $22 a unit, not the $21 on the supplier invoice. Under FIFO, the 1,200 older units are sold first at $20, then 2,200 new units at $22. The books expect 800 units left, but the physical count finds 780. Record the 20-unit shortfall ($440) as shrinkage and investigate it: receiving errors, damaged goods or theft. After the adjustment, the inventory account agrees with the count at $17,160.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Add freight-in, duties and similar costs to inventory, not to general expenses.</li><li>Count inventory at least once a year, and cycle-count fast-moving items monthly.</li><li>Reconcile the inventory valuation report to the balance sheet every month.</li><li>Review gross margin by product each month, and look into any big swings.</li></ul>
<p class="sources"><a href="https://www.irs.gov/publications/p538">IRS · Publication 538, Accounting Periods and Methods (inventories) ↗</a></p>"""),

dict(
slug="client-approved-timesheets", sector="Payroll", topic="Timesheet reconciliation",
title="When the client approves fewer hours than the employee worked",
deck="Reconcile paid hours, client-approved hours and billed hours before the payroll run, without short-paying anyone.",
body="""<p>A consulting firm places a non-exempt developer at a client site. The developer is paid $30 an hour and billed to the client at $55. For the two-week pay period, the firm’s own timesheet shows 84 hours: 44 in week one and 40 in week two. In the client’s portal, the client approved only 80 hours. Payroll, billing and the client now show three different numbers.</p>
<h3>Federal payroll guidance</h3><p>Under the Fair Labor Standards Act, employers must pay non-exempt employees for all hours they suffer or permit them to work. A client’s approval decides what you can bill, not what you owe the employee. Overtime is calculated per workweek, not per pay period: hours over 40 in a workweek are paid at one and a half times the regular rate. State law can add stricter rules, such as daily overtime.</p>
<div class="money"><table><thead><tr><th>Pay period reconciliation</th><th>Hours</th><th>Amount</th></tr></thead><tbody>
<tr><td>Employee timesheet: week 1</td><td>44</td><td></td></tr>
<tr><td>Employee timesheet: week 2</td><td>40</td><td></td></tr>
<tr><td>Client-approved hours</td><td>80</td><td></td></tr>
<tr class="total"><td>Difference to investigate</td><td>4</td><td></td></tr>
<tr><td colspan="3" class="lead">If the 4 hours were actually worked</td></tr>
<tr class="sub"><td>Regular pay (80 × $30)</td><td>80</td><td>$2,400</td></tr>
<tr class="sub"><td>Overtime pay, week 1 (4 × $45)</td><td>4</td><td>$180</td></tr>
<tr class="total"><td>Gross pay</td><td>84</td><td>$2,580</td></tr>
<tr><td>Billed to the client (80 × $55)</td><td>80</td><td>$4,400</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · resolving the gap</b><p>Ask the client why the 4 hours were rejected. If the employee worked them, for example finishing a deployment on Friday evening, pay the $180 of overtime in this payroll and ask the client to correct its approval so the firm can bill the extra 4 hours. If the client still won’t approve them, the firm absorbs the cost and records it as unbilled time on the project report. If the hours were entered by mistake, have the employee correct and re-sign the timesheet before payroll runs, and keep both versions.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Export client-approved hours before each payroll cut-off and compare them with internal timesheets by employee, by day and by workweek.</li><li>Investigate every difference before the pay run. Don’t simply pay the lower number.</li><li>Keep the original timesheet, the client approval and any correction with a note and the approver’s name.</li><li>Track unbilled hours by client and project so recurring approval problems are visible.</li></ul>
<p class="sources"><a href="https://www.dol.gov/agencies/whd/fact-sheets/22-flsa-hours-worked">U.S. Department of Labor · Hours worked under the FLSA ↗</a><a href="https://www.dol.gov/agencies/whd/fact-sheets/23-flsa-overtime-pay">U.S. Department of Labor · Overtime pay ↗</a></p>"""),

dict(
slug="payroll-reconciliation", sector="Payroll", topic="Payroll reconciliation",
title="Payroll reconciliation: register, ledger, bank and Form 941",
deck="Tie one month of payroll from the register to the general ledger, the bank account and the quarterly tax return.",
body="""<p>A company runs payroll for its staff each month. The payroll provider’s register shows $50,000 of gross wages. Payroll touches several places at once: wage expense in the ledger, net pay and tax deposits leaving the bank, 401(k) money going to the plan provider and, each quarter, the Form 941 tax return. Reconciliation means proving those numbers agree.</p>
<h3>Federal payroll guidance</h3><p>Employers withhold federal income tax plus the employee share of Social Security (6.2%, up to the annual wage base) and Medicare (1.45%). They pay a matching employer share, deposit the total on their IRS deposit schedule and report it each quarter on Form 941. Employee 401(k) deferrals must reach the plan as soon as they can reasonably be separated from company money. For plans with fewer than 100 participants, deposits within 7 business days are treated as timely.</p>
<div class="money"><table><thead><tr><th>Monthly payroll register</th><th>Amount</th></tr></thead><tbody>
<tr><td>Gross wages</td><td>$50,000</td></tr>
<tr class="sub"><td>Federal income tax withheld</td><td>($5,200)</td></tr>
<tr class="sub"><td>Social Security withheld (6.2%)</td><td>($3,100)</td></tr>
<tr class="sub"><td>Medicare withheld (1.45%)</td><td>($725)</td></tr>
<tr class="sub"><td>401(k) deferrals</td><td>($2,500)</td></tr>
<tr class="sub"><td>Health insurance, employee share</td><td>($1,200)</td></tr>
<tr class="total"><td>Net pay</td><td>$37,275</td></tr>
<tr><td colspan="2" class="lead">Cash that should leave the bank</td></tr>
<tr class="sub"><td>Net pay to employees</td><td>$37,275</td></tr>
<tr class="sub"><td>Federal tax deposit ($5,200 + $3,100 × 2 + $725 × 2)</td><td>$12,850</td></tr>
<tr class="sub"><td>401(k) remittance to the plan</td><td>$2,500</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · finding a $300 difference</b><p>The bank shows $37,575 of net pay leaving the account, $300 more than the register. The cause is a manual check written to an employee for a missed shift that was never entered in the payroll system. Enter it in payroll as an off-cycle payment, so its taxes are withheld, deposited and reported on Form 941 and the W-2. Don’t just book it to wage expense in the ledger. At quarter end, the three monthly registers should add up to the wages and taxes on Form 941. At year end, the four quarters should match the W-2 and W-3 totals.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Match gross wages and employer taxes on the register to wage and payroll tax expense in the ledger every pay period.</li><li>Match net pay, tax deposits and benefit remittances to the bank statement by date and amount.</li><li>Check that payroll liability accounts (taxes, 401(k), benefits) return to zero after each payment.</li><li>Before filing Form 941 each quarter, reconcile it to the quarter’s registers and deposits. Also check state withholding and unemployment returns.</li></ul>
<p class="sources"><a href="https://www.irs.gov/publications/p15">IRS · Publication 15, Employer’s Tax Guide ↗</a><a href="https://www.irs.gov/forms-pubs/about-form-941">IRS · About Form 941 ↗</a></p>"""),

dict(
slug="benefits-reconciliation", sector="Payroll", topic="Benefits",
title="Benefits reconciliation: deductions versus the carrier invoice",
deck="Compare the health insurance bill with your enrollment list and payroll deductions before you pay it.",
body="""<p>A company’s health insurance carrier bills $18,600 for March: 31 employees at $600 each. Employees pay 25% of the premium ($150 a month) through pre-tax payroll deductions. HR’s enrollment list shows 30 people covered, and payroll collected only $4,350 of employee contributions. Paying the invoice as billed would hide two separate errors.</p>
<h3>Benefits guidance</h3><p>Employee premium contributions made under a cafeteria (Section 125) plan are generally deducted before income and payroll taxes. When an employee leaves, a group health plan subject to COBRA must offer continuation coverage, which the former employee usually pays for, at up to 102% of the premium. So don’t simply remove a departed employee from coverage. Confirm their termination date and COBRA election with the plan administrator first.</p>
<div class="money"><table><thead><tr><th>March benefits reconciliation</th><th>People</th><th>Amount</th></tr></thead><tbody>
<tr><td>Carrier invoice</td><td>31</td><td>$18,600</td></tr>
<tr class="sub"><td>Employee who left February 28, still billed</td><td>(1)</td><td>($600)</td></tr>
<tr class="total"><td>Correct premium</td><td>30</td><td>$18,000</td></tr>
<tr><td>Employee share due (30 × $150)</td><td>30</td><td>$4,500</td></tr>
<tr><td>Employee share deducted in payroll</td><td>29</td><td>$4,350</td></tr>
<tr class="total"><td>Missing deduction: new hire</td><td>1</td><td>$150</td></tr>
<tr><td>Employer cost ($18,000 − $4,500)</td><td></td><td>$13,500</td></tr>
</tbody></table></div>
<div class="case"><b>Worked example · fixing both errors</b><p>Pay the carrier $18,000 and ask for a $600 retroactive credit for the employee who left. Confirm first that they didn’t elect COBRA, because if they did, the coverage continues and they pay for it. Then set up the missing $150 deduction for the new hire, who enrolled from March 1. Recover the missed amount only as state law and your plan documents allow, usually with the employee’s written agreement. Book the employer’s $13,500 to benefits expense and the $4,500 of employee contributions against the benefits payable account.</p></div>
<h3>Bookkeeping checklist</h3><ul><li>Each month, compare the carrier’s list of covered people with HR’s enrollment list and the payroll deduction report, name by name.</li><li>Process hires, terminations and coverage changes in payroll in the same week HR approves them.</li><li>Check that the benefits payable account clears to zero after each premium payment.</li><li>Keep a log of credits requested from carriers until they appear on an invoice.</li></ul>
<p class="sources"><a href="https://www.irs.gov/publications/p15b">IRS · Publication 15-B, Employer’s Tax Guide to Fringe Benefits ↗</a><a href="https://www.dol.gov/general/topic/health-plans/cobra">U.S. Department of Labor · COBRA continuation coverage ↗</a></p>"""),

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
