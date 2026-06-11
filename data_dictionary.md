# Data Dictionary

## 01_fund_master

amfi_code
- Type: Integer
- Description: Unique mutual fund scheme code

fund_house
- Type: String
- Description: Asset management company

scheme_name
- Type: String
- Description: Mutual fund scheme name

category
- Type: String
- Description: Fund category

risk_category
- Type: String
- Description: Risk level

## 02_nav_history

amfi_code
- Type: Integer
- Description: Scheme code

date
- Type: Date

nav
- Type: Float
- Description: Net Asset Value

## 08_investor_transactions

investor_id
- Type: String

amount_inr
- Type: Float

transaction_type
- Type: String

state
- Type: String