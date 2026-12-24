# Budget and costs

![A sample production budget](images/budget.png)

The Budget view (`⌘4`) plans spending. The Costs view (`⌘5`) records what actually went out. Both live in this guide page.

## Build the budget

1. In an empty budget, choose **Preview default chart** to see the account names and numbers. **Add default chart** creates the empty accounts. You can also add your own accounts.
2. Choose **+** beside an account to add a cost. Enter a quantity, unit and rate. A line can also use an arithmetic expression.
3. For a cost that depends on the length of the shoot, choose **+ global**. Backlot suggests the current number of shoot days on the board. Adjust the estimate if needed, then link the lines that use it. Changing a global recalculates every linked line.
4. If the schedule changes, check **Mismatches**. Select a day count there to review the line or the Shoot days global. The board leaves your quantities and rates alone. A crew member who works through prep and wrap may need more days than the shoot.
5. Add fringes as needed. The Parameters row holds the union status and agreement you chose when creating the project. Changing these updates the DOOD and rule checks while keeping the rates you entered.

Keyboard basics in the budget grid: `⌘Enter` adds a line below the current line, Enter commits and moves down, Tab moves to the next field, and `1,000` is accepted as 1000.

## Alternatives

An alternative is a full second plan. Making one copies lines and rates, never money spent: every alternative shows the same actuals, so switching alternatives changes the plan and can never change what was spent. Compare a five-day and a six-day shoot by flipping between alternatives. The active alternative is marked; Budget administration and alternatives shows the list and switches it.

If a project saved in an older version had separate actuals per alternative, Backlot keeps the active budget's actual when the alternatives disagreed, and the line's notes record what the others had.

## Actuals, EFC and cents

Each line, account and section reports four figures: committed, spent, forecast and variance against budget. All amounts store in whole cents.

- Type an actual or an estimated final cost (EFC) override on a budget line. It counts for that line's account, once for the project, in every alternative. In an alternative without that line, the actual still counts toward the account, on a row marked "not in this alternative"; the × on that row clears it in every alternative.
- A posted purchase order, invoice or receipt on the line replaces a typed actual with what was posted, credits included.
- A posted credit alone reduces the typed actual: type $500.00, post a $50.00 refund, and the line shows $450.00.
- Drafts and voided records change nothing.

## Purchase orders, invoices, petty cash

1. Raise a purchase order (New PO) to reserve a number before committing. It starts as a draft. Approve it, then Receive it when the goods or service arrive. An approved or received PO counts as committed.
2. When the vendor's bill for that PO arrives, either choose Pay on the PO, which moves the amount from committed to spent, or enter the bill with New invoice and choose the PO under Bills PO. A linked invoice counts as spent and takes its amount off the PO's commitment, so the charge counts once. An invoice with no PO chosen counts beside the PO, so the charge would count twice.
3. For a charge that had no PO, use New invoice and leave Bills PO at No PO. Backlot adds an invoice as received, which counts as spent at once; choose Pay when you pay it.
4. Void a PO, invoice or credit to keep it in the journal and remove its effect on the totals.
5. For petty cash, issue an envelope to a contact and reconcile it later.

## Which board am I looking at

When a total surprises you, check the active board (Board menu, Stripboard) and the active alternative (Budget administration and alternatives) before anything else. See [Troubleshooting](troubleshooting.md).

![Spending records in Costs](images/costs.png)
