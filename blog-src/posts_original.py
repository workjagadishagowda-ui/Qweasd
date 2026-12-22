# The original eight articles, extracted from the first version of resources.html.
POSTS = [{'slug': 'tenant-deposits',
  'sector': 'Real estate',
  'topic': 'Federal tax',
  'title': 'Is a tenant’s deposit rental income?',
  'deck': 'Split a $5,000 move-in payment between rent and a refundable deposit.',
  'body': '<p>A property manager deposits $5,000 into Oak Court’s bank account. The lease calls for $2,000 in first-month rent, $2,000 in last-month rent and a refundable $1,000 security deposit. '
          'The deposit slip alone cannot tell you how much rent to report.</p>\n'
          '<h3>Federal tax guidance</h3><p>For U.S. federal income tax, advance rent generally counts as rental income when received. A security deposit you expect to return is excluded at receipt. '
          'If the lease applies it to the final month, that amount is advance rent regardless of its label.</p>\n'
          '<div class="case"><b>Worked example</b><p>The example produces $4,000 of federal rental income at receipt. On accrual management books, assuming the first month is earned, credit $2,000 '
          'to current rent, $2,000 to deferred rent and $1,000 to a refundable deposit liability. Debit cash $5,000. Keep a book-to-tax schedule for the $2,000 timing difference.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Attach the signed lease and map each receipt to the tenant and property.</li><li>Reconcile the $1,000 liability to the tenant deposit register. Check '
          'local rules for separate accounts, interest and deadlines.</li><li>When the last month arrives, release deferred rent in the management books and flag the prior tax inclusion to prevent '
          'double counting.</li></ul>\n'
          '<a href="https://www.irs.gov/publications/p527">IRS · Publication 527, Residential Rental Property ↗</a>'},
 {'slug': 'processor-payouts',
  'sector': 'E-commerce',
  'topic': 'Federal reporting',
  'title': 'Why your 1099-K exceeds your bank deposits',
  'deck': 'Reconcile processor fees, refunds and settlement timing without counting sales twice.',
  'body': '<p>An online shop processed $12,000 in card payments. Its bank received $10,990. Before treating the $1,010 difference as an expense, separate the amounts the processor deducted from the '
          'money still in transit.</p>\n'
          '<h3>Federal reporting guidance</h3><p>Form 1099-K reports gross payment transactions. The reported amount generally does not subtract refunds, processing charges or discounts. Use '
          'processor records and your own sales ledger to identify each adjustment. The form alone does not determine taxable profit.</p>\n'
          '<div class="case"><b>Worked example</b><p>In this example, $12,000 less $500 of refunds and $360 of processing fees leaves $11,140. Of that, $150 settles next month, leaving $10,990 in '
          'the bank. The $150 stays in the processor clearing account until it arrives. Assume no sales tax, reserves or other adjustments in this example.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Compare annual processor totals to the form by taxpayer and account.</li><li>Match each payout to its batch and reconcile the closing $150 to the '
          'next statement.</li><li>Match the bank deposit to the transfer. Recording another sale would duplicate revenue. Keep non-card receipts in the annual reconciliation too.</li></ul>\n'
          '<a href="https://www.irs.gov/businesses/what-to-do-with-form-1099-k">IRS · What to do with Form 1099-K ↗</a>'},
 {'slug': 'consulting-cutoff',
  'sector': 'Consulting',
  'topic': 'Federal tax',
  'title': 'Which year gets the December invoice?',
  'deck': 'Follow a consulting fee through the invoice date, payment date and year-end close.',
  'body': '<p>A software consultant completes a $4,800 project on December 20. The customer accepts the work and receives the invoice that day. Payment only becomes available to the consultant on '
          'January 8. Which month should show the income?</p>\n'
          '<h3>Federal tax guidance</h3><p>For federal tax under the cash method, income generally belongs to the year you actually or constructively receive it. Constructive receipt can arise when '
          'funds are available without substantial restrictions. Delaying a bank transfer does not automatically move income into another year.</p>\n'
          '<div class="case"><b>Worked example</b><p>For accrual management reporting, assume the full fee was earned in December. Record a $4,800 receivable and revenue in December. In January the '
          'payment clears that receivable. For a cash-method taxpayer in this example, the $4,800 generally falls in January. If the funds were freely available in December, revisit that '
          'conclusion.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Keep the acceptance email, contract and payment availability statement together.</li><li>Run both reports for the same period and explain the '
          'difference using open invoices.</li><li>Match the January payment to the invoice. Confirm the permitted tax method with your adviser before changing it.</li></ul>\n'
          '<a href="https://www.irs.gov/publications/p538">IRS · Publication 538, Accounting Periods and Methods ↗</a>'},
 {'slug': 'contractor-records',
  'sector': 'Construction',
  'topic': 'Federal reporting',
  'title': 'One subcontractor, two jobs, one vendor record',
  'deck': 'Keep job costs separate while reviewing annual contractor payments.',
  'body': '<p>A contractor pays the same U.S. electrical subcontractor $3,200 for Oak Court and $2,400 for Pine House by business check. The project reports should separate the payments, but '
          'reviewing each project on its own hides the total paid to the vendor.</p>\n'
          '<h3>Federal reporting guidance</h3><p>Determine the worker’s classification first. For an independent contractor who is a U.S. person, request Form W-9 to document the payee’s name and '
          'taxpayer identification number. The form does not decide worker classification. Review current Form 1099-NEC instructions for the payment year, recipient, exceptions and payment '
          'method.</p>\n'
          '<div class="case"><b>Worked example</b><p>Record the checks against one vendor and assign the correct project to each line. The vendor report should show $5,600. Compare this with the '
          'signed agreements and bank records. Duplicate vendor entries under a trade name and a legal name are a common reason the total can look too low.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Confirm the legal name and keep the W-9 in a restricted location, outside public contact forms.</li><li>Review voids, reimbursements and card or '
          'third-party transactions separately.</li><li>Tie the vendor total back to the two jobs before deciding what must be reported.</li></ul>\n'
          '<a href="https://www.irs.gov/businesses/small-businesses-self-employed/forms-and-associated-taxes-for-independent-contractors">IRS · Forms and associated taxes for independent contractors '
          '↗</a>'},
 {'slug': 'restaurant-tips',
  'sector': 'Restaurants',
  'topic': 'Federal payroll',
  'title': 'Tips and service charges on the same receipt',
  'deck': 'Separate voluntary tips from mandatory charges before sending payroll figures.',
  'body': '<p>On a $500 event bill, a restaurant automatically adds an 18% service charge. The customer voluntarily adds another $30 for staff. The point-of-sale system exports both amounts in a '
          'single $120 gratuity column.</p>\n'
          '<h3>Federal payroll guidance</h3><p>The IRS distinguishes a voluntary customer tip from an amount imposed by the establishment. A compulsory charge distributed to employees generally '
          'counts as wages for federal payroll purposes. Calling it a gratuity on the receipt does not settle the classification.</p>\n'
          '<div class="case"><b>Worked example</b><p>Split the $120 into a $90 mandatory charge and a $30 voluntary tip. If the full $90 goes to employees, send that portion through payroll as '
          'service-charge wages. Track the $30 through the tip reporting process. Reconcile the $620 customer payment before processing fees, assuming no sales tax for this illustration.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Compare the menu, contract and receipt to identify what was required.</li><li>Use distinct point-of-sale categories for mandatory charges and '
          'customer tips.</li><li>Compare payroll distributions with the daily sales report. Check local tip and wage rules separately.</li></ul>\n'
          '<a href="https://www.irs.gov/businesses/small-businesses-self-employed/tip-recordkeeping-and-reporting">IRS · Tip recordkeeping and reporting ↗</a>'},
 {'slug': 'equipment-cost',
  'sector': 'Construction',
  'topic': 'Federal records',
  'title': 'What belongs in an equipment register?',
  'deck': 'Follow a machine purchase from the supplier invoice to the balance sheet.',
  'body': '<p>A site contractor buys equipment for $24,000 and pays $600 freight and $400 for installation. A $5,000 down payment leaves $20,000 financed. Looking only at the bank withdrawal would '
          'miss most of the asset and the financing liability.</p>\n'
          '<h3>Federal records guidance</h3><p>For federal tax records, keep evidence of acquisition cost, adjustments and depreciation so you can substantiate the remaining basis and a later sale. '
          'The purchase date and the date equipment is ready and available for use can differ.</p>\n'
          '<div class="case"><b>Worked example</b><p>Assume delivery and installation were necessary to prepare the equipment for use. Record a $25,000 equipment debit with credits of $5,000 to cash '
          'and $20,000 to the equipment loan. This entry captures the acquisition. It does not decide the tax deduction or depreciation election.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Record the serial number, supplier, invoice and placed-in-service date.</li><li>Match the opening liability to the lender documents and split '
          'payments between principal and interest.</li><li>Review additions and disposals against physical equipment. Preserve records supporting basis through the applicable retention '
          'period.</li></ul>\n'
          '<a href="https://www.irs.gov/publications/p583">IRS · Publication 583, Starting a Business and Keeping Records ↗</a>'},
 {'slug': 'payroll-records',
  'sector': 'Employers',
  'topic': 'Federal labor',
  'title': 'When the timesheet and payroll disagree',
  'deck': 'Trace a two-hour difference back to the source before finalizing payroll.',
  'body': '<p>A covered, nonexempt employee was scheduled for 40 hours. Approved time records show 42 hours worked in the same workweek, but the payroll import shows 40. A signed schedule does not '
          'explain the two missing hours.</p>\n'
          '<h3>Federal labor guidance</h3><p>Federal Fair Labor Standards Act recordkeeping rules require covered employers to maintain accurate wage and hour information. The U.S. Department of '
          'Labor describes at least three years for payroll records and two years for wage calculation support such as time cards. Separate tax and state rules may require longer retention.</p>\n'
          '<div class="case"><b>Worked example</b><p>Compare daily clock records, meal adjustments and approved edits. Suppose two hours worked on Friday were assigned to a closed job code and '
          'dropped during import. Restore the hours and review applicable overtime, rates and state rules. Do not simply move hours to a different week.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Reconcile the time system to the payroll register by employee and workweek.</li><li>Keep the correction history and supervisor approval with the '
          'underlying records.</li><li>Tie gross pay and deductions to the ledger, then reconcile the net payment to the bank.</li></ul>\n'
          '<a href="https://www.dol.gov/agencies/whd/fact-sheets/21-flsa-recordkeeping">U.S. Department of Labor · FLSA recordkeeping ↗</a>'},
 {'slug': 'california-sales',
  'sector': 'E-commerce',
  'topic': 'California sales tax',
  'title': 'Marketplace sales and direct sales in California',
  'deck': 'Separate marketplace transactions from your own checkout before reviewing sales tax.',
  'body': '<p>A retailer sells $8,000 of merchandise through a marketplace and $2,000 directly through its own website to California customers. The marketplace statement shows tax collected. Does '
          'that settle the retailer’s obligations for the full $10,000?</p>\n'
          '<h3>California sales tax guidance</h3><p>Under California’s Marketplace Facilitator Act, a qualifying facilitator generally handles tax on covered marketplace transactions. A seller '
          'should separately evaluate direct sales, physical presence, economic nexus and registration requirements. A marketplace collection report alone does not determine the seller’s filing '
          'duties.</p>\n'
          '<div class="case"><b>Worked example</b><p>Create a report with two channels. Match $8,000 to the facilitator’s records and retain proof of its responsibility. Review the $2,000 of direct '
          'sales for destination, product taxability and any valid exemptions. These figures alone do not establish whether the seller has nexus.</p></div>\n'
          '<h3>Bookkeeping checklist</h3><ul><li>Keep gross sales and marketplace taxes in separate report columns.</li><li>Match returns and discounts to the original channel.</li><li>Check '
          'California filing instructions for your registration status. Repeat the review separately for every other state where you sell.</li></ul>\n'
          '<a href="https://cdtfa.ca.gov/industry/MPFAct.htm">California Department of Tax and Fee Administration · Marketplace Facilitator Act ↗</a>'}]
