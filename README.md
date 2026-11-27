# Multi-currency
Multi-Currency Travel Budget Analysis
1. Problem Statement
Develop a Python program to analyse travel expenses recorded in different
currencies. The program uses exchange rates supplied by the user to convert
each expense into a selected base currency, adds a currency conversion fee,
compares total planned spending with the travel budget, and identifies the
largest expense category.
2. Objectives
- Accept travel expenses in multiple currencies.
- Convert expenses using supplied exchange rates.
- Calculate conversion fees.
- Determine the total cost of each expense in the base currency.
- Calculate total travel spending.
- Compare total spending with the available budget.
- Identify the category with the highest total expense.
3. Assumptions
1. The user selects one base currency, such as INR.
2. Exchange rates are supplied by the user; the program does not fetch live
   rates from the internet.
3. An exchange rate means the number of base-currency units equal to one unit
   of the expense currency. For example, if the base currency is INR and
   1 USD = 84 INR, enter 84.
4. Expenses entered in the base currency use an exchange rate of 1.
5. One conversion fee percentage is applied to every expense converted.
6. The conversion fee is calculated on the converted amount.
7. Expenses are grouped by category. Repeated category names are added
   together when finding the largest category.
8. The budget and all final totals are expressed in the selected base currency.
9. The program analyses planned expenses; it does not connect to banks or
   payment services.
4. Algorithm
1. Start.
2. Read the base currency code.
3. Read the travel budget in the base currency.
4. Read the conversion fee percentage.
5. Read the number of expense entries.
6. For each expense:
   - Read its category and currency code.
   - Read the expense amount.
   - If its currency is the base currency, set the exchange rate to 1.
   - Otherwise, read the supplied exchange rate.
   - Calculate converted amount = expense amount * exchange rate.
   - Calculate conversion fee = converted amount * fee percentage / 100.
   - Calculate expense total = converted amount + conversion fee.
   - Store the expense details.
7. Add expense totals to calculate total spending.
8. Group totals by category.
9. Identify the category with the largest total.
10. Compare total spending with the travel budget.
11. Display the expense summary, largest category, and budget status.
12. Stop.
5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Input base currency and budget/]
    B --> C[/Input conversion fee and number of expenses/]
    C --> D[Set expense counter to 1]
    D --> E{More expenses to enter?}
    E -- Yes --> F[/Input category, currency and amount/]
    F --> G{Is expense currency the base currency?}
    G -- Yes --> H[Set exchange rate to 1]
    G -- No --> I[/Input supplied exchange rate/]
    H --> J[Calculate converted amount and fee]
    I --> J
    J --> K[Store expense details]
    K --> L[Increase expense counter]
    L --> E
    E -- No --> M[Calculate total spending and category totals]
    M --> N[Identify largest expense category]
    N --> O{Spending greater than budget?}
    O -- Yes --> P[Display budget exceeded]
    O -- No --> Q[Display within budget or budget fully used]
    P --> R[/Display expense summary/]
    Q --> R
    R --> S([Stop])
```
6. Pseudocode
BEGIN
    INPUT base_currency
    INPUT budget
    INPUT fee_percent
    INPUT number_of_expenses

    expenses = empty list

    FOR each expense
        INPUT category
        INPUT currency
        INPUT amount

        IF currency = base_currency THEN
            exchange_rate = 1
        ELSE
            INPUT exchange_rate
        END IF

        converted_amount = amount * exchange_rate
        conversion_fee = converted_amount * fee_percent / 100
        total_amount = converted_amount + conversion_fee

        STORE category and total_amount
    END FOR

    total_spending = 0
    category_totals = empty dictionary

    FOR each expense
        ADD expense total to total_spending
        ADD expense total to its category total
    END FOR

    largest_category = category with highest total

    IF total_spending > budget THEN
        DISPLAY budget exceeded
    ELSE
        DISPLAY remaining budget
    END IF

    DISPLAY expense summary
    DISPLAY largest_category
END
7. Python Source Code
The complete source code is available in
[multi_currency_budget.py](multi_currency_budget.py).

Run the program using:
python multi_currency_budget.py
Python concepts used
- Variables and data types
- Input and output statements
- Arithmetic operators
- if, elif, and else conditional statements
- for and while loops
- Functions and return values
- Lists and dictionaries
- Exception handling
- String formatting
8. Test Cases
For the following test cases, use a 2% conversion fee.
Test	Base currency	Budget	Expense entries (amount, rate to INR)	Expected total
1	INR	Rs. 20,000	Food: USD 100 at 84; Hotel: EUR 100 at 90; Transport: INR 2,000	Rs. 19,788
2	INR	Rs. 10,000	Shopping: USD 80 at 84; Food: INR 1,000	Rs. 7,874.40
3	INR	Rs. 5,000	Hotel: USD 50 at 84; Food: EUR 20 at 90; Transport: INR 500	Rs. 6,630


Expected decisions
Test	Largest expense category	Budget status
1	Hotel	Within budget
2	Shopping	Within budget
3	Hotel	Budget exceeded by Rs. 1,630


9. Sample Input and Output
Sample input
Enter base currency code (for example, INR): INR
Enter total travel budget in INR: 20000
Enter currency conversion fee percentage: 2
Enter number of expense entries: 3

Expense 1
Enter expense category: Food
Enter expense currency code: USD
Enter expense amount in USD: 100
Enter exchange rate (INR per 1 USD): 84

Expense 2
Enter expense category: Hotel
Enter expense currency code: EUR
Enter expense amount in EUR: 100
Enter exchange rate (INR per 1 EUR): 90

Expense 3
Enter expense category: Transport
Enter expense currency code: INR
Enter expense amount in INR: 2000
Expected output
                 EXPENSE SUMMARY
----------------------------------------------------------
Category              Converted          Fee        Total
----------------------------------------------------------
Food                    8400.00       168.00      8568.00
Hotel                   9000.00       180.00      9180.00
Transport               2000.00        40.00      2040.00
----------------------------------------------------------
Total spending (INR): 19788.00
Travel budget (INR):  20000.00
Largest expense category: Hotel
Amount in largest category: 9180.00 INR

---------------- BUDGET STATUS ----------------
Within budget. Remaining amount: 212.00 INR.
10. Conclusion
The Multi-Currency Travel Budget Analysis program converts expenses from
different currencies into a selected base currency using supplied exchange
rates. It calculates conversion fees, total spending, and category-wise
expenses. It also identifies the largest expense category and checks whether
the planned travel spending is within the available budget. Thus, the program
helps travellers organize and analyse a multi-currency travel budget.
