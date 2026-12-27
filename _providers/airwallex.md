---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 69.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Airwallex Agentic Access
  operation_count: 18
  slug: airwallex-agentic-access
  summary_line: 18 operations · 10 acting
api_count: 2
apis:
- description: The Airwallex Payment Acceptance API enables businesses to accept online payments globally. Supports credit and debit cards, local payment methods, and 3D Secure. Available as hosted checkout or embed
  name: Airwallex Payment Acceptance API
  slug: payment-acceptance
- description: The Airwallex Global Accounts API enables businesses to create and manage multi-currency accounts. Supports account creation, balance management, account statements, and receiving funds in multiple cu
  name: Airwallex Global Accounts API
  slug: global-accounts
- description: The Airwallex Payouts API enables businesses to send cross-border payments to suppliers, contractors, and employees globally. Supports bank transfers to 150+ countries, bulk payouts, and beneficiary m
  name: Airwallex Payouts API
  slug: payouts
- description: The Airwallex FX API provides access to real-time foreign exchange rates and currency conversion. Supports spot conversions, rate quotes, and conversion history for 60+ currencies.
  name: Airwallex FX API
  slug: fx
- description: The Airwallex Issuing API enables businesses to create and manage virtual and physical corporate cards for employee spending. Supports card issuance, spend controls, transaction management, and expens
  name: Airwallex Issuing API
  slug: issuing
- description: The Airwallex Platform API enables businesses to embed financial services into their products. Supports merchant onboarding, sub-account management, platform payments, and split payouts for marketplac
  name: Airwallex Platform API
  slug: platform
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'The Account Capability resource represents [capabilities](/docs/connected-accounts/about/account-capabilities) you can enable or query on your Airwallex account like accepting card payments or making '
  name: Airwallex Account Capability > Account Capability API
  slug: airwallex-account-capability-account-capability-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages selectable values for custom accounting fields used when coding Airwallex Spend transactions.
  name: Airwallex Accounting > Accounting Field Values API
  slug: airwallex-accounting-accounting-field-values-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages custom accounting fields that define additional accounting dimensions for Airwallex Spend, such as projects or cost centers.
  name: Airwallex Accounting > Accounting Fields API
  slug: airwallex-accounting-accounting-fields-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages General Ledger (GL) account entries used when coding Airwallex Spend transactions, such as expenses and bills.
  name: Airwallex Accounting > General Ledger Accounts API
  slug: airwallex-accounting-general-ledger-accounts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages tax codes used when coding Airwallex Spend transactions, such as expenses and bills.
  name: Airwallex Accounting > Tax Codes API
  slug: airwallex-accounting-tax-codes-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Airwallex uses an [API key](/docs/developer-tools/api/manage-api-keys) and Client ID to authenticate requests. You authenticate by exchanging your API key and Client ID for a short-lived access token,
  name: Airwallex Authentication > Authentication API
  slug: airwallex-authentication-authentication-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Authorize to use embedded components.
  name: Airwallex Authentication > Embedded Components API
  slug: airwallex-authentication-embedded-components-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The Auto Payments > Auto Payments API from Airwallex, for auto payments > auto payments.
  name: Airwallex Auto Payments > Auto Payments API
  slug: airwallex-auto-payments-auto-payments-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Billing Checkout](/docs/billing/billing-components/checkout/hosted-billing-checkout) manages the setup and lifecycle of an Airwallex-hosted customer checkout experience, enabling customers to confi
  name: Airwallex Billing > Billing Checkouts API
  slug: airwallex-billing-billing-checkouts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Billing Customer](/docs/billing/billing-components/customers) is an individual or business who purchases or subscribes to your products or services.
  name: Airwallex Billing > Billing Customers API
  slug: airwallex-billing-billing-customers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A Billing Transaction describes a transaction on your invoice such as a payment or refund.
  name: Airwallex Billing > Billing Transactions API
  slug: airwallex-billing-billing-transactions-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: '[Coupon](/docs/billing/billing-components/coupons/coupons) management APIs for creating and managing coupon templates.'
  name: Airwallex Billing > Coupons API
  slug: airwallex-billing-coupons-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Issue a [Credit Note](/docs/billing/invoicing/credit-notes) to adjust the amount of a finalized invoice.
  name: Airwallex Billing > Credit Notes API
  slug: airwallex-billing-credit-notes-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: An [Invoice](/docs/billing/invoicing/get-started-with-invoicing) represents an official request for payment that details products or services purchased, pricing and payment instructions. It can be iss
  name: Airwallex Billing > Invoices API
  slug: airwallex-billing-invoices-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Meter](/docs/billing/usage-based-billing/meters) defines how to aggregate usage events over a billing period to determine how much a customer should be billed.
  name: Airwallex Billing > Meters API
  slug: airwallex-billing-meters-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Payment Source](/docs/billing/billing-components/payment-sources) represents a [Billing Customer](/docs/api/billing/billing_customers)'s funding instrument that can be used to pay for invoices.
  name: Airwallex Billing > Payment Sources API
  slug: airwallex-billing-payment-sources-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Price](/docs/billing/billing-components/prices) defines the pricing information for a [Product](/docs/api/billing/products) such as amount, currency, and billing frequency. A Product can have multi
  name: Airwallex Billing > Prices API
  slug: airwallex-billing-prices-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: '[Products](/docs/billing/billing-components/products) represent the goods or services you offer to customers (e.g. books, memberships). When associated with [Prices](/docs/api/billing/prices), they ca'
  name: Airwallex Billing > Products API
  slug: airwallex-billing-products-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Subscription](/docs/billing/subscriptions/get-started-with-subscription-management) manages the billing lifecycle for the recurring products or services that a customer purchases. One or more Produ
  name: Airwallex Billing > Subscriptions API
  slug: airwallex-billing-subscriptions-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Usage Event](/docs/billing/usage-based-billing/usage-events) represents a customer's usage of a product at a specific timestamp.
  name: Airwallex Billing > Usage Events API
  slug: airwallex-billing-usage-events-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Checkout Session](/docs/payments/integration-options/web-checkout/checkout-session/quickstart) manages the setup and lifecycle of an Airwallex-hosted customer checkout experience, including billing
  name: Airwallex Checkout > Checkout Sessions API
  slug: airwallex-checkout-checkout-sessions-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The Confirmation Letter > Confirmation Letter API from Airwallex, for confirmation letter > confirmation letter.
  name: Airwallex Confirmation Letter > Confirmation Letter API
  slug: airwallex-confirmation-letter-confirmation-letter-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Different types of balances such as available and pending can be retrieved to reflect the present balances under your Airwallex account.
  name: Airwallex Core Resources > Balances API
  slug: airwallex-core-resources-balances-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Deposits are transfers made into your Airwallex account via Global Accounts, Airwallex Pay, or Aggregate Funds for adding funds or collecting funds from third parties.
  name: Airwallex Core Resources > Deposits API
  slug: airwallex-core-resources-deposits-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Direct Debits are transactions that third party made to pull funds out of your Airwallex account.
  name: Airwallex Core Resources > Direct Debits API
  slug: airwallex-core-resources-direct-debits-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: '[Global Accounts](/docs/accounts/get-started/global-accounts) are foreign currency accounts that function as local bank accounts. They can be used to collect funds from around the world. You get accou'
  name: Airwallex Core Resources > Global Accounts API
  slug: airwallex-core-resources-global-accounts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: '[Linked Accounts](/docs/global-treasury/get-started/linked-accounts) are external financial accounts associated with your Airwallex account. You can use Linked Accounts to fund your Airwallex wallet v'
  name: Airwallex Core Resources > Linked Accounts API
  slug: airwallex-core-resources-linked-accounts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The Accounts resource represents an Airwallex account, which serves as the main container for a customer’s financial data—including wallet balances, financial transactions, cards, and more. This resou
  name: Airwallex Embedded Finance > Accounts API
  slug: airwallex-embedded-finance-accounts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [Scale Charge](/docs/connected-accounts/move-funds/charges) can be used to charge a Connected Account and credit the Platform account's wallet. This action may support processing fees and charges fr
  name: Airwallex Embedded Finance > Charges API
  slug: airwallex-embedded-finance-charges-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'A [Connected Account Transfer](/docs/connected-accounts/move-funds/connected-account-(ca)-transfers) can be used to send funds directly from a Platform Account or Connected Account to another Account '
  name: Airwallex Embedded Finance > Connected Account Transfers API
  slug: airwallex-embedded-finance-connected-account-transfers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Airwallex Hosted Flows enable a Platform to redirect end users into Airwallex-hosted web pages to complete a variety of activity flows. Platforms can deliver hosted flows via a secure, short-lived lin
  name: Airwallex Embedded Finance > Hosted Flows API
  slug: airwallex-embedded-finance-hosted-flows-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Invitation Links are used by platforms or partners to manage Scale Connect invitation links.
  name: Airwallex Embedded Finance > Invitation Links API
  slug: airwallex-embedded-finance-invitation-links-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The Offboarding API allows platforms to programmatically submit offboarding requests for connected accounts and query the status of submitted offboardings. Create an offboarding raises an Airwallex Op
  name: Airwallex Embedded Finance > Offboardings API
  slug: airwallex-embedded-finance-offboardings-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manage platform liquidity programs, spending accounts, transactions, and fund deposit and withdrawal.
  name: Airwallex Embedded Finance > Platform Liquidity Programs API
  slug: airwallex-embedded-finance-platform-liquidity-programs-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Generate reports to understand the activity of your Platform account and connected accounts. Use [Create Platform report](/docs/api/scale/platform_reports/create) to obtain a report id, followed by [G
  name: Airwallex Embedded Finance > Platform Reports API
  slug: airwallex-embedded-finance-platform-reports-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A PSP Settlement Deposit is a deposit made by a PSP into a holding account. It is associated with a PSP Settlement Intent. Airwallex provides the Platform with a **holding account**, set up by a Airwa
  name: Airwallex Embedded Finance > PSP Settlement Deposits API
  slug: airwallex-embedded-finance-psp-settlement-deposits-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'A PSP settlement intent represents a settlement with a PSP in a particular currency. Each PSP settlement intent is associated with one or more PSP settlement deposits by `settlement_reference`. After '
  name: Airwallex Embedded Finance > PSP Settlement Intents API
  slug: airwallex-embedded-finance-psp-settlement-intents-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Platforms must share PSP Settlement Split information with Airwallex before funds settle to the holding account, by calling the [Split a PSP Settlement Intent API](/docs/api/scale/psp_settlement_split
  name: Airwallex Embedded Finance > PSP Settlement Splits API
  slug: airwallex-embedded-finance-psp-settlement-splits-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The [Financial Reports](/docs/global-treasury/reporting/financial-reports) resources provide the capability to create and get the contents of reports on your Airwallex account's historical transaction
  name: Airwallex Finance > Financial Reports API
  slug: airwallex-finance-financial-reports-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The Finance > Financial Transactions API from Airwallex, for finance > financial transactions.
  name: Airwallex Finance > Financial Transactions API
  slug: airwallex-finance-financial-transactions-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'Represents the set of endpoints you use to track and manage payment [settlements](/docs/payments/about-airwallex-payments/settle-into-your-airwallex-balance) that contribute to your Airwallex account '
  name: Airwallex Finance > Settlements API
  slug: airwallex-finance-settlements-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can view authorizations such as pre auth and capture processed against individual cards or for all cards created within your organisation.
  name: Airwallex Issuing > Authorizations API
  slug: airwallex-issuing-authorizations-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **[transaction event](/docs/issuing/transactions/transaction-lifecycle/transaction-events-and-categories)** is the most granular level of the three-level transaction model (**Lifecycle → Card Transa
  name: Airwallex Issuing > Card Transaction Events API
  slug: airwallex-issuing-card-transaction-events-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **lifecycle** is the top level of the three-level transaction model (**Lifecycle → Card Transaction → Transaction Event**). It is a container that groups all related card transactions and transactio
  name: Airwallex Issuing > Card Transaction Lifecycles API
  slug: airwallex-issuing-card-transaction-lifecycles-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'A **card transaction** is the middle level of the three-level transaction model (**Lifecycle → Card Transaction → Transaction Event**). It groups related transaction events and represents Airwallex''s '
  name: Airwallex Issuing > Card Transactions API
  slug: airwallex-issuing-card-transactions-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can create [cardholders](/docs/issuing/get-started/create-cardholders), which are authorized representatives of your business that can be issued cards. Please note, this API version is incompatibl
  name: Airwallex Issuing > Cardholders API
  slug: airwallex-issuing-cardholders-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can create [virtual cards](/docs/issuing/get-started/create-cards) associated with your organisation, these cards can be single or multi-usage and be restricted by merchant code, currency and tran
  name: Airwallex Issuing > Cards API
  slug: airwallex-issuing-cards-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can view config for cards such as default and maximum limit when creating card and remote auth setting to process authorization on your side.
  name: Airwallex Issuing > Config API
  slug: airwallex-issuing-config-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Query and manage digital wallet tokens.
  name: Airwallex Issuing > Digital Wallet Tokens API
  slug: airwallex-issuing-digital-wallet-tokens-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Searches [Merchant Brands](/docs/issuing/card-controls/authorization-controls/merchant-brand-transaction-categories), primarily for configuring the set of Merchant Brand unique identifiers permitted o
  name: Airwallex Issuing > Merchant Brands API
  slug: airwallex-issuing-merchant-brands-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can create a [dispute](/docs/issuing/transactions/handle-transaction-disputes) for a card transaction. You can also update/submit/cancel it.
  name: Airwallex Issuing > Transaction Disputes API
  slug: airwallex-issuing-transaction-disputes-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can view [transactions](/docs/issuing/transactions/retrieve-card-transactions) processed against individual cards or for all cards created within your organisation.
  name: Airwallex Issuing > Transactions API
  slug: airwallex-issuing-transactions-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The **Config** API allows you to query for active merchant configurations.
  name: Airwallex Payment Acceptance > Config API
  slug: airwallex-payment-acceptance-config-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A conversion quote locks the conversion rate between the merchant and shopper currencies for a certain period of time. Merchants can repeatedly use it to price payments in the shopper's local currency
  name: Airwallex Payment Acceptance > Conversion Quotes API
  slug: airwallex-payment-acceptance-conversion-quotes-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **[Customer Balance Transaction](/docs/payments/payment-methods/global/bank-transfer/customer-balance-transactions)** records a change in the balance of funds that Airwallex holds and returns on beh
  name: Airwallex Payment Acceptance > Customer Balance Transactions API
  slug: airwallex-payment-acceptance-customer-balance-transactions-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: '**Customer** is an API resource for you to save your customer''s information, which is required by the [Payment Method](/docs/api/payments/payment_methods) and [Payment Consent](/docs/api/payments/paym'
  name: Airwallex Payment Acceptance > Customers API
  slug: airwallex-payment-acceptance-customers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The **Customs Declaration** API help merchants to complete customs clearance process as regulation required. This API applies only to China customs requirements and workflows.
  name: Airwallex Payment Acceptance > Customs Declarations API
  slug: airwallex-payment-acceptance-customs-declarations-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The **[Funds Split Reversal](/docs/payments-for-platforms/airwallex-gateway/manage-funds-split)** API helps you reverse an existing **Funds Split** made to a connected account, either entirely or part
  name: Airwallex Payment Acceptance > Funds Split Reversals API
  slug: airwallex-payment-acceptance-funds-split-reversals-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **[Funds Split](/docs/payments-for-platforms/airwallex-gateway/manage-funds-split)** will guide you through the process to divide part of the collected funds to another destination before settling t
  name: Airwallex Payment Acceptance > Funds Splits API
  slug: airwallex-payment-acceptance-funds-splits-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **Payment Attempt** object is created whenever a customer makes a payment with the chosen Payment Method. This API allows you to find out how your customer paid for your order. A customer may attemp
  name: Airwallex Payment Acceptance > Payment Attempts API
  slug: airwallex-payment-acceptance-payment-attempts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: '**Payment Consent** is an API resource to represent the agreement between merchant and Customer of making subsequent payments using the provided Payment Method. In general, we can categorize the usage'
  name: Airwallex Payment Acceptance > Payment Consents API
  slug: airwallex-payment-acceptance-payment-consents-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'A [dispute](/docs/payments/payment-operations/disputes) occurs when a shopper contests legitimacy of a payment. **PaymentDispute** APIs will enable you to manage your dispute events removing the need '
  name: Airwallex Payment Acceptance > Payment Disputes API
  slug: airwallex-payment-acceptance-payment-disputes-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **[Payment Intent](/docs/payments/get-started/using-payments-intent-api)** guides you through the process of collecting a payment from your customer. It tracks a payment when your customer first che
  name: Airwallex Payment Acceptance > Payment Intents API
  slug: airwallex-payment-acceptance-payment-intents-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The **[Payment Links](/docs/payments/integration-options/invoices-and-payment-links/payment-links)** API allows you to accept payments from shoppers using a payment link URL. The payment link URL take
  name: Airwallex Payment Acceptance > Payment Links API
  slug: airwallex-payment-acceptance-payment-links-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **Payment Method** represents the funding source that belongs to a [Customer](/docs/api/payments/customers) and is used to bind to one or several [Payment Consents](/docs/api/payments/payment_consen
  name: Airwallex Payment Acceptance > Payment Methods API
  slug: airwallex-payment-acceptance-payment-methods-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: All card schemes publish account range information which helps understand the product, issuer country code, issuer name etc. Hence, merchants can request account range data under a particular PAN ther
  name: Airwallex Payment Acceptance > Reference Data API
  slug: airwallex-payment-acceptance-reference-data-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The **[Refund](/docs/payments/payment-operations/manage-payments/refunds)** API allows you to refund a succeeded payment back to the payment method used by your customer. The refund amount must be equ
  name: Airwallex Payment Acceptance > Refunds API
  slug: airwallex-payment-acceptance-refunds-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Use the Settlement Record API to receive the full settlement details of a particular settlement batch or payment intent. The Settlement Record API provides the same information as the [Settlement Repo
  name: Airwallex Payment Acceptance > Settlement Records API
  slug: airwallex-payment-acceptance-settlement-records-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A **[Terminal](/docs/payments/integration-options/pos-payments)** represents a physical device that can process payments. This API allows you to manage terminals, including creating, retrieving, updat
  name: Airwallex Payment Acceptance > Terminals API
  slug: airwallex-payment-acceptance-terminals-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A [batch transfer](/docs/payouts/batch-transfers/create-a-batch-transfer) resource is created when you want to create multiple transfers with one fund deduction from your funding source. You can creat
  name: Airwallex Payouts > Batch Transfers API
  slug: airwallex-payouts-batch-transfers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'A [beneficiary](/docs/payouts/beneficiaries/create-beneficiaries) resource needs to be created before a payment can be made, the beneficiary notes the individual or organization being paid along with '
  name: Airwallex Payouts > Beneficiaries API
  slug: airwallex-payouts-beneficiaries-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: By default you make payments from yourself therefore this resource is optional. However if your Airwallex Account allows paying on behalf of others, you can create new [payers](/docs/payouts/payers/cr
  name: Airwallex Payouts > Payers API
  slug: airwallex-payouts-payers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'A [transfer](/docs/payouts/transfers/create-a-transfer) resource is created when you send funds to a beneficiary, it details the beneficiary, bank details, the amount being paid, its status and other '
  name: Airwallex Payouts > Transfers API
  slug: airwallex-payouts-transfers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The **Fraud Feedback** API may be used to confirm whether an issuing transaction was authorized or not authorized by the cardholder. A transaction confirmed to be authorized will allow Airwallex to be
  name: Airwallex Risk > Fraud Feedback (Issuing) API
  slug: airwallex-risk-fraud-feedback-issuing-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: As part of reviewing customer profiles and activity, Airwallex may request additional information about an account by raising an [RFI](/docs/global-treasury/risk/rfi-(request-for-information)). Airwal
  name: Airwallex Risk > Request for Information (RFI) API
  slug: airwallex-risk-request-for-information-rfi-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'The Risk Reports API lets merchants self-serve their own risk datasets. The currently supported report type is `PAYMENT_FRAUD_REPORT`, which contains payment fraud data reported through acquirer TC40 '
  name: Airwallex Risk > Risk Reports API
  slug: airwallex-risk-risk-reports-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manage sellers for your [Merchant of Record](/docs/payments/merchant-of-record) (MoR) account.
  name: Airwallex Risk > Sellers API
  slug: airwallex-risk-sellers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'The [Watchlist](/docs/payments/payment-operations/fraud-prevention/list-management) API is an automated tool for transaction verification and fraud prevention. With this API, merchants can create and '
  name: Airwallex Risk > Watchlist API
  slug: airwallex-risk-watchlist-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Get activity logs of the login account.
  name: Airwallex Security > Activity Log API
  slug: airwallex-security-activity-log-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'Simulate the [status transition of a connected account](/docs/developer-tools/sandbox-environment/connected-accounts/simulate-connected-account-status-transition) through its lifecycle in the sandbox '
  name: Airwallex Simulation (Sandbox Only) > Accounts API
  slug: airwallex-simulation-sandbox-only-accounts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Simulate billing operations in the sandbox environment.
  name: Airwallex Simulation (Sandbox Only) > Billing API
  slug: airwallex-simulation-sandbox-only-billing-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can receive funds into your [Airwallex Wallet](/docs/global-treasury/understanding-global-treasury/treasury-concepts#wallet) via bank transfers to [Global Accounts](/docs/api/business_accounts/glo
  name: Airwallex Simulation (Sandbox Only) > Deposits API
  slug: airwallex-simulation-sandbox-only-deposits-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can simulate transactions on cards issued by Airwallex and KYC processes of cardholders. Find out more about [generating card issuing transactions](/docs/developer-tools/sandbox-environment/issuin
  name: Airwallex Simulation (Sandbox Only) > Issuing API
  slug: airwallex-simulation-sandbox-only-issuing-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Simulate the [Linked Account](/docs/developer-tools/sandbox-environment/linked-accounts) lifecycle scenarios in the sandbox environment.
  name: Airwallex Simulation (Sandbox Only) > Linked Accounts API
  slug: airwallex-simulation-sandbox-only-linked-accounts-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Simulate status transitions for connected account offboarding in the sandbox environment.
  name: Airwallex Simulation (Sandbox Only) > Offboardings API
  slug: airwallex-simulation-sandbox-only-offboardings-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Simulate [shopper actions](/docs/developer-tools/sandbox-environment/payments/simulate-shopper-action) on dispute in the sandbox environment.
  name: Airwallex Simulation (Sandbox Only) > Payment Acceptance API
  slug: airwallex-simulation-sandbox-only-payment-acceptance-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Simulate the creation and closure of [RFI](/docs/developer-tools/sandbox-environment/risk/simulate-rfi-sessions) in the sandbox environment.
  name: Airwallex Simulation (Sandbox Only) > Request for Information (RFI) API
  slug: airwallex-simulation-sandbox-only-request-for-information-rfi-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A Terminal represents a virtual point-of-sale (POS) device registered in the sandbox environment for testing in-person payment flows.
  name: Airwallex Simulation (Sandbox Only) > Terminal Simulation API
  slug: airwallex-simulation-sandbox-only-terminal-simulation-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Simulate the [transfer lifecycle](/docs/developer-tools/sandbox-environment/payouts/simulate-transfer-status-transition) scenarios in the sandbox environment.
  name: Airwallex Simulation (Sandbox Only) > Transfers API
  slug: airwallex-simulation-sandbox-only-transfers-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages [bills](/docs/spend/accounts-payable/bills-via-api) representing accounts payable obligations. Supports retrieval, listing with filters, and sync status updates for integration with external a
  name: Airwallex Spend > Bills API
  slug: airwallex-spend-bills-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: 'Manages [expenses](/docs/spend/get-started/get-your-card-expenses) associated with corporate card transactions. Supports approval workflows, receipt attachments, accounting field categorization, line '
  name: Airwallex Spend > Expenses API
  slug: airwallex-spend-expenses-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages [purchase orders](/docs/spend/accounts-payable/purchase-orders-via-api) for tracking vendor commitments and spend. Supports creation, retrieval, listing with filters, and sync status updates f
  name: Airwallex Spend > Purchase Orders API
  slug: airwallex-spend-purchase-orders-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages out-of-pocket expense [reimbursements](/docs/spend/expenses/reimbursements-via-api), including individual requests and grouped reports. Supports approval workflows, receipt attachments, paymen
  name: Airwallex Spend > Reimbursements API
  slug: airwallex-spend-reimbursements-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Manages [vendor records](/docs/spend/accounts-payable/vendors-via-api) for accounts payable and purchase order workflows. Supports vendor creation, retrieval, listing with filters, and sync status upd
  name: Airwallex Spend > Vendors API
  slug: airwallex-spend-vendors-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A Connected Store object represents an e-commerce store that is owned by the account and was ever connected to Airwallex.
  name: Airwallex Supporting Services > Connected Stores API
  slug: airwallex-supporting-services-connected-stores-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Represents files uploaded to Airwallex for secure storage and retrieval via download links. Each file can be referenced in other API endpoints using its unique file identifier.
  name: Airwallex Supporting Services > File Service API
  slug: airwallex-supporting-services-file-service-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Reference data made available to support the usage of the Airwallex platform.
  name: Airwallex Supporting Services > Reference Data API
  slug: airwallex-supporting-services-reference-data-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A beneficiary tax profile holds the US tax information collected from a recipient via an underlying W-9 or W-8 form. It is created per recipient (identified by `external_id`) and is used as the source
  name: Airwallex Tax > Beneficiary Tax Profiles API
  slug: airwallex-tax-beneficiary-tax-profiles-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: A beneficiary tax statement is an annual 1099 form (1099-NEC or 1099-K) aggregating the taxable payments made to a recipient in a tax year, together with payer and recipient information. Use these API
  name: Airwallex Tax > Beneficiary Tax Statements API
  slug: airwallex-tax-beneficiary-tax-statements-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The [Amendments](/docs/transactional-fx/amendments/conversion-amendments) resource provides the capability to make changes to existing conversions. Right now, the only supported amendment type is a fu
  name: Airwallex Transactional FX > Conversion Amendments API
  slug: airwallex-transactional-fx-conversion-amendments-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: The [Conversion](/docs/transactional-fx/get-started/create-a-conversion) resources provide capability to create transactions that convert from one currency into another. The transaction will result in
  name: Airwallex Transactional FX > Conversion API
  slug: airwallex-transactional-fx-conversion-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Create a [quote](/docs/transactional-fx/get-started/choose-your-fx-solution/quotes) that can be used in a subsequent conversion request during the requested validity period.
  name: Airwallex Transactional FX > Quotes API
  slug: airwallex-transactional-fx-quotes-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: You can retrieve the current [rates](/docs/transactional-fx/get-started/choose-your-fx-solution/rates) that a conversion request would be booked at.
  name: Airwallex Transactional FX > Rates API
  slug: airwallex-transactional-fx-rates-api
- baseURL: https://api.airwallex.com
  baseurl_source: declared
  description: Subscribe to real-time events from Airwallex organizations or accounts via [webhooks](/docs/developer-tools/webhooks/webhooks-overview). The event types available to you are limited by the [API key sc
  name: Airwallex Webhooks > Webhooks API
  slug: airwallex-webhooks-webhooks-api
artifact_total: 190
asyncapis:
- description: ''
  name: Airwallex Webhooks
  slug: airwallex-webhooks
collections:
- collection_type: postman
  name: Airwallex Open Authentication API
  slug: postman-airwallex-authentication-api
- collection_type: postman
  name: Airwallex Open Authentication Balances API
  slug: postman-airwallex-balances-api
- collection_type: postman
  name: Airwallex Open Authentication Beneficiaries API
  slug: postman-airwallex-beneficiaries-api
- collection_type: postman
  name: Airwallex Open Authentication Customers API
  slug: postman-airwallex-customers-api
- collection_type: postman
  name: Airwallex Open Authentication Payment Intents API
  slug: postman-airwallex-payment-intents-api
- collection_type: postman
  name: Airwallex Open Authentication Payouts API
  slug: postman-airwallex-payouts-api
- collection_type: postman
  name: Airwallex Open Authentication Refunds API
  slug: postman-airwallex-refunds-api
- collection_type: postman
  name: Airwallex Open Authentication Transfers API
  slug: postman-airwallex-transfers-api
- collection_type: open
  name: Airwallex Open Authentication API
  slug: open-airwallex-authentication-api
- collection_type: open
  name: Airwallex Open Authentication Balances API
  slug: open-airwallex-balances-api
- collection_type: open
  name: Airwallex Open Authentication Beneficiaries API
  slug: open-airwallex-beneficiaries-api
- collection_type: open
  name: Airwallex Open Authentication Customers API
  slug: open-airwallex-customers-api
- collection_type: open
  name: Airwallex Open Authentication Payment Intents API
  slug: open-airwallex-payment-intents-api
- collection_type: open
  name: Airwallex Open Authentication Payouts API
  slug: open-airwallex-payouts-api
- collection_type: open
  name: Airwallex Open Authentication Refunds API
  slug: open-airwallex-refunds-api
- collection_type: open
  name: Airwallex Open Authentication Transfers API
  slug: open-airwallex-transfers-api
- collection_type: open
  name: Airwallex Open API
  slug: open-airwallex
common:
- group: other
  href: https://artifacts.apis.io/airwallex/overlays/airwallex-authentication-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airwallex-authentication-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airwallex/overlays/airwallex-balances-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airwallex-balances-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airwallex/overlays/airwallex-beneficiaries-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airwallex-beneficiaries-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airwallex/overlays/airwallex-customers-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airwallex-customers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airwallex/overlays/airwallex-payment-intents-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airwallex-payment-intents-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airwallex/overlays/airwallex-refunds-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airwallex-refunds-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/airwallex/overlays/airwallex-transfers-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airwallex-transfers-api-overlay.yaml
- group: start
  href: https://artifacts.apis.io/airwallex/well-known/airwallex-api-onboarding.json
  title: API Onboarding Descriptor (derived from a recorded agent onboarding, 2026-12-25)
  type: APIOnboarding
  url: well-known/airwallex-api-onboarding.json
- group: auth
  title: Operation Certification (live-call conformance, sandbox, 4 operations, 2026-12-25)
  type: Certification
  url: https://artifacts.apis.io/airwallex/certification/status.yml
- group: design
  href: https://artifacts.apis.io/airwallex/json-ld/airwallex-agent-onboarding-howto.jsonld
  title: 'HowTo: get a USD to EUR quote from Airwallex as an AI agent, with one human approval'
  type: JSONLD
  url: json-ld/airwallex-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/airwallex/json-ld/airwallex-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with Airwallex'
  type: JSONLD
  url: json-ld/airwallex-agent-onboarding-faq.jsonld
- group: agent
  href: https://artifacts.apis.io/airwallex/skills/airwallex-agent-fx-quote-over-mcp.md
  title: 'Skill: get an FX quote over the Airwallex sandbox Developer MCP'
  type: AgentSkill
  url: skills/airwallex-agent-fx-quote-over-mcp.md
- group: other
  href: https://artifacts.apis.io/airwallex/capabilities/airwallex-capability-edges.yml
  title: Airwallex Business Capability Map
  type: CapabilityMap
  url: capabilities/airwallex-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/airwallex/finops/airwallex-finops.yml
  title: ''
  type: FinOps
  url: finops/airwallex-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.airwallex.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/airwallex/overview
- group: agent
  href: https://artifacts.apis.io/airwallex/agentic-access/airwallex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airwallex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/security/airwallex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/airwallex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/security/airwallex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airwallex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/security/airwallex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airwallex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/authentication/airwallex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airwallex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airwallex
- group: start
  title: ''
  type: Portal
  url: https://www.airwallex.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airwallex.com/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.airwallex.com/docs/api#/Introduction
- group: auth
  title: ''
  type: Authentication
  url: https://www.airwallex.com/docs/api#/Payment_Acceptance/Authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airwallex.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airwallex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airwallex.com/terms/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.airwallex.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/airwallex
- group: build
  title: Airwallex CLI
  type: CLI
  url: https://github.com/airwallex/airwallex-cli
- group: build
  title: Magento Plugin
  type: SDKs
  url: https://github.com/airwallex/paymentacceptance-plugin-magento
- group: build
  title: Salesforce Commerce Cloud
  type: SDKs
  url: https://github.com/airwallex/airwallex-salesforce-commerce-cloud-cartridge
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/airwallex/refs/heads/main/rules/airwallex-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/airwallex/refs/heads/main/vocabulary/airwallex-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.airwallex.com/integrations
- group: build
  href: https://artifacts.apis.io/airwallex/packages/airwallex-packages.yml
  title: ''
  type: Packages
  url: packages/airwallex-packages.yml
- group: build
  href: https://artifacts.apis.io/airwallex/packages/airwallex-packages.yml
  title: Airwallex first-party SDKs
  type: SDKs
  url: packages/airwallex-packages.yml
- group: agent
  href: https://artifacts.apis.io/airwallex/well-known/airwallex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airwallex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/well-known/airwallex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airwallex-security.txt
- group: auth
  title: Bug Bounty Program Rules
  type: Security
  url: https://help.airwallex.com/hc/en-gb/articles/900004502526-Bug-Bounty-Program-Rules
- group: auth
  title: Airwallex Trust Center
  type: Compliance
  url: https://security.airwallex.com/
- group: agent
  href: https://artifacts.apis.io/airwallex/mcp/airwallex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airwallex-mcp.yml
- group: build
  href: https://artifacts.apis.io/airwallex/mcp/airwallex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/airwallex-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/airwallex/llms/airwallex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airwallex-llms.txt
- group: agent
  href: https://artifacts.apis.io/airwallex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/airwallex/conformance/airwallex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airwallex-conformance.yml
- group: design
  href: https://artifacts.apis.io/airwallex/errors/airwallex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airwallex-problem-types.yml
- group: build
  href: https://artifacts.apis.io/airwallex/errors/airwallex-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/airwallex-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/airwallex/lifecycle/airwallex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airwallex-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airwallex.com
- group: operate
  title: Airwallex API versioning and migration policy
  type: Deprecation
  url: https://www.airwallex.com/docs/api/versioning
- group: operate
  href: https://artifacts.apis.io/airwallex/changelog/airwallex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airwallex-changelog.yml
- group: auth
  href: https://artifacts.apis.io/airwallex/scopes/airwallex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airwallex-scopes.yml
- group: design
  href: https://artifacts.apis.io/airwallex/conventions/airwallex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airwallex-conventions.yml
- group: design
  href: https://artifacts.apis.io/airwallex/conventions/airwallex-conventions.yml
  title: request_id idempotency contract
  type: Idempotency
  url: conventions/airwallex-conventions.yml
- group: start
  href: https://artifacts.apis.io/airwallex/sandbox/airwallex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/airwallex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/airwallex/components/airwallex-components.yml
  title: ''
  type: Components
  url: components/airwallex-components.yml
- group: design
  href: https://artifacts.apis.io/airwallex/data-model/airwallex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airwallex-data-model.yml
- group: design
  href: https://artifacts.apis.io/airwallex/asyncapi/airwallex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airwallex-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/airwallex/rate-limits/airwallex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airwallex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airwallex/plans/airwallex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airwallex-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/airwallex/examples/
  title: ''
  type: Examples
  url: examples/
- group: docs
  title: ''
  type: APIReference
  url: https://www.airwallex.com/docs/api/introduction
- group: start
  title: ''
  type: Quickstart
  url: https://www.airwallex.com/docs/api/getting_started
- group: operate
  title: ''
  type: Support
  url: https://help.airwallex.com/hc/en-gb
- group: start
  title: ''
  type: SignUp
  url: https://www.airwallex.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.airwallex.com/app/login
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/kinlaneapi/airwallex/overview
- group: commercial
  href: https://artifacts.apis.io/airwallex/terms/airwallex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airwallex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airwallex/privacy/airwallex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airwallex-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/airwallex/deprecation/airwallex-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/airwallex-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/airwallex/eligibility/airwallex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airwallex-eligibility.yml
created: '2025-02-17'
description: Airwallex is a financial technology company that specializes in providing global payment solutions for businesses. Their platform enables companies to accept payments, manage multi-currency accounts, convert currencies at competitive rates, send cross-border payments, issue corporate cards, and embed financial services into their own products. Airwallex serves businesses in over 150 countries with APIs for payment acceptance, FX, accounts, transfers, and embedded finance.
examples:
- key_count: 7
  name: Airwallex Account Example
  slug: airwallex-account-example
- key_count: 8
  name: Airwallex Fx Quote Example
  slug: airwallex-fx-quote-example
- key_count: 13
  name: Airwallex Payment Intent Example
  slug: airwallex-payment-intent-example
- key_count: 12
  name: Airwallex Transfer Example
  slug: airwallex-transfer-example
features:
- description: Accept payments in 180+ currencies via cards and local payment methods.
  name: Global Payment Acceptance
- description: Hold, manage, and convert funds in 60+ currencies.
  name: Multi-Currency Accounts
- description: Send payments to 150+ countries with competitive FX rates.
  name: Cross-Border Payouts
- description: Real-time currency conversion at competitive exchange rates.
  name: FX Conversion
- description: Issue virtual and physical Visa cards for employee spending.
  name: Corporate Card Issuing
- description: Embed Airwallex financial services into your own platform.
  name: Embedded Finance
- description: iOS, Android, React Native, and Flutter SDKs for in-app payments.
  name: Mobile SDKs
- description: Real-time event notifications for payment status changes.
  name: Webhooks
- description: Built-in fraud detection and risk scoring via the Airwallex Risk SDK.
  name: Risk Management
finops:
- has_sources: true
  method: derived
  name: Airwallex Finops
  primary_unit: transaction
  service_category: ''
  slug: airwallex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airwallex.png
integrations:
- description: Airwallex payment plugin for Magento/Adobe Commerce stores.
  name: Magento
- description: Airwallex payment cartridge for Salesforce Commerce Cloud.
  name: Salesforce Commerce Cloud
- description: Payment gateway plugin for WooCommerce stores.
  name: WooCommerce
- description: Sync Airwallex transactions with Xero accounting software.
  name: Xero
- description: Accounting integration for Airwallex transactions.
  name: QuickBooks
- description: ERP integration for Airwallex payment data.
  name: NetSuite
json_schemas:
- name: Account
  property_count: 7
  slug: airwallex-account
- name: FxQuote
  property_count: 8
  slug: airwallex-fx-quote
- name: PaymentIntent
  property_count: 13
  slug: airwallex-payment-intent
- name: Transfer
  property_count: 12
  slug: airwallex-transfer
json_structures:
- name: Airwallex Account Structure
  property_count: 7
  slug: airwallex-account-structure
- name: Airwallex Fx Quote Structure
  property_count: 8
  slug: airwallex-fx-quote-structure
- name: Airwallex Payment Intent Structure
  property_count: 13
  slug: airwallex-payment-intent-structure
- name: Airwallex Transfer Structure
  property_count: 12
  slug: airwallex-transfer-structure
jsonld:
- class_count: 0
  name: Airwallex Agent Onboarding Faq Context
  property_count: 0
  slug: airwallex-agent-onboarding-faq
- class_count: 0
  name: Airwallex Agent Onboarding Howto Context
  property_count: 0
  slug: airwallex-agent-onboarding-howto
- class_count: 6
  name: Airwallex Context
  property_count: 19
  slug: airwallex-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.airwallex.com requiring OAuth; 2 tools listed.
  name: Airwallex MCP Server
  slug: airwallex-mcp-yml
modified: '2026-04-19'
name: Airwallex
nav: Providers
network: true
overview: 'Airwallex publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 110 APIs, including Account Capability > Account Capability API, Accounting > Accounting Field Values API, Accounting > Accounting Fields API, and 107 more. Tagged areas include Cross-Border Payments, Fintech, Foreign Exchange, Payments, and Global.


  The Airwallex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 2 Spectral governance rulesets.


  Airwallex''s developer surface includes authentication, developer portal, getting-started guide, documentation, pricing, engineering blog, CLI, and 67 more developer resources.'
plans:
- name: Airwallex Plans Pricing
  plan_count: 11
  slug: airwallex-plans-pricing
- name: Airwallex Price Estimates
  plan_count: 0
  slug: airwallex-price-estimates
random_paper: 9
rate_limits:
- limit_count: 8
  name: Airwallex Rate Limits
  slug: airwallex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Airwallex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: airwallex-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Airwallex API Rules
  rule_count: 32
  severity_counts:
    error: 11
    hint: 0
    info: 4
    warn: 17
  slug: airwallex-spectral-rules
scopes:
- name: Airwallex Scopes
  scope_count: 180
  slug: airwallex-scopes
  summary_line: 180 scopes
score:
  band: exemplar
  composite: 86.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.01
      facet: regulatory
      mean: 19.5
      score: 52.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 79.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 86.76
  coverage:
    artifact_dirs: 47
    catalog_earned: 84.0
    catalog_earned_first_party: 24.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.4
  facets:
    access_clarity: 91.5
    contract_governance: 45.5
    contract_quality: 69.9
    developer_ergonomics: 95.9
    discoverability: 75.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 83.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 104
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 52.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/airwallex/airwallex-2026-06-20T171444.png
security:
- kind: authentication
  name: Airwallex Authentication
  slug: airwallex-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Airwallex Domain Security
  slug: airwallex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Airwallex Vulnerability Disclosure
  slug: airwallex-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Airwallex Trust Center
  slug: airwallex-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 12
skills:
- name: airwallex-agent-fx-quote-over-mcp
  slug: airwallex-agent-fx-quote-over-mcp
  url: https://artifacts.apis.io/airwallex/skills/airwallex-agent-fx-quote-over-mcp.md
- name: awx-best-practices
  slug: airwallex-agentos-awx-best-practices
  url: https://artifacts.apis.io/airwallex/skills/airwallex-agentos-awx-best-practices.md
- name: beneficiary-creation
  slug: airwallex-agentos-beneficiary-creation
  url: https://artifacts.apis.io/airwallex/skills/airwallex-agentos-beneficiary-creation.md
- name: card-provisioning
  slug: airwallex-agentos-card-provisioning
  url: https://artifacts.apis.io/airwallex/skills/airwallex-agentos-card-provisioning.md
- name: contract-to-billing
  slug: airwallex-agentos-contract-to-billing
  url: https://artifacts.apis.io/airwallex/skills/airwallex-agentos-contract-to-billing.md
- name: manage-cashflow
  slug: airwallex-agentos-manage-cashflow
  url: https://artifacts.apis.io/airwallex/skills/airwallex-agentos-manage-cashflow.md
- name: airwallex-ai-provider-card-mit
  slug: airwallex-dev-ai-provider-card-mit
  url: https://artifacts.apis.io/airwallex/skills/airwallex-dev-ai-provider-card-mit.md
- name: airwallex-billing-checkout
  slug: airwallex-dev-billing-checkout
  url: https://artifacts.apis.io/airwallex/skills/airwallex-dev-billing-checkout.md
- name: airwallex-dropin
  slug: airwallex-dev-dropin
  url: https://artifacts.apis.io/airwallex/skills/airwallex-dev-dropin.md
- name: airwallex-hpp
  slug: airwallex-dev-hpp
  url: https://artifacts.apis.io/airwallex/skills/airwallex-dev-hpp.md
- name: airwallex-kyc
  slug: airwallex-dev-kyc
  url: https://artifacts.apis.io/airwallex/skills/airwallex-dev-kyc.md
- name: airwallex-split-card
  slug: airwallex-dev-split-card
  url: https://artifacts.apis.io/airwallex/skills/airwallex-dev-split-card.md
slug: airwallex
tags:
- Cross-Border Payments
- Fintech
- Foreign Exchange
- Payments
- Global
- Embedded Finance
- Multi-Currency
use_cases:
- description: Accept global payments on e-commerce stores and marketplaces.
  name: E-Commerce Checkout
- description: Pay international suppliers and contractors efficiently.
  name: Cross-Border B2B Payments
- description: Issue cards and track employee spending globally.
  name: Employee Expense Management
- description: Manage treasury operations across multiple currencies.
  name: Multi-Currency Treasury
- description: Collect and distribute payments to marketplace sellers.
  name: Marketplace Split Payments
- description: Embed payment processing into SaaS platforms.
  name: SaaS Platform Monetization
- description: Pay remote workers and freelancers in their local currencies.
  name: Freelancer Payouts
website: https://www.airwallex.com/
---
