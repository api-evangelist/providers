---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 154
  human_in_the_loop: 0
  name: LianLian Global Agentic Access
  operation_count: 316
  slug: lianlian-global-agentic-access
  summary_line: 316 operations · 154 acting
api_count: 173
apis:
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Account API from LianLian Global — 2 operation(s) for account.
  name: LianLian Global Account API
  phrasing_intents:
  - id: getAccountById
    intent: Get a user's account details
    question: How do I look up a user's account information by ID?
  - id: query-currency-balance
    intent: Get account balances by currency
    question: What balances does my account hold in each currency?
  phrasing_ops: 2
  slug: lianlian-global-account-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Accounts API from LianLian Global — 6 operation(s) for accounts.
  name: LianLian Global Accounts API
  phrasing_intents:
  - id: post-account
    intent: 为会员申请币种收款账户
    question: 如何为会员申请一个美元收款账户?
  - id: get-v1-account-get_account_list
    intent: 查询会员的币种账户信息
    question: 某个会员名下各币种账户的信息是什么?
  - id: create-account
    intent: 创建一个新的 LianLian Global 账户
    question: 我该怎么为一个新商家创建 LianLian Global 账户?
  - id: get-account
    intent: 获取账户详情
    question: 我的 LianLian Global 账户现在是什么状态?
  - id: accounts-authorize
    intent: 请求用户账户授权
    question: 我怎么才能让一个用户授权我访问他的账户?
  - id: submit-account
    intent: 提交实名资料激活账户
    question: 实名资料填好后，怎么提交以激活账户?
  phrasing_ops: 6
  slug: lianlian-global-accounts-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Agreement API from LianLian Global — 2 operation(s) for agreement.
  name: LianLian Global Agreement API
  phrasing_intents:
  - id: get-accept_payments-agreement
    intent: List a customer's payment agreements
    question: Which payment agreements has a customer signed?
  - id: get-accept_payments-agreement-agreement_id
    intent: Get a payment agreement
    question: What does a specific payment agreement contain?
  phrasing_ops: 2
  slug: lianlian-global-agreement-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Balance API from LianLian Global — 3 operation(s) for balance.
  name: LianLian Global Balance API
  phrasing_intents:
  - id: getBalance
    intent: Get the account's current balance
    question: What is my account's current balance in each currency?
  - id: get-balance-history
    intent: Get a past day's end-of-day balance
    question: What was my account's balance at the end of a past day?
  - id: get-balance
    intent: Get a currency account's balance
    question: How much is in my USD account right now?
  phrasing_ops: 3
  slug: lianlian-global-balance-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Beneficiaries API from LianLian Global — 2 operation(s) for beneficiaries.
  name: LianLian Global Beneficiaries API
  phrasing_intents:
  - id: getBeneficiariesByBeneficiaryId
    intent: Get a beneficiary's details
    question: How do I look up one payout beneficiary by its ID?
  - id: delede_beneficiary
    intent: Delete a beneficiary
    question: How do I remove a payout beneficiary?
  - id: update_beneficiary
    intent: Update a failed beneficiary
    question: Can I fix a beneficiary whose payout failed?
  - id: listof_beneficiary
    intent: List payout beneficiaries
    question: Which beneficiaries have payouts failed?
  - id: create_beneficiary
    intent: Add a beneficiary
    question: How do I add a beneficiary for payout disbursement?
  phrasing_ops: 5
  slug: lianlian-global-beneficiaries-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Captchas API from LianLian Global — 1 operation(s) for captchas.
  name: LianLian Global Captchas API
  phrasing_intents:
  - id: get-accounts-captchas-phone
    intent: Send a phone captcha code
    question: How do I send a CAPTCHA code to a phone number for account verification?
  phrasing_ops: 1
  slug: lianlian-global-captchas-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Card Payouts API from LianLian Global — 1 operation(s) for card payouts.
  name: LianLian Global Card Payouts API
  phrasing_intents:
  - id: get-cardPayout-ID
    intent: Get a card payout transaction
    question: What is the status of a card payout transaction?
  phrasing_ops: 1
  slug: lianlian-global-card-payouts-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Checkout API from LianLian Global — 1 operation(s) for checkout.
  name: LianLian Global Checkout API
  phrasing_intents:
  - id: post-checkout-sessions
    intent: Create a checkout session
    question: How do I get a payment link for a customer to pay on my site?
  phrasing_ops: 1
  slug: lianlian-global-checkout-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Compliances API from LianLian Global — 2 operation(s) for compliances.
  name: LianLian Global Compliances API
  phrasing_intents:
  - id: post-compliances
    intent: Upload compliance materials
    question: How do I upload a beneficiary or payer compliance document?
  - id: get-compliances-requestId
    intent: Get a compliance material by request ID
    question: What compliance materials were uploaded under a given request ID?
  phrasing_ops: 2
  slug: lianlian-global-compliances-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Conversion API from LianLian Global — 2 operation(s) for conversion.
  name: LianLian Global Conversion API
  phrasing_intents:
  - id: get-v1-conversion
    intent: Convert money between currencies
    question: How do I convert US dollars into euros at the current exchange rate?
  - id: get-v1-conversion-conversion_id
    intent: Check a currency conversion
    question: What is the status of a currency conversion I started?
  phrasing_ops: 2
  slug: lianlian-global-conversion-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Conversions API from LianLian Global — 2 operation(s) for conversions.
  name: LianLian Global Conversions API
  phrasing_intents:
  - id: post-conversions
    intent: Convert currencies
    question: How do I convert my sell amount into another currency?
  - id: get-conversions
    intent: Check a currency conversion
    question: Did my currency conversion go through?
  phrasing_ops: 2
  slug: lianlian-global-conversions-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The 接口 API from LianLian Global — 63 operation(s) for 接口.
  name: LianLian Global 接口 API
  phrasing_intents:
  - id: postDistribute
    intent: Submit a profit-sharing instruction
    question: How do I split a payment between a buyer and seller?
  - id: getDistributeByDistributeId
    intent: Get a profit-sharing instruction
    question: What does a profit-sharing instruction I submitted contain?
  - id: upload-document
    intent: Upload a document
    question: How do I upload a file for a trade file?
  - id: download-document
    intent: Download a document
    question: How do I download a file I uploaded?
  - id: getFundingByFundingId
    intent: Get a funding record
    question: How do I check the status of a funding I sent?
  - id: patchFundingByFundingId
    intent: Reverse a funding
    question: How do I reverse a funding that was already successful?
  - id: getFundings
    intent: List funding records
    question: Which funds have been added to my account?
  - id: postPayee
    intent: Create a payee
    question: How do I add a new payee for profit sharing?
  phrasing_ops: 70
  slug: lianlian-global-default-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Deposits API from LianLian Global — 2 operation(s) for deposits.
  name: LianLian Global Deposits API
  phrasing_intents:
  - id: deposit_id
    intent: Confirm or release an incoming deposit
    question: How do I confirm an incoming deposit that is waiting for action?
  - id: getDeposits
    intent: List incoming deposits
    question: Which incoming deposits have been processed?
  phrasing_ops: 2
  slug: lianlian-global-deposits-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Ew Oauth2 API from LianLian Global — 1 operation(s) for ew oauth2.
  name: LianLian Global Ew Oauth2 API
  phrasing_intents:
  - id: get-access-token
    intent: Request an OAuth 2.0 access token
    question: How do I get an access token for the eWallet OAuth 2.0 flow?
  phrasing_ops: 1
  slug: lianlian-global-ew-oauth2-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Ew Receipts API from LianLian Global — 1 operation(s) for ew receipts.
  name: LianLian Global Ew Receipts API
  phrasing_intents:
  - id: get-receipt-by-id
    intent: Get a receipt by transaction ID
    question: How do I look up a receipt using its transaction ID?
  phrasing_ops: 1
  slug: lianlian-global-ew-receipts-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Ew Receiving API from LianLian Global — 2 operation(s) for ew receiving.
  name: LianLian Global Ew Receiving API
  phrasing_intents:
  - id: get-receivings-accounts
    intent: List receiving accounts
    question: Which receiving accounts have I created?
  - id: get-receivings-accounts-id
    intent: Get a receiving account
    question: What are the details of one receiving account?
  phrasing_ops: 2
  slug: lianlian-global-ew-receiving-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Ew Receivings API from LianLian Global — 1 operation(s) for ew receivings.
  name: LianLian Global Ew Receivings API
  phrasing_intents:
  - id: get-receivings-ID
    intent: Get a receiving account
    question: What are the details of a receiving account?
  phrasing_ops: 1
  slug: lianlian-global-ew-receivings-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Ew Recharges API from LianLian Global — 1 operation(s) for ew recharges.
  name: LianLian Global Ew Recharges API
  phrasing_intents:
  - id: get-AddFunds-Id
    intent: Get a top-up recharge transaction
    question: How do I check the status of a top-up recharge I sent?
  phrasing_ops: 1
  slug: lianlian-global-ew-recharges-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Ew Transactions API from LianLian Global — 1 operation(s) for ew transactions.
  name: LianLian Global Ew Transactions API
  phrasing_intents:
  - id: get-transactions-list
    intent: List e-wallet transactions
    question: What transactions have I made in my e-wallet?
  phrasing_ops: 1
  slug: lianlian-global-ew-transactions-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Ew Withdrawals API from LianLian Global — 1 operation(s) for ew withdrawals.
  name: LianLian Global Ew Withdrawals API
  phrasing_intents:
  - id: get-withdrawals-ID
    intent: Get a withdrawal transaction
    question: How do I check the status of a specific withdrawal?
  phrasing_ops: 1
  slug: lianlian-global-ew-withdrawals-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Files API from LianLian Global — 2 operation(s) for files.
  name: LianLian Global Files API
  phrasing_intents:
  - id: upload-files
    intent: Upload a file
    question: How do I upload a PDF or image to Lianlian for storage?
  - id: get-file
    intent: Download a file by ID
    question: How do I download a stored file using its file ID?
  phrasing_ops: 2
  slug: lianlian-global-files-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Gateway API from LianLian Global — 24 operation(s) for gateway.
  name: LianLian Global Gateway API
  phrasing_intents:
  - id: get-vcc-account-balance
    intent: Check a cardholder's account balance
    question: How much money is available in my cardholder account?
  - id: post-gateway-vcc-api-account-flow
    intent: List a cardholder's account transactions
    question: How do I see the transaction history for a cardholder account?
  - id: post-gateway-vcc-api-subaccount-add
    intent: Create a sub-account
    question: How do I create a sub-account under my main account?
  - id: post-gateway-vcc-api-subaccount-update
    intent: Rename a sub-account
    question: How do I rename an existing sub-account?
  - id: post-gateway-vcc-api-subaccount-list
    intent: List sub-accounts
    question: Which sub-accounts do I have?
  - id: post-gateway-vcc-api-subaccount-cancel
    intent: Cancel a sub-account
    question: How do I close a sub-account?
  - id: post-vcc-apply-card
    intent: Apply for a virtual card
    question: How do I apply for a virtual card for a vendor?
  - id: post-vcc-apply-card-sync
    intent: Apply for a card synchronously
    question: Is there a synchronous way to apply for a card?
  phrasing_ops: 27
  slug: lianlian-global-gateway-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Kyc API from LianLian Global — 5 operation(s) for kyc.
  name: LianLian Global Kyc API
  phrasing_intents:
  - id: postV1KycCorporate
    intent: Submit a corporate KYC application
    question: How do I submit a business KYC application for a merchant?
  - id: putV1KycCorporateByMemberId
    intent: Update a corporate KYC application
    question: Can I correct the business address on a corporate KYC I already submitted?
  - id: postV1KycIndividual
    intent: Start an individual KYC
    question: How do I submit personal information for a merchant account KYC?
  - id: putV1KycIndividualByMemberId
    intent: Update an individual KYC application
    question: Can I correct the birth date on an individual KYC I already submitted?
  - id: getV1KycByMemberId
    intent: Check a KYC application
    question: Has the KYC for this merchant been approved?
  phrasing_ops: 5
  slug: lianlian-global-kyc-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Member API from LianLian Global — 1 operation(s) for member.
  name: LianLian Global Member API
  phrasing_intents:
  - id: post-member
    intent: Create a member account
    question: How do I register a new member with Lianlian?
  phrasing_ops: 1
  slug: lianlian-global-member-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Operations API from LianLian Global — 117 operation(s) for operations.
  name: LianLian Global Operations API
  slug: lianlian-global-operations-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Payers API from LianLian Global — 2 operation(s) for payers.
  name: LianLian Global Payers API
  phrasing_intents:
  - id: post-payers-create
    intent: Create a payout payer
    question: How do I add a new payer for payouts?
  - id: get-payers
    intent: List payout payers
    question: Which payers have been created for payouts?
  - id: get-payers-payer_id
    intent: Get a payout payer
    question: What details are stored for one payer?
  - id: post-payers-payer_id
    intent: Update a failed payout payer
    question: Can I fix a payer whose status is failed?
  - id: delete-payers-payer_id
    intent: Delete a payout payer
    question: How do I remove a payer from payouts?
  phrasing_ops: 5
  slug: lianlian-global-payers-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Payment API from LianLian Global — 4 operation(s) for payment.
  name: LianLian Global Payment API
  phrasing_intents:
  - id: get-payment-by-request-id
    intent: Get a payment by request ID
    question: How do I check the result of a payment using my request ID?
  - id: post-accept_payments-payment
    intent: Create an automatic payment
    question: How do I charge a customer automatically without a card form?
  - id: post-accept_payments-captchas-verify
    intent: Send a captcha for a payment
    question: How do I request the verification code for a payment that needs it?
  - id: postAcceptPaymentsCaptchasVerifyByRequestId
    intent: Verify a payment captcha
    question: How do I submit the captcha code to complete a payment?
  phrasing_ops: 4
  slug: lianlian-global-payment-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Payout API from LianLian Global — 2 operation(s) for payout.
  name: LianLian Global Payout API
  phrasing_intents:
  - id: post-v1-payout
    intent: Pay out to a bank account
    question: How do I pay a vendor out to their bank account?
  - id: get-v1-payout-transaction_id
    intent: Check a payout
    question: Has my payout gone through?
  phrasing_ops: 2
  slug: lianlian-global-payout-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Payouts API from LianLian Global — 7 operation(s) for payouts.
  name: LianLian Global Payouts API
  phrasing_intents:
  - id: get_payout
    intent: Get a payout by ID
    question: How do I look up one payout transaction by its ID?
  - id: create_payout
    intent: Send a payout to a recipient
    question: How do I pay a recipient through the payouts API?
  - id: get-payouts
    intent: List payouts
    question: Which payouts have been sent in a given currency?
  - id: cancel_payout
    intent: Cancel a payout
    question: How do I cancel a payout that hasn't gone through yet?
  - id: post-payouts-captchas-transaction_id
    intent: Send a captcha for a payout
    question: How do I send the verification code for a payout that needs it?
  - id: post-payouts-captchas-verify
    intent: Verify a payout captcha
    question: How do I submit the verification code to release a payout?
  - id: post-payouts-documents-supplement
    intent: Supplement trade documents for a payout
    question: How do I upload trade documents for an import advance payout?
  - id: get-fee-budget
    intent: Estimate payout fees
    question: What fees will a payout cost me before I send it?
  phrasing_ops: 8
  slug: lianlian-global-payouts-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Query API from LianLian Global — 1 operation(s) for query.
  name: LianLian Global Query API
  phrasing_intents:
  - id: post-rate
    intent: Get a foreign exchange rate
    question: What is the current exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: lianlian-global-query-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Quote API from LianLian Global — 1 operation(s) for quote.
  name: LianLian Global Quote API
  phrasing_intents:
  - id: get-v1-quote
    intent: Get a cross-currency exchange rate
    question: What is the exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: lianlian-global-quote-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Quotes API from LianLian Global — 2 operation(s) for quotes.
  name: LianLian Global Quotes API
  phrasing_intents:
  - id: post_get_reference_rate
    intent: Get a reference exchange rate
    question: What is the reference rate for a currency pair?
  - id: post-quotes-get_conversion_rate
    intent: Get a conversion rate
    question: How do I get the conversion rate between two currencies for a trade?
  phrasing_ops: 2
  slug: lianlian-global-quotes-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Receipts API from LianLian Global — 3 operation(s) for receipts.
  name: LianLian Global Receipts API
  phrasing_intents:
  - id: post-receipts
    intent: Request a payment receipt
    question: How do I request a payment receipt for a transaction?
  - id: post-receipts-download
    intent: Download a receipt file
    question: How do I download the PDF receipt or funds transfer application for a transaction?
  - id: get-receipts-id
    intent: Check a receipt's status
    question: Has my receipt been generated yet?
  phrasing_ops: 3
  slug: lianlian-global-receipts-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Receiving Accounts API from LianLian Global — 4 operation(s) for receiving accounts.
  name: LianLian Global Receiving Accounts API
  phrasing_intents:
  - id: postReceivingAccounts
    intent: Open a global receiving account
    question: How do I open a new global receiving account?
  - id: getReceivingAccounts
    intent: List global receiving accounts
    question: Which countries and currencies support global receiving accounts?
  - id: getReceivingAccountsChannel
    intent: List supported receiving account channels
    question: Which payment methods are supported for receiving accounts in a country?
  - id: postReceivingAccountsById
    intent: Rename or update a receiving account
    question: How do I rename a receiving account?
  - id: getReceivingAccountsById
    intent: Get a global receiving account
    question: What are the details of one receiving account?
  - id: postReceivingAccountsCloseById
    intent: Close a global receiving account
    question: How do I close a receiving account so it can no longer receive money?
  phrasing_ops: 6
  slug: lianlian-global-receiving-accounts-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Refund API from LianLian Global — 2 operation(s) for refund.
  name: LianLian Global Refund API
  phrasing_intents:
  - id: get-accept_payments-refunds-id
    intent: Get a refund by request ID
    question: How do I check the status of a refund I requested?
  - id: post-accept_payments-refunds
    intent: Refund a payment
    question: How do I refund a customer's payment?
  phrasing_ops: 2
  slug: lianlian-global-refund-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Reports API from LianLian Global — 3 operation(s) for reports.
  name: LianLian Global Reports API
  phrasing_intents:
  - id: postReportsDownload
    intent: Download a report file by ID
    question: How do I download a report file when I already have its ID?
  - id: postReports
    intent: Create a report generation task
    question: How do I request a report to be generated?
  - id: get-reports
    intent: List financial reports
    question: What transaction and statement reports are available?
  - id: get-a-financial-report
    intent: Get a report's details by ID
    question: What status and details does a report have?
  phrasing_ops: 4
  slug: lianlian-global-reports-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Statement API from LianLian Global — 1 operation(s) for statement.
  name: LianLian Global Statement API
  phrasing_intents:
  - id: get-v1-statement
    intent: List a merchant's transaction statements
    question: How do I pull a merchant's transaction statement for a date range?
  phrasing_ops: 1
  slug: lianlian-global-statement-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Transaction API from LianLian Global — 2 operation(s) for transaction.
  name: LianLian Global Transaction API
  phrasing_intents:
  - id: get-a-financial-transaction
    intent: Get a transaction by ID
    question: How do I look up one transaction by its ID?
  - id: list-of-financial-transactions
    intent: List transactions in a time range
    question: How do I list all transactions created between two dates?
  phrasing_ops: 2
  slug: lianlian-global-transaction-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Transaction Documents API from LianLian Global — 5 operation(s) for transaction documents.
  name: LianLian Global Transaction Documents API
  slug: lianlian-global-transaction-documents-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Transfer API from LianLian Global — 2 operation(s) for transfer.
  name: LianLian Global Transfer API
  phrasing_intents:
  - id: post-v1-transfer
    intent: Transfer money between members
    question: How do I move funds from one member to another?
  - id: get-v1-transfer-transaction_id
    intent: Get a transfer
    question: What are the details of a transfer?
  phrasing_ops: 2
  slug: lianlian-global-transfer-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The User API from LianLian Global — 1 operation(s) for user.
  name: LianLian Global User API
  phrasing_intents:
  - id: post-user
    intent: Create a new user with a starting balance
    question: How do I create a new user with an initial balance?
  phrasing_ops: 1
  slug: lianlian-global-user-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Users API from LianLian Global — 1 operation(s) for users.
  name: LianLian Global Users API
  phrasing_intents:
  - id: get-users-userId
    intent: Get a user's account balance
    question: How much money does a user have in their account?
  - id: patch-users-userId
    intent: Update a user's profile
    question: How do I change a user's name or email?
  - id: post-users-userId
    intent: Create a user account
    question: How do I create a new user account?
  phrasing_ops: 3
  slug: lianlian-global-users-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Verifications API from LianLian Global — 2 operation(s) for verifications.
  name: LianLian Global Verifications API
  phrasing_intents:
  - id: request_id
    intent: Update a verification
    question: How do I update an existing verification by its request ID?
  - id: create_verification
    intent: Verify a bank account
    question: How do I verify a company's bank account with a CNAPS code?
  - id: get-verifications
    intent: List verification results
    question: Which bank account verifications succeeded or failed?
  phrasing_ops: 3
  slug: lianlian-global-verifications-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Oauth2 API from LianLian Global — 1 operation(s) for oauth2.
  name: LianLian Global Oauth2 API
  phrasing_intents:
  - id: Exchange-access-token
    intent: Get or refresh an access token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 1
  slug: lianlian-global-oauth2-api
- baseURL: https://global-api.lianlianpay.com/b2b-export/v1
  baseurl_source: declared
  description: The Top Up API from LianLian Global — 2 operation(s) for top up.
  name: LianLian Global Top Up API
  phrasing_intents:
  - id: post-v1-topup-get_topup_list
    intent: List top-up transactions
    question: How do I see the top-up history for a virtual card?
  - id: get-v1-topup-get_topup
    intent: Get a top-up transaction
    question: What are the details of one top-up transaction?
  phrasing_ops: 2
  slug: lianlian-global-top-up-api
artifact_total: 103
asyncapis:
- description: ''
  name: Lianlian Global Webhooks
  slug: lianlian-global-webhooks
collections:
- collection_type: open
  name: Distribution Account API
  slug: open-lianlian-global-account-api
- collection_type: open
  name: Distribution Account Accounts API
  slug: open-lianlian-global-accounts-api
- collection_type: open
  name: Distribution Account Agreement API
  slug: open-lianlian-global-agreement-api
- collection_type: open
  name: Distribution Account Balance API
  slug: open-lianlian-global-balance-api
- collection_type: open
  name: Distribution Account Beneficiaries API
  slug: open-lianlian-global-beneficiaries-api
- collection_type: open
  name: Distribution Account Captchas API
  slug: open-lianlian-global-captchas-api
- collection_type: open
  name: Distribution Account Card Payouts API
  slug: open-lianlian-global-card-payouts-api
- collection_type: open
  name: Distribution Account Checkout API
  slug: open-lianlian-global-checkout-api
- collection_type: open
  name: Distribution Account Compliances API
  slug: open-lianlian-global-compliances-api
- collection_type: open
  name: Distribution Account Conversion API
  slug: open-lianlian-global-conversion-api
- collection_type: open
  name: Distribution Account Conversions API
  slug: open-lianlian-global-conversions-api
- collection_type: open
  name: Distribution Account 接口 API
  slug: open-lianlian-global-default-api
- collection_type: open
  name: Distribution Account Deposits API
  slug: open-lianlian-global-deposits-api
- collection_type: open
  name: Distribution Account Ew Oauth2 API
  slug: open-lianlian-global-ew-oauth2-api
- collection_type: open
  name: Distribution Account Ew Receipts API
  slug: open-lianlian-global-ew-receipts-api
- collection_type: open
  name: Distribution Account Ew Receiving API
  slug: open-lianlian-global-ew-receiving-api
- collection_type: open
  name: Distribution Account Ew Receivings API
  slug: open-lianlian-global-ew-receivings-api
- collection_type: open
  name: Distribution Account Ew Recharges API
  slug: open-lianlian-global-ew-recharges-api
- collection_type: open
  name: Distribution Account Ew Transactions API
  slug: open-lianlian-global-ew-transactions-api
- collection_type: open
  name: Distribution Account Ew Withdrawals API
  slug: open-lianlian-global-ew-withdrawals-api
- collection_type: open
  name: Distribution Account Files API
  slug: open-lianlian-global-files-api
- collection_type: open
  name: Distribution Account Gateway API
  slug: open-lianlian-global-gateway-api
- collection_type: open
  name: Distribution Account Get API
  slug: open-lianlian-global-get-api
- collection_type: open
  name: Distribution Account Kyc API
  slug: open-lianlian-global-kyc-api
- collection_type: open
  name: Distribution Account Member API
  slug: open-lianlian-global-member-api
- collection_type: open
  name: Distribution Account Oauth2 API
  slug: open-lianlian-global-oauth2-api
- collection_type: open
  name: Distribution Account Operations API
  slug: open-lianlian-global-operations-api
- collection_type: open
  name: Distribution Account Payers API
  slug: open-lianlian-global-payers-api
- collection_type: open
  name: Distribution Account Payment API
  slug: open-lianlian-global-payment-api
- collection_type: open
  name: Distribution Account Payout API
  slug: open-lianlian-global-payout-api
- collection_type: open
  name: Distribution Account Payouts API
  slug: open-lianlian-global-payouts-api
- collection_type: open
  name: Distribution Account Query API
  slug: open-lianlian-global-query-api
- collection_type: open
  name: Distribution Account Quote API
  slug: open-lianlian-global-quote-api
- collection_type: open
  name: Distribution Account Quotes API
  slug: open-lianlian-global-quotes-api
- collection_type: open
  name: Distribution Account Receipts API
  slug: open-lianlian-global-receipts-api
- collection_type: open
  name: Distribution Account Receiving Accounts API
  slug: open-lianlian-global-receiving-accounts-api
- collection_type: open
  name: Distribution Account Refund API
  slug: open-lianlian-global-refund-api
- collection_type: open
  name: Distribution Account Reports API
  slug: open-lianlian-global-reports-api
- collection_type: open
  name: Distribution Account Statement API
  slug: open-lianlian-global-statement-api
- collection_type: open
  name: Distribution Account Topup API
  slug: open-lianlian-global-topup-api
- collection_type: open
  name: Distribution Account Transaction API
  slug: open-lianlian-global-transaction-api
- collection_type: open
  name: Distribution Account Transaction Documents API
  slug: open-lianlian-global-transaction-documents-api
- collection_type: open
  name: Distribution Account Transfer API
  slug: open-lianlian-global-transfer-api
- collection_type: open
  name: Distribution Account User API
  slug: open-lianlian-global-user-api
- collection_type: open
  name: Distribution Account Users API
  slug: open-lianlian-global-users-api
- collection_type: open
  name: Distribution Account Verifications API
  slug: open-lianlian-global-verifications-api
- collection_type: open
  name: Distribution Account Webhooks API
  slug: open-lianlian-global-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/lianlian-global/capabilities/lianlian-global-capability-edges.yml
  title: LianLian Global Business Capability Map
  type: CapabilityMap
  url: capabilities/lianlian-global-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lianlian-global/agentic-access/lianlian-global-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lianlian-global-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lianlian-global/security/lianlian-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lianlian-global-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lianlian-global/scopes/lianlian-global-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lianlian-global-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lianlian-global/authentication/lianlian-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lianlian-global-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.lianlianglobal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lianlianglobal.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lianlianglobal.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lianlianglobal.com/docs/lppe/72b66de24898e-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.lianlianglobal.com/docs/lppe/b6b6c2d4906e9-authentication
- group: operate
  title: ''
  type: Support
  url: https://support.us.lianlianglobal.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.lianlianglobal.com/in-the-news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LLGlobal
- group: start
  title: ''
  type: SignUp
  url: https://account.lianlianglobal.com/signupguide
- group: start
  title: ''
  type: Login
  url: https://global.lianlian.com/console
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.lianlianglobal.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.lianlianglobal.com/legal/privacy-policy
- group: build
  href: https://artifacts.apis.io/lianlian-global/packages/lianlian-global-packages.yml
  title: ''
  type: Packages
  url: packages/lianlian-global-packages.yml
- group: build
  href: https://artifacts.apis.io/lianlian-global/packages/lianlian-global-packages.yml
  title: ''
  type: SDKs
  url: packages/lianlian-global-packages.yml
- group: build
  href: https://artifacts.apis.io/lianlian-global/cli/lianlian-global-cli.yml
  title: ''
  type: CLI
  url: cli/lianlian-global-cli.yml
- group: start
  href: https://artifacts.apis.io/lianlian-global/sandbox/lianlian-global-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lianlian-global-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lianlian-global/conventions/lianlian-global-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lianlian-global-conventions.yml
- group: design
  href: https://artifacts.apis.io/lianlian-global/conventions/lianlian-global-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lianlian-global-conventions.yml
- group: design
  href: https://artifacts.apis.io/lianlian-global/errors/lianlian-global-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lianlian-global-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lianlian-global/lifecycle/lianlian-global-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lianlian-global-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lianlian-global/changelog/lianlian-global-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lianlian-global-changelog.yml
- group: design
  href: https://artifacts.apis.io/lianlian-global/asyncapi/lianlian-global-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lianlian-global-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lianlian-global/conformance/lianlian-global-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lianlian-global-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lianlian-global/well-known/lianlian-global-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lianlian-global-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lianlian-global/mcp/lianlian-global-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lianlian-global-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lianlian-global/llms/lianlian-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lianlian-global-llms.txt
- group: design
  href: https://artifacts.apis.io/lianlian-global/data-model/lianlian-global-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lianlian-global-data-model.yml
- group: agent
  href: https://artifacts.apis.io/lianlian-global/skills/_index.yml
  title: LianLian Global Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-b2c-openapi-integration.md
  title: LianLian B2C OpenAPI — Docs Search & Integration Skill
  type: AgentSkill
  url: skills/lianlian-global-b2c-openapi-integration.md
- group: agent
  href: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-vcc-openapi-integration.md
  title: LianLian VCC OpenAPI Integration Skill
  type: AgentSkill
  url: skills/lianlian-global-vcc-openapi-integration.md
- group: agent
  href: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-lppe-payout.md
  title: Create and track a cross-border payout
  type: AgentSkill
  url: skills/lianlian-global-lppe-payout.md
- group: agent
  href: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-lppe-receive.md
  title: Open a receiving account and settle a deposit
  type: AgentSkill
  url: skills/lianlian-global-lppe-receive.md
- group: agent
  href: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-b2c-collection.md
  title: Collect marketplace settlements and withdraw (B2C Services API)
  type: AgentSkill
  url: skills/lianlian-global-b2c-collection.md
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-b2b-inflow-payout-overlay.yaml
  title: API Evangelist enhancements for B2B-inflow-payout
  type: Overlay
  url: overlays/lianlian-global-b2b-inflow-payout-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-b2b-cross-border-overlay.yaml
  title: API Evangelist enhancements for b2b-cross-border
  type: Overlay
  url: overlays/lianlian-global-b2b-cross-border-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-cards-open-api-overlay.yaml
  title: API Evangelist enhancements for cards-open-api
  type: Overlay
  url: overlays/lianlian-global-cards-open-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-connect-overlay.yaml
  title: API Evangelist enhancements for connect
  type: Overlay
  url: overlays/lianlian-global-connect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-connect-ota-overlay.yaml
  title: API Evangelist enhancements for connect-ota
  type: Overlay
  url: overlays/lianlian-global-connect-ota-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-e-wallet-openapi-overlay.yaml
  title: API Evangelist enhancements for e-wallet-openapi
  type: Overlay
  url: overlays/lianlian-global-e-wallet-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-global-payout-overlay.yaml
  title: API Evangelist enhancements for global-payout
  type: Overlay
  url: overlays/lianlian-global-global-payout-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-global-payout-fx-overlay.yaml
  title: API Evangelist enhancements for global-payout-fx
  type: Overlay
  url: overlays/lianlian-global-global-payout-fx-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-global-payout-tuition-overlay.yaml
  title: API Evangelist enhancements for global-payout-tuition
  type: Overlay
  url: overlays/lianlian-global-global-payout-tuition-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-llg-payments-overlay.yaml
  title: API Evangelist enhancements for llg-payments
  type: Overlay
  url: overlays/lianlian-global-llg-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-llp-api-overlay.yaml
  title: API Evangelist enhancements for llp-api
  type: Overlay
  url: overlays/lianlian-global-llp-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-lppe-overlay.yaml
  title: API Evangelist enhancements for lppe
  type: Overlay
  url: overlays/lianlian-global-lppe-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-outbound-payout-overlay.yaml
  title: API Evangelist enhancements for outbound-payout
  type: Overlay
  url: overlays/lianlian-global-outbound-payout-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-outbound-payout-ka-overlay.yaml
  title: API Evangelist enhancements for outbound-payout-ka
  type: Overlay
  url: overlays/lianlian-global-outbound-payout-ka-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-outbound-payout-service-overlay.yaml
  title: API Evangelist enhancements for outbound-payout-service
  type: Overlay
  url: overlays/lianlian-global-outbound-payout-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-outbound-payout-verification-overlay.yaml
  title: API Evangelist enhancements for outbound-payout-verification
  type: Overlay
  url: overlays/lianlian-global-outbound-payout-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-standard-remittance-overlay.yaml
  title: API Evangelist enhancements for standard-remittance
  type: Overlay
  url: overlays/lianlian-global-standard-remittance-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lianlian-global/overlays/lianlian-global-triplink-overlay.yaml
  title: API Evangelist enhancements for triplink
  type: Overlay
  url: overlays/lianlian-global-triplink-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/lianlian-global/terms/lianlian-global-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lianlian-global-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lianlian-global/privacy/lianlian-global-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lianlian-global-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lianlian-global/eligibility/lianlian-global-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lianlian-global-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lianlian-global/data-license/lianlian-global-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lianlian-global-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/llglobal/lianlian-docs-search-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/llglobal/vcc-openapi-integration
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/llglobal/b2c-openapi-integration
created: '2026-07-17'
description: LianLian Global (连连国际) is the cross-border payments arm of LianLian DigiTech, providing licensed collection, disbursement, foreign exchange and card issuing rails for e-commerce sellers, marketplaces, travel platforms and B2B traders moving money between China and the rest of the world. Its developer platform publishes 18 distinct API products on a Stoplight portal at developer.lianlianglobal.com — covering B2C marketplace collection, multi-currency e-wallets, global payout, B2B import/export settlement, standard remittance, tuition and travel payments, embedded Connect accounts, virtual and physical card issuing, and the OAuth 2.0 LPPE platform surface — backed by 173 published OpenAPI/Swagger specifications describing more than 550 operations. LianLian authenticates with API keys and OAuth 2.0, signs every request and webhook with RSA SHA-256 via the LLPAY-Signature header, and ships first-party Java and TypeScript SDKs, a Python sandbox CLI and three published AI agent skills
  from its LLGlobal GitHub organization.
image: https://cb-img.lianlianpay.com/cb_static/images/logo/lianlianglobal@2x.png
layout: provider
modified: '2026-07-19'
name: LianLian Global
nav: Providers
network: true
overview: 'LianLian Global publishes 173 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Account API, Accounts API, Agreement API, and 42 more. Tagged areas include Payments, Cross-Border Payments, Foreign Exchange, E-Commerce, and Card Issuing.


  The LianLian Global catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LianLian Global''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 56 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: LianLian Global API Rules
  rule_count: 43
  severity_counts:
    error: 23
    hint: 0
    info: 5
    warn: 15
  slug: lianlian-global-rules
scopes:
- name: LianLian Global Scopes
  scope_count: 1
  slug: lianlian-global-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 19.5
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.07
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 86.0
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lianlian-global/lianlian-global-2026-07-25T225015.png
security:
- kind: authentication
  name: LianLian Global Authentication
  slug: lianlian-global-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: LianLian Global Domain Security
  slug: lianlian-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Collect marketplace settlements and withdraw (B2C Services API)
  slug: lianlian-global-b2c-collection
  url: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-b2c-collection.md
- name: b2c-openapi-integration
  slug: lianlian-global-b2c-openapi-integration
  url: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-b2c-openapi-integration.md
- name: Create and track a cross-border payout
  slug: lianlian-global-lppe-payout
  url: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-lppe-payout.md
- name: Open a receiving account and settle a deposit
  slug: lianlian-global-lppe-receive
  url: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-lppe-receive.md
- name: vcc-openapi-integration
  slug: lianlian-global-vcc-openapi-integration
  url: https://artifacts.apis.io/lianlian-global/skills/lianlian-global-vcc-openapi-integration.md
slug: lianlian-global
tags:
- Payments
- Cross-Border Payments
- Foreign Exchange
- E-Commerce
- Card Issuing
- Remittances
- Financial Services
- B2B Payments
- Digital Wallet
- China
website: https://www.lianlianglobal.com
---
