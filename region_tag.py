import pandas as pd

customer_export = pd.read_csv("sample_customer_export.csv")
addresses_only = customer_export[customer_export["Address"].notna()]
addresses_only["Address"].to_csv("mailchimp_addresses.csv")