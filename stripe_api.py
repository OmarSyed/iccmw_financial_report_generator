import datetime
from copy import deepcopy

import pandas as pd
import stripe
import os

stripe.api_key = os.getenv('STRIPE_API_KEY')
stripe.api_version = os.getenv('STRIPE_API_VERSION')

def retrieve_data_with_starting_month(year: int, month: int, filename: str):
    global starting_month
    start_of_january = datetime.datetime(year, 1, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_feb = datetime.datetime(year, 2, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_mar = datetime.datetime(year, 3, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_apr = datetime.datetime(year, 4, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_may = datetime.datetime(year, 5, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_june = datetime.datetime(year, 6, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_jul = datetime.datetime(year, 7, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_aug = datetime.datetime(year, 8, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_sept = datetime.datetime(year, 9, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_oct = datetime.datetime(year, 10, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_nov = datetime.datetime(year, 11, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_dec = datetime.datetime(year, 12, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_jan_next_year = datetime.datetime(year + 1, 1, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    empty_dataframe: pd.DataFrame = pd.DataFrame({'Name': [],
                                                  'Amount': [],
                                                  'Created': [],
                                                  'Finalized': [],
                                                  'Email': [],
                                                  'Application Fee Amount': [],
                                                  'Description': []})
    jan_data = pd.DataFrame(deepcopy(empty_dataframe))
    feb_data = pd.DataFrame(deepcopy(empty_dataframe))
    mar_data = pd.DataFrame(deepcopy(empty_dataframe))
    apr_data = pd.DataFrame(deepcopy(empty_dataframe))
    may_data = pd.DataFrame(deepcopy(empty_dataframe))
    june_data = pd.DataFrame(deepcopy(empty_dataframe))
    jul_data = pd.DataFrame(deepcopy(empty_dataframe))
    aug_data = pd.DataFrame(deepcopy(empty_dataframe))
    sept_data = pd.DataFrame(deepcopy(empty_dataframe))
    oct_data = pd.DataFrame(deepcopy(empty_dataframe))
    nov_data = pd.DataFrame(deepcopy(empty_dataframe))
    dec_data = pd.DataFrame(deepcopy(empty_dataframe))
    if month == 1:
        starting_month = start_of_january
    elif month == 2:
        starting_month = start_of_feb
    elif month == 3:
        starting_month = start_of_mar
    elif month == 4:
        starting_month = start_of_apr
    elif month == 5:
        starting_month = start_of_may
    elif month == 6:
        starting_month = start_of_june
    elif month == 7:
        starting_month = start_of_jul
    elif month == 8:
        starting_month = start_of_aug
    elif month == 9:
        starting_month = start_of_sept
    elif month == 10:
        starting_month = start_of_oct
    elif month == 11:
        starting_month = start_of_nov
    elif month == 12:
        starting_month = start_of_dec
    for charge in stripe.Charge.list(created={"gte": int(starting_month)},
                                     expand=['data.balance_transaction', 'data.customer']).auto_paging_iter():
        if charge['status'] == 'succeeded':
            name = charge['billing_details']['name']
            created_date = datetime.datetime.fromtimestamp(charge['balance_transaction']['created'])
            finalized_date = datetime.datetime.fromtimestamp(charge['balance_transaction']['available_on'])
            amount = float(charge['amount']) / 100
            email = charge['billing_details']['email'] if charge['customer'] is None \
                else pd.NA if 'email' not in charge['customer'] else charge['customer']['email']
            description = charge['description']
            application_fee_amount = float(charge['balance_transaction']['fee']) / 100
            new_row = pd.DataFrame({'Name': [name],
                                    'Amount': [amount],
                                    'Created': [created_date],
                                    'Finalized': [finalized_date],
                                    'Email': [email],
                                    'Application Fee Amount': [application_fee_amount],
                                    'Description': [description]})
            if start_of_january <= charge['created'] < start_of_feb:
                jan_data = pd.concat([jan_data, new_row], ignore_index=True)
            elif start_of_feb <= charge['created'] < start_of_mar:
                feb_data = pd.concat([feb_data, new_row], ignore_index=True)
            elif start_of_mar <= charge['created'] < start_of_apr:
                mar_data = pd.concat([mar_data, new_row], ignore_index=True)
            elif start_of_apr <= charge['created'] < start_of_may:
                apr_data = pd.concat([apr_data, new_row], ignore_index=True)
            elif start_of_may <= charge['created'] < start_of_june:
                may_data = pd.concat([may_data, new_row], ignore_index=True)
            elif start_of_june <= charge['created'] < start_of_jul:
                june_data = pd.concat([june_data, new_row], ignore_index=True)
            elif start_of_jul <= charge['created'] < start_of_aug:
                jul_data = pd.concat([jul_data, new_row], ignore_index=True)
            elif start_of_aug <= charge['created'] < start_of_sept:
                aug_data = pd.concat([aug_data, new_row], ignore_index=True)
            elif start_of_sept <= charge['created'] < start_of_oct:
                sept_data = pd.concat([sept_data, new_row], ignore_index=True)
            elif start_of_oct <= charge['created'] < start_of_nov:
                oct_data = pd.concat([oct_data, new_row], ignore_index=True)
            elif start_of_nov <= charge['created'] < start_of_dec:
                nov_data = pd.concat([nov_data, new_row], ignore_index=True)
            elif start_of_dec <= charge['created'] < start_of_jan_next_year:
                dec_data = pd.concat([dec_data, new_row], ignore_index=True)

    result_dataframe = pd.concat({
                                  "January": jan_data,
                                  "February": feb_data,
                                  "March": mar_data,
                                  "April": apr_data,
                                  "May": may_data,
                                  "June": june_data,
                                  "July": jul_data,
                                  "August": aug_data,
                                  "September": sept_data,
                                  "October": oct_data,
                                  "November": nov_data,
                                  "December": dec_data}, axis=1)
    result_dataframe.reset_index(drop=True).to_csv(filename)


def retrieve_specific_month(year: int, month: int, filename: str):
    global starting_month
    global end_month
    global month_str
    start_of_january = datetime.datetime(year, 1, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_feb = datetime.datetime(year, 2, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_mar = datetime.datetime(year, 3, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_apr = datetime.datetime(year, 4, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_may = datetime.datetime(year, 5, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_june = datetime.datetime(year, 6, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_jul = datetime.datetime(year, 7, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_aug = datetime.datetime(year, 8, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_sept = datetime.datetime(year, 9, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_oct = datetime.datetime(year, 10, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_nov = datetime.datetime(year, 11, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_dec = datetime.datetime(year, 12, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    start_of_jan_next_year = datetime.datetime(year + 1, 1, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
    data = pd.DataFrame({'Name': [],
                         'Amount': [],
                         'Created': [],
                         'Finalized': [],
                         'Email': [],
                         'Application Fee Amount': [],
                         'Description': []})
    if month == 1:
        starting_month = start_of_january
        end_month = start_of_feb
        month_str = "January"
    elif month == 2:
        starting_month = start_of_feb
        end_month = start_of_mar
        month_str = "February"
    elif month == 3:
        starting_month = start_of_mar
        end_month = start_of_apr
        month_str = "March"
    elif month == 4:
        starting_month = start_of_apr
        end_month = start_of_may
        month_str = "April"
    elif month == 5:
        starting_month = start_of_may
        end_month = start_of_june
        month_str = "May"
    elif month == 6:
        starting_month = start_of_june
        end_month = start_of_jul
        month_str = "June"
    elif month == 7:
        starting_month = start_of_jul
        end_month = start_of_aug
        month_str = "July"
    elif month == 8:
        starting_month = start_of_aug
        end_month = start_of_sept
        month_str = "August"
    elif month == 9:
        starting_month = start_of_sept
        end_month = start_of_oct
        month_str = "September"
    elif month == 10:
        starting_month = start_of_oct
        end_month = start_of_nov
        month_str = "October"
    elif month == 11:
        starting_month = start_of_nov
        end_month = start_of_dec
        month_str = "November"
    elif month == 12:
        starting_month = start_of_dec
        end_month = start_of_jan_next_year
        month_str = "December"
    for charge in stripe.Charge.list(created={"gte": int(starting_month), "lt": int(end_month)},
                                     expand=['data.balance_transaction', 'data.customer']).auto_paging_iter():
        if charge['status'] == 'succeeded':
            name = charge['billing_details']['name']
            created_date = datetime.datetime.fromtimestamp(charge['balance_transaction']['created'])
            finalized_date = datetime.datetime.fromtimestamp(charge['balance_transaction']['available_on'])
            amount = float(charge['amount']) / 100
            email = charge['billing_details']['email'] if charge['customer'] is None \
                else pd.NA if 'email' not in charge['customer'] else charge['customer']['email']
            description = charge['description']
            application_fee_amount = float(charge['balance_transaction']['fee']) / 100
            new_row = pd.DataFrame({'Name': [name],
                                    'Amount': [amount],
                                    'Created': [created_date],
                                    'Finalized': [finalized_date],
                                    'Email': [email],
                                    'Application Fee Amount': [application_fee_amount],
                                    'Description': [description]})
            data = pd.concat([data, new_row], ignore_index=True)
    result_dataframe = pd.concat({month_str: data}, axis=1)
    result_dataframe.reset_index(drop=True).to_csv(filename)
