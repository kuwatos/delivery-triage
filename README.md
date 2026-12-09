# Olist Delivery Triage

(https://public.tableau.com/views/delivery-triage-project/OlistDeliveryTriage?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

## Business question

If Olist could investigate delivery delays in only three Brazilian destination states, where should it start?

I used Python and Tableau to analyze **20,627 delivered orders** purchased from January through March 2018 across **27 destinations**. I ranked destinations by the number of orders that arrived **three or more calendar days after the estimated delivery date**.

## Key finding

**Start with Rio de Janeiro, São Paulo, and Minas Gerais.** Together, they accounted for **1,290 of 2,202 severely late deliveries (58.6%)**.

| Destination | Delivered orders | Late rate | Orders 3+ days late |
| --- | ---: | ---: | ---: |
| Rio de Janeiro (RJ) | 2,593 | 27.30% | 637 |
| São Paulo (SP) | 8,578 | 6.70% | 445 |
| Minas Gerais (MG) | 2,492 | 10.71% | 208 |

São Paulo had the lowest late rate of the three priority states and still ranked second in severe delays. It had more than three times the delivery volume of either of the other two. The count shows where the most orders were affected, while the rate shows how common delays were within each state.

## How it works

The Python script joins orders to customer destinations using `customer_id`. It keeps delivered orders with valid purchase, estimated delivery, and actual delivery dates and a matched destination. It compares the estimated and actual delivery dates in calendar days, then exports one row per destination for Tableau.

**Late rate** is the percentage of eligible orders that arrived at least one day after the estimated date. **Severely late orders** are the subset that arrived three or more days after that date.

## Reproduce the results

1. Download the [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).
2. Put `olist_orders_dataset.csv` and `olist_customers_dataset.csv` in `data/raw/`.
3. Run this command from the project root.

   ```bash
   python3 pipeline.py
   ```

The script generates `data/processed/delivery_by_state.csv`. Open that file in Tableau to recreate the chart.