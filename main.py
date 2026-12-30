# import stripe
# import datetime
# import pandas as pd


# jan_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# feb_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [],'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# mar_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# apr_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# may_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# june_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                           'Application Fee Amount': [], 'Description': []})
# jul_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# aug_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# sept_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                           'Application Fee Amount': [], 'Description': []})
# oct_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# nov_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
# dec_data = pd.DataFrame({'Name': [], 'Amount':[], 'Created': [], 'Finalized': [], 'Email': [],
#                          'Application Fee Amount': [], 'Description': []})
#
# stripe.api_key = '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'
# stripe.api_version = "2025-07-30.preview"
# year = int(input('What year are you looking to generate a Stripe report for? '))
# month = int(input('What month do you want to start with? Please enter a number between 1 and 12: '))
#
# start_of_january = datetime.datetime(year, 1, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_feb = datetime.datetime(year, 2, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_mar = datetime.datetime(year, 3, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_apr = datetime.datetime(year, 4, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_may = datetime.datetime(year, 5, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_june = datetime.datetime(year, 6, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_jul = datetime.datetime(year, 7, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_aug = datetime.datetime(year, 8, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_sept = datetime.datetime(year, 9, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_oct = datetime.datetime(year, 10, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_nov = datetime.datetime(year, 11, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_dec = datetime.datetime(year, 12, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
# start_of_jan_2026 = datetime.datetime(2026, 1, 1, 0, 0, 0, tzinfo=datetime.timezone.utc).timestamp()
#
# for charge in stripe.Charge.list(created={"gte": int(start_of_january)}, expand=['data.balance_transaction', 'data.customer']).auto_paging_iter():
#     if charge['status'] == 'succeeded':
#         name = charge['billing_details']['name']
#         created_date = datetime.datetime.fromtimestamp(charge['balance_transaction']['created'])
#         finalized_date = datetime.datetime.fromtimestamp(charge['balance_transaction']['available_on'])
#         amount = float(charge['amount']) / 100
#         email = charge['billing_details']['email'] if charge['customer'] is None \
#             else pd.NA if 'email' not in charge['customer'] else charge['customer']['email']
#         description = charge['description']
#         application_fee_amount = float(charge['balance_transaction']['fee']) / 100
#         # print(f'Name: {name}\nCreated: {created_date}\nAmount: {amount}\nEmail: {email}\nDescription: {description}\n'
#         #       f'Application fee amount: {application_fee_amount}')
#         # print(charge)
#         new_row = pd.DataFrame({'Name': [name],
#                                 'Amount':[amount],
#                                 'Created': [created_date],
#                                 'Finalized': [finalized_date],
#                                 'Email': [email],
#                                 'Application Fee Amount': [application_fee_amount],
#                                 'Description': [description]})
#         if start_of_january <= charge['created'] < start_of_feb:
#             jan_data = pd.concat([jan_data, new_row], ignore_index=True)
#         elif start_of_feb <= charge['created'] < start_of_mar:
#             feb_data = pd.concat([feb_data, new_row], ignore_index=True)
#         elif start_of_mar <= charge['created'] < start_of_apr:
#             mar_data = pd.concat([mar_data, new_row], ignore_index=True)
#         elif start_of_apr <= charge['created'] < start_of_may:
#             apr_data = pd.concat([apr_data, new_row], ignore_index=True)
#         elif start_of_may <= charge['created'] < start_of_june:
#             may_data = pd.concat([may_data, new_row], ignore_index=True)
#         elif start_of_june <= charge['created'] < start_of_jul:
#             june_data = pd.concat([june_data, new_row], ignore_index=True)
#         elif start_of_jul <= charge['created'] < start_of_aug:
#             jul_data = pd.concat([jul_data, new_row], ignore_index=True)
#         elif start_of_aug <= charge['created'] < start_of_sept:
#             aug_data = pd.concat([aug_data, new_row], ignore_index=True)
#         elif start_of_sept <= charge['created'] < start_of_oct:
#             sept_data = pd.concat([sept_data, new_row], ignore_index=True)
#         elif start_of_oct <= charge['created'] < start_of_nov:
#             oct_data = pd.concat([oct_data, new_row], ignore_index=True)
#         elif start_of_nov <= charge['created'] < start_of_dec:
#             nov_data = pd.concat([nov_data, new_row], ignore_index=True)
#         elif start_of_dec <= charge['created'] < start_of_jan_2026:
#             dec_data = pd.concat([dec_data, new_row], ignore_index=True)
# # for pay_intent in stripe.PaymentIntent.list(limit=3, expand=['data.latest_charge.balance_transaction']):
# #     print(pay_intent)
# # for charge in stripe.Charge.list(limit=3, expand=['data.balance_transaction', 'data.customer']):
# #     print(charge)
# result_dataframe = pd.concat({"January": jan_data, "February": feb_data, "March": mar_data,
#                               "April": apr_data, "May": may_data, "June": june_data, "July": jul_data, "August": aug_data,
#                               "September": sept_data, "October": oct_data, "November": nov_data, "December": dec_data},
#                              axis=1)
#
# result_dataframe.reset_index(drop=True).to_csv('2025-Yearly-Stripe-Transactions.csv')
# # print(result_dataframe)

import stripe_api

iccmw_report_filename: str = input('Please enter the name you want for your report: ')
stripe_api.retrieve_data_with_starting_month(2026, 1, iccmw_report_filename)
