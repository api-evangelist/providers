---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 2
  name: Narmi Agentic Access
  operation_count: 189
  slug: narmi-agentic-access
  summary_line: 189 operations · 99 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The account balances API from Narmi — 2 operation(s) for account balances.
  name: Narmi account balances API
  phrasing_intents:
  - id: account_balances_list
    intent: List balances for all accounts
    question: What is the current balance of each of my accounts?
  - id: account_balances_retrieve
    intent: Get balances for one account
    question: What is the balance of a specific account?
  phrasing_ops: 2
  slug: narmi-account-balances-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The accounts API from Narmi — 10 operation(s) for accounts.
  name: Narmi Accounts API
  phrasing_intents:
  - id: accounts_list
    intent: List the user's accounts
    question: Which accounts does the logged-in user have access to?
  - id: accounts_create
    intent: Link an external bank account
    question: How do I link a customer's bank account to their profile?
  - id: transactions_list
    intent: List transactions across accounts
    question: How do I see all transactions across the user's accounts?
  - id: accounts_documents_retrieve
    intent: Download a statement
    question: How do I download a customer's bank statement?
  - id: accounts_holds_list
    intent: List holds on an account
    question: What holds are currently on an account?
  - id: accounts_stops_list
    intent: List stop payments on an account
    question: Which stop payments have been issued on an account?
  - id: accounts_stops_create
    intent: Stop a check payment
    question: How do I stop a check payment?
  - id: accounts_transactions_download_retrieve
    intent: Export account transactions to a file
    question: How do I export an account's transaction history to a file?
  phrasing_ops: 14
  slug: narmi-accounts-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The ach companies API from Narmi — 1 operation(s) for ach companies.
  name: Narmi ach companies API
  phrasing_intents:
  - id: ach_companies_list
    intent: List ACH companies
    question: Which ACH companies can I originate ACH payments to?
  phrasing_ops: 1
  slug: narmi-ach-companies-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The ach destinations API from Narmi — 1 operation(s) for ach destinations.
  name: Narmi ach destinations API
  phrasing_intents:
  - id: ach_details_create
    intent: Create ACH details for a payment destination
    question: How do I set up a bank account as an ACH destination for payments?
  phrasing_ops: 1
  slug: narmi-ach-destinations-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The ach import API from Narmi — 6 operation(s) for ach import.
  name: Narmi ach import API
  phrasing_intents:
  - id: ach_import_csv_import_create
    intent: Preview rows of an ACH CSV
    question: How do I preview the rows of an ACH file I'm about to import?
  - id: ach_import_csv_mappings_list
    intent: List saved ACH CSV mappings
    question: Which saved CSV field mappings exist for my organization?
  - id: ach_import_csv_mappings_create
    intent: Save a CSV mapping for ACH imports
    question: How do I save a named CSV mapping so I can import ACH payments from a file?
  - id: ach_import_csv_mappings_destroy
    intent: Delete a saved ACH CSV mapping
    question: How do I delete a saved ACH CSV field mapping?
  - id: ach_import_csv_parse_create
    intent: Parse an ACH CSV with a mapping
    question: How do I turn an uploaded ACH CSV into structured payment rows?
  - id: ach_import_nacha_download_retrieve
    intent: Download an uploaded NACHA file
    question: How do I download a NACHA file I uploaded earlier for audit?
  - id: ach_import_nacha_import_create
    intent: Import a NACHA file
    question: How do I import a NACHA file and validate it against my account?
  phrasing_ops: 7
  slug: narmi-ach-import-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The ach payments API from Narmi — 5 operation(s) for ach payments.
  name: Narmi ach payments API
  phrasing_intents:
  - id: ach_payments_list
    intent: List ACH payments
    question: Which ACH payments has the authenticated user sent?
  - id: ach_payments_create
    intent: Send an ACH payment
    question: How do I send a one-time ACH payment from a company account?
  - id: ach_payments_retrieve
    intent: Get an ACH payment
    question: What are the details of a specific ACH payment?
  - id: ach_payments_scheduled_list
    intent: List scheduled ACH payments
    question: Which ACH payments are scheduled to run?
  - id: ach_payments_scheduled_create
    intent: Schedule an ACH payment
    question: How do I schedule a recurring ACH payment?
  - id: ach_payments_scheduled_retrieve
    intent: Check a scheduled ACH payment
    question: Has my ACH payment actually been scheduled and is it ready to send?
  - id: ach_payments_scheduled_destroy
    intent: Cancel a scheduled ACH payment
    question: How do I cancel a scheduled ACH payment?
  - id: loan_payments_ach_create
    intent: Pay a loan from an external account
    question: How do I pay a loan from an external account using ACH?
  phrasing_ops: 8
  slug: narmi-ach-payments-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The ach transfers API from Narmi — 1 operation(s) for ach transfers.
  name: Narmi ach transfers API
  phrasing_intents:
  - id: ach_transfers_list
    intent: List ACH transfers
    question: Which ACH transfers have I moved between my accounts?
  - id: ach_transfers_create
    intent: Move funds between accounts with ACH
    question: How do I move money from one of my accounts to another?
  phrasing_ops: 2
  slug: narmi-ach-transfers-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The alerts API from Narmi — 6 operation(s) for alerts.
  name: Narmi Alerts API
  phrasing_intents:
  - id: account_alert_list
    intent: List account alerts
    question: Which account balance alerts are active for me?
  - id: account_alert_create
    intent: Activate an account alert
    question: How do I get an alert when my account balance drops below a threshold?
  - id: account_alert_retrieve
    intent: Get an account alert
    question: What threshold and channels does one of my account alerts use?
  - id: account_alert_update
    intent: Update an account alert
    question: Can I change the threshold on an account alert I already have?
  - id: account_alert_delete
    intent: Deactivate an account alert
    question: How do I stop an account alert from firing?
  - id: loan_alert_list
    intent: List loan alerts
    question: Which loan payment reminders and overdue alerts are active?
  - id: loan_alert_create
    intent: Activate a loan alert
    question: How do I get a reminder before a loan payment is due?
  - id: loan_alert_retrieve
    intent: Get a loan alert
    question: What offset and channels does one of my loan alerts use?
  phrasing_ops: 15
  slug: narmi-alerts-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The automatic savings enrollment API from Narmi — 1 operation(s) for automatic savings enrollment.
  name: Narmi automatic savings enrollment API
  phrasing_intents:
  - id: automatic_savings_enrollment_retrieve
    intent: Get a user's automatic savings enrollment
    question: Is automatic savings enrolled for this user?
  - id: automatic_savings_enrollment_list
    intent: Enroll a user in automatic savings
    question: How do I set up automatic savings that takes 3% of every deposit?
  - id: automatic_savings_enrollment_destroy
    intent: Unenroll a user from automatic savings
    question: How do I stop automatic savings for a user?
  phrasing_ops: 3
  slug: narmi-automatic-savings-enrollment-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The card linked offers API from Narmi — 2 operation(s) for card linked offers.
  name: Narmi card linked offers API
  phrasing_intents:
  - id: card_linked_offers_retrieve
    intent: List card-linked offers
    question: What card-linked offers are available to a user?
  - id: card_linked_offers_enrollment_retrieve
    intent: Check card-linked offers enrollment
    question: Is the user enrolled in card-linked offers?
  - id: card_linked_offers_enrollment_create
    intent: Enroll in card-linked offers
    question: How do I enroll a user in card-linked offers?
  - id: card_linked_offers_enrollment_destroy
    intent: Unenroll from card-linked offers
    question: How do I unenroll a user from card-linked offers?
  phrasing_ops: 4
  slug: narmi-card-linked-offers-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The cards API from Narmi — 10 operation(s) for cards.
  name: Narmi Cards API
  phrasing_intents:
  - id: cards_list
    intent: List a user's cards
    question: Which cards does a user have issued?
  - id: cards_retrieve
    intent: Get a card
    question: What is the status of a specific card?
  - id: cards_update
    intent: Activate or deactivate a card
    question: How do I freeze a card so it can't be used?
  - id: cards_address_retrieve
    intent: Get a card's registered address
    question: Where is a card's registered address on file?
  - id: cards_limits_retrieve
    intent: Get a card's spending limits
    question: What are the daily and monthly spending limits on a card?
  - id: cards_limits_create
    intent: Update a card's spending limits
    question: How do I raise a card's daily spending limit?
  - id: cards_lock_create
    intent: Lock a card
    question: How do I freeze a card that was lost or stolen?
  - id: cards_replace_card_create
    intent: Request a replacement card
    question: How do I get a replacement card if mine was stolen?
  phrasing_ops: 14
  slug: narmi-cards-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The data access management API from Narmi — 2 operation(s) for data access management.
  name: Narmi data access management API
  phrasing_intents:
  - id: data_access_management_list
    intent: List third-party data access connections
    question: Which third-party apps have access to a member's data?
  - id: data_access_management_revoke_create
    intent: Revoke a third-party data access connection
    question: How do I disconnect a third-party app from a member's data?
  phrasing_ops: 2
  slug: narmi-data-access-management-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The deposits API from Narmi — 2 operation(s) for deposits.
  name: Narmi Deposits API
  phrasing_intents:
  - id: deposits_list
    intent: List check deposits
    question: Which checks have I deposited?
  - id: deposits_create
    intent: Deposit a check
    question: How do I deposit a check through the API?
  - id: deposits_retrieve
    intent: Get a check deposit
    question: What is the status of one check deposit?
  phrasing_ops: 3
  slug: narmi-deposits-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The documents API from Narmi — 3 operation(s) for documents.
  name: Narmi Documents API
  phrasing_intents:
  - id: documents_list
    intent: List my statements and tax forms
    question: Which statements and tax forms do I have access to?
  - id: documents_retrieve
    intent: Get a statement
    question: How do I download a single statement by ID?
  - id: documents_download_zip
    intent: Download selected documents as a zip
    question: Can I download several statements in one zip file?
  phrasing_ops: 3
  slug: narmi-documents-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The enrollments API from Narmi — 5 operation(s) for enrollments.
  name: Narmi Enrollments API
  phrasing_intents:
  - id: enroll_create
    intent: Create a digital banking user
    question: How do I create a digital banking user from a user's SSN and DOB?
  - id: enroll_verify_create
    intent: Verify an enrollment code
    question: How do I verify the enrollment code a user received?
  - id: enrollments_create
    intent: Create an enrollment URL
    question: How do I generate a link that skips the first step of enrollment?
  - id: users_enrollment_code_create
    intent: Regenerate an enrollment code
    question: How do I resend the enrollment code email to a user?
  - id: users_enrollment_complete_create
    intent: Mark a user as enrolled
    question: How do I mark a user as having completed enrollment?
  phrasing_ops: 5
  slug: narmi-enrollments-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The express-checkout API from Narmi — 2 operation(s) for express-checkout.
  name: Narmi Express Checkout API
  phrasing_intents:
  - id: express_checkout_setup_intent_create
    intent: Collect a card for Express Checkout
    question: How do I collect a card for Express Checkout without charging right away?
  - id: express_checkout_payment_method_retrieve
    intent: Show a saved card
    question: What card brand and last four digits does a saved payment method have?
  phrasing_ops: 2
  slug: narmi-express-checkout-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The fedwire destinations API from Narmi — 2 operation(s) for fedwire destinations.
  name: Narmi fedwire destinations API
  phrasing_intents:
  - id: fedwire_destinations_create
    intent: Add a Fedwire destination
    question: How do I add a bank account and routing number as a Fedwire destination?
  - id: fedwire_destinations_update
    intent: Update a Fedwire destination
    question: How do I change the account number on an existing Fedwire destination?
  phrasing_ops: 2
  slug: narmi-fedwire-destinations-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The fedwire templates API from Narmi — 2 operation(s) for fedwire templates.
  name: Narmi fedwire templates API
  phrasing_intents:
  - id: fedwire_templates_list
    intent: List Fedwire templates
    question: Which wire templates do I have access to for sending Fedwire wires?
  - id: fedwire_templates_create
    intent: Create a Fedwire template
    question: How do I save a recipient and source account as a template for sending wires?
  - id: fedwire_templates_retrieve
    intent: Get a Fedwire template
    question: What recipient and amount does a specific Fedwire template use?
  - id: fedwire_templates_update
    intent: Replace a Fedwire template
    question: How do I overwrite a Fedwire template's recipient and source account?
  - id: fedwire_templates_partial_update
    intent: Edit fields on a Fedwire template
    question: Can I change just the memo on a Fedwire template without resending everything?
  - id: fedwire_templates_destroy
    intent: Delete a Fedwire template
    question: How do I delete a Fedwire template I no longer use?
  phrasing_ops: 6
  slug: narmi-fedwire-templates-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The income source API from Narmi — 2 operation(s) for income source.
  name: Narmi income source API
  phrasing_intents:
  - id: income_source_create
    intent: Add a self-reported income source
    question: How do I record a borrower's self-reported income?
  - id: income_source_update
    intent: Edit a self-reported income source
    question: Can I change the amount on an existing income source?
  phrasing_ops: 2
  slug: narmi-income-source-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The instant transfers API from Narmi — 4 operation(s) for instant transfers.
  name: Narmi instant transfers API
  phrasing_intents:
  - id: fednow_transaction_retrieve
    intent: Get a FedNow instant transfer
    question: How do I check the status of a FedNow transfer?
  - id: transfers_instant_retrieve
    intent: Get an instant transfer by payment ID
    question: Can I look up an instant transfer by its payment identification?
  - id: transfers_instant_eligibility_retrieve
    intent: Check eligibility for instant transfer
    question: Is this routing number enrolled in FedNow for instant transfers?
  - id: transfers_instant_fees_retrieve
    intent: Get the fee schedule for instant transfers
    question: What fees apply to instant transfers?
  phrasing_ops: 4
  slug: narmi-instant-transfers-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The institution API from Narmi — 2 operation(s) for institution.
  name: Narmi Institution API
  phrasing_intents:
  - id: institution_get
    intent: Get the active institution's branding and settings
    question: What colors and URLs does the active institution use?
  - id: institution_name_retrieve
    intent: Look up a financial institution by routing number
    question: What is the name of the bank with a given routing number?
  phrasing_ops: 2
  slug: narmi-institution-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The international wires API from Narmi — 4 operation(s) for international wires.
  name: Narmi international wires API
  phrasing_intents:
  - id: swift_transactions_list
    intent: List Swift wire transactions
    question: Which international wire transactions has my user sent?
  - id: swift_transactions_create
    intent: Send a Swift wire transaction
    question: How do I send an international wire from my account?
  - id: swift_transactions_retrieve
    intent: Get a Swift wire transaction
    question: What are the details of one international wire transaction?
  - id: swift_transactions_payment_codes_retrieve
    intent: Get Swift payment codes for a BIC
    question: What purpose codes can I use for international wires?
  - id: swift_transactions_templates_create
    intent: Send a Swift wire from a template
    question: Can I send an international wire using a saved template?
  phrasing_ops: 5
  slug: narmi-international-wires-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The me API from Narmi — 1 operation(s) for me.
  name: Narmi Me API
  phrasing_intents:
  - id: me_list
    intent: Get my own user profile
    question: What profile information is available for the user I'm authenticated as?
  phrasing_ops: 1
  slug: narmi-me-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The merchants API from Narmi — 1 operation(s) for merchants.
  name: Narmi Merchants API
  phrasing_intents:
  - id: merchants_list
    intent: List popular merchants for subscriptions
    question: Which merchants are popular for subscriptions?
  phrasing_ops: 1
  slug: narmi-merchants-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The mfa API from Narmi — 3 operation(s) for mfa.
  name: Narmi Mfa API
  phrasing_intents:
  - id: mfa_list
    intent: List my multi-factor devices
    question: Which two-factor devices are registered to my account?
  - id: mfa_destroy
    intent: Remove an MFA device
    question: How do I remove a compromised two-factor device?
  - id: sudo_retrieve
    intent: Check my sudo permissions
    question: Do I currently have elevated admin permissions?
  - id: sudo_create
    intent: Elevate to admin with 2FA
    question: How do I get admin privileges using two-factor authentication?
  phrasing_ops: 4
  slug: narmi-mfa-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The payees API from Narmi — 2 operation(s) for payees.
  name: Narmi Payees API
  phrasing_intents:
  - id: payees_list
    intent: List bill payment payees
    question: Which recipients have I saved for bill payments?
  - id: payees_create
    intent: Add a bill payment payee
    question: How do I add a person or business as a payee for bill payments?
  - id: payees_retrieve
    intent: Get a bill payment payee
    question: What details are saved for one of my payees?
  - id: payees_update
    intent: Update a bill payment payee
    question: How do I change a payee's account number or email?
  - id: payees_destroy
    intent: Delete a bill payment payee
    question: How do I remove a payee I no longer pay?
  phrasing_ops: 5
  slug: narmi-payees-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The payments API from Narmi — 2 operation(s) for payments.
  name: Narmi Payments API
  phrasing_intents:
  - id: payments_list
    intent: List bill payments
    question: Which of my bill payments have already gone out?
  - id: payments_create
    intent: Pay a bill
    question: How do I pay a bill through the third-party processor?
  - id: payments_destroy
    intent: Delete a bill payment
    question: Can I cancel a bill payment before it goes out?
  phrasing_ops: 3
  slug: narmi-payments-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The ping API from Narmi — 1 operation(s) for ping.
  name: Narmi Ping API
  phrasing_intents:
  - id: ping_retrieve
    intent: Check that the API is reachable
    question: Is the Narmi API up and responding right now?
  phrasing_ops: 1
  slug: narmi-ping-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The recipients API from Narmi — 2 operation(s) for recipients.
  name: Narmi Recipients API
  phrasing_intents:
  - id: recipients_list
    intent: List recipients
    question: Which recipients have I saved for wire payments?
  - id: recipients_create
    intent: Create a recipient
    question: How do I add a recipient for ACH or wire payments?
  - id: recipients_retrieve
    intent: Get a recipient
    question: What details are stored for one recipient?
  - id: recipients_update
    intent: Update a recipient
    question: How do I change a recipient's nickname?
  - id: recipients_destroy
    intent: Delete a recipient
    question: How do I remove a recipient I no longer use?
  phrasing_ops: 5
  slug: narmi-recipients-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The reports API from Narmi — 3 operation(s) for reports.
  name: Narmi Reports API
  phrasing_intents:
  - id: reports_bai_transaction_types_list
    intent: List BAI transaction type codes
    question: What BAI transaction type codes does my institution use?
  - id: reports_transactions_download_create
    intent: Export multi-account transactions
    question: Can I export transactions across several accounts as a CSV or BAI2 file?
  - id: reports_transactions_stats_create
    intent: Get multi-account transaction statistics
    question: Can I get a count and net total of transactions across several accounts?
  phrasing_ops: 3
  slug: narmi-reports-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The same-day transfers API from Narmi — 1 operation(s) for same-day transfers.
  name: Narmi same-day transfers API
  phrasing_intents:
  - id: transfers_same_day_fees_retrieve
    intent: Get same-day transfer fees
    question: What are the fees for sending a same-day transfer?
  phrasing_ops: 1
  slug: narmi-same-day-transfers-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The scheduled transfers API from Narmi — 1 operation(s) for scheduled transfers.
  name: Narmi scheduled transfers API
  phrasing_intents:
  - id: transfers_scheduled_list
    intent: List scheduled transfers
    question: Which transfers have I scheduled to move money?
  - id: transfers_scheduled_create
    intent: Schedule a recurring transfer
    question: How do I schedule a recurring transfer between two accounts?
  - id: transfers_scheduled_update
    intent: Edit a scheduled transfer
    question: Can I change the amount or date of a scheduled transfer?
  - id: transfers_scheduled_destroy
    intent: Delete a scheduled transfer
    question: How do I cancel a scheduled transfer?
  phrasing_ops: 4
  slug: narmi-scheduled-transfers-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The subscriptions API from Narmi — 2 operation(s) for subscriptions.
  name: Narmi Subscriptions API
  phrasing_intents:
  - id: subscriptions_list
    intent: List my webhook subscriptions
    question: Which webhook subscriptions have I set up to receive callback events?
  - id: subscriptions_create
    intent: Subscribe a URL to a webhook event
    question: How do I get a webhook callback when a user logs in?
  - id: subscriptions_retrieve
    intent: Get a webhook subscription
    question: What URL and event type does a particular webhook subscription use?
  - id: subscriptions_update
    intent: Replace a webhook subscription
    question: How do I replace a webhook subscription's URL and event type in full?
  - id: subscriptions_partial_update
    intent: Change fields on a webhook subscription
    question: Can I deactivate a webhook subscription without resending its URL?
  - id: subscriptions_destroy
    intent: Delete a webhook subscription
    question: How do I stop a webhook from being sent by removing its subscription?
  phrasing_ops: 6
  slug: narmi-subscriptions-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The support API from Narmi — 1 operation(s) for support.
  name: Narmi Support API
  phrasing_intents:
  - id: support_info_retrieve
    intent: Get support contact info and response time
    question: Who should I contact for support, and how long do I have to wait for a reply?
  phrasing_ops: 1
  slug: narmi-support-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The surveys API from Narmi — 3 operation(s) for surveys.
  name: Narmi Surveys API
  phrasing_intents:
  - id: survey_impressions_list
    intent: List survey impressions
    question: How do I see every impression recorded for a survey?
  - id: survey_impressions_create
    intent: Record a survey impression
    question: How do I log that a member viewed a survey?
  - id: survey_impressions_create_answer_create
    intent: Answer a survey question
    question: How do I record a member's answer to a survey question?
  - id: surveys_retrieve
    intent: Get the survey a member should see
    question: Which survey should the logged-in member see right now?
  phrasing_ops: 4
  slug: narmi-surveys-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The swift wire templates API from Narmi — 2 operation(s) for swift wire templates.
  name: Narmi swift wire templates API
  phrasing_intents:
  - id: swiftwire_templates_list
    intent: List Swift Wire templates
    question: Which Swift Wire templates have I saved for recurring transfers?
  - id: swiftwire_templates_create
    intent: Create a Swift Wire template
    question: How do I save a template for sending a recurring wire transfer?
  - id: swiftwire_templates_retrieve
    intent: Get a Swift Wire template
    question: What recipient and amount does a particular wire template use?
  - id: swiftwire_templates_update
    intent: Replace a Swift Wire template
    question: How do I overwrite a wire template's amount or memo?
  - id: swiftwire_templates_partial_update
    intent: Edit fields of a Swift Wire template
    question: Can I change just the memo on a wire template without resending the rest?
  - id: swiftwire_templates_destroy
    intent: Delete a Swift Wire template
    question: How do I delete a wire template I no longer use?
  phrasing_ops: 6
  slug: narmi-swift-wire-templates-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The teams API from Narmi — 1 operation(s) for teams.
  name: Narmi Teams API
  phrasing_intents:
  - id: teams_list
    intent: List message center teams
    question: Which message center teams can I message?
  phrasing_ops: 1
  slug: narmi-teams-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The threads API from Narmi — 6 operation(s) for threads.
  name: Narmi Threads API
  phrasing_intents:
  - id: thread_files_policies_create
    intent: Create an upload policy for a file
    question: How do I upload a file to S3 for a support thread?
  - id: threads_list
    intent: List a user's support message threads
    question: Which support threads have I opened?
  - id: threads_create
    intent: Open a new support message thread
    question: How do I start a new support thread?
  - id: threads_messages_list
    intent: List messages in several threads
    question: What have been said in several support threads?
  - id: user_messages_create
    intent: Reply to a support thread
    question: How do I reply to a support thread?
  - id: threads_messages_retrieve
    intent: Get one message in a thread
    question: How do I read a single message in a thread?
  - id: threads_retrieve
    intent: Get a support message thread
    question: What is in a support thread?
  - id: threads_update
    intent: Close or reopen a support thread
    question: How do I close a support thread?
  phrasing_ops: 9
  slug: narmi-threads-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The transactions API from Narmi — 3 operation(s) for transactions.
  name: Narmi Transactions API
  phrasing_intents:
  - id: transactions_list_2
    intent: List a user's transactions
    question: How do I see all the transactions across the accounts a user belongs to?
  - id: transactions_retrieve
    intent: Get a transaction
    question: How do I fetch one transaction by its ID?
  - id: transactions_update
    intent: Update a transaction
    question: Can I add a note or tag to a transaction?
  - id: transactions_images_list
    intent: Get a transaction's check images
    question: How do I get the front and back images of a check transaction?
  phrasing_ops: 4
  slug: narmi-transactions-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The unverified ach transactions API from Narmi — 4 operation(s) for unverified ach transactions.
  name: Narmi unverified ach transactions API
  phrasing_intents:
  - id: unverified_ach_transactions_list
    intent: List unverified ACH transactions
    question: Which ACH transactions have I sent but not yet verified?
  - id: unverified_ach_transactions_create
    intent: Send an unverified ACH payment
    question: How do I send a one-time ACH payment without verifying it first?
  - id: unverified_ach_transactions_retrieve
    intent: Get an unverified ACH transaction
    question: What are the details of one unverified ACH payment?
  - id: unverified_ach_transactions_scheduled_list
    intent: List scheduled unverified ACH transactions
    question: Which scheduled ACH transactions haven't been verified yet on my account?
  - id: unverified_ach_transactions_scheduled_create
    intent: Schedule an unverified ACH payment
    question: How do I schedule an ACH payment that hasn't been verified yet?
  - id: unverified_ach_transactions_scheduled_retrieve
    intent: Retrieve a scheduled unverified ACH transaction
    question: How do I look up one scheduled unverified ACH transaction by its id?
  - id: unverified_ach_transactions_scheduled_destroy
    intent: Delete a scheduled unverified ACH transaction
    question: How do I cancel a scheduled unverified ACH payment?
  phrasing_ops: 7
  slug: narmi-unverified-ach-transactions-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The users API from Narmi — 3 operation(s) for users.
  name: Narmi Users API
  phrasing_intents:
  - id: users_list
    intent: List joint users (deprecated)
    question: Which joint users have access to my account?
  - id: users_retrieve
    intent: Get a user by UUID
    question: How do I look up a user by their UUID?
  - id: users_update
    intent: Set a user's paper statement preference
    question: Can I make a user stop getting paper statements?
  - id: users_estatements_create
    intent: Stop paper statements, keep eStatements
    question: How do I stop a user from getting paper statements?
  - id: users_estatements_destroy
    intent: Switch a user to paper statements
    question: How do I switch a user back to receiving mailed paper statements?
  phrasing_ops: 5
  slug: narmi-users-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The whatismyip API from Narmi — 1 operation(s) for whatismyip.
  name: Narmi Whatismyip API
  phrasing_intents:
  - id: whatismyip_retrieve
    intent: Get the IP address of the client
    question: What IP address is my device showing to the internet?
  phrasing_ops: 1
  slug: narmi-whatismyip-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The wire recipients API from Narmi — 2 operation(s) for wire recipients.
  name: Narmi wire recipients API
  phrasing_intents:
  - id: wire_recipients_list
    intent: List saved wire recipients
    question: Which bank accounts have I saved for wire transfers?
  - id: wire_recipients_create
    intent: Save a wire recipient
    question: How do I save a bank account for future wire transfers?
  - id: wire_recipients_retrieve
    intent: Get a wire recipient
    question: What routing and account details are saved for one wire recipient?
  - id: wire_recipients_update
    intent: Replace a wire recipient's details
    question: How do I overwrite a wire recipient's account details?
  - id: wire_recipients_partial_update
    intent: Change a wire recipient's details
    question: Can I change just the account number of a wire recipient?
  - id: wire_recipients_destroy
    intent: Delete a wire recipient
    question: How do I remove a saved wire recipient?
  phrasing_ops: 6
  slug: narmi-wire-recipients-api
- baseURL: https://api.sandbox.narmi.dev/
  baseurl_source: declared
  description: The wires API from Narmi — 3 operation(s) for wires.
  name: Narmi Wires API
  phrasing_intents:
  - id: wires_list
    intent: List wire transactions
    question: Which wire transfers have I sent?
  - id: wires_create
    intent: Send a wire transfer
    question: How do I send a wire from my account?
  - id: wires_retrieve
    intent: Get a wire transaction
    question: What are the details of a wire I sent?
  - id: wires_fedwire_templates_create
    intent: Send a wire using a Fedwire template
    question: Can I send a wire using a Fedwire template?
  phrasing_ops: 4
  slug: narmi-wires-api
arazzos:
- description: Pick a funding account and create an ACH payment idempotently, then read it back.
  name: Originate a Narmi ACH payment
  slug: narmi-originate-ach-payment
- description: Authenticate, list accounts, read balances, and pull an account's transactions.
  name: Read Narmi accounts, balances, and transactions
  slug: narmi-read-accounts
artifact_total: 267
asyncapis:
- description: ''
  name: Narmi Webhooks
  slug: narmi-webhooks
collections:
- collection_type: postman
  name: Narmi Public account balances API
  slug: postman-narmi-account-balances-api
- collection_type: postman
  name: Narmi Public account balances accounts API
  slug: postman-narmi-accounts-api
- collection_type: postman
  name: Narmi Public account balances ach companies API
  slug: postman-narmi-ach-companies-api
- collection_type: postman
  name: Narmi Public account balances ach destinations API
  slug: postman-narmi-ach-destinations-api
- collection_type: postman
  name: Narmi Public account balances ach import API
  slug: postman-narmi-ach-import-api
- collection_type: postman
  name: Narmi Public account balances ach payments API
  slug: postman-narmi-ach-payments-api
- collection_type: postman
  name: Narmi Public account balances ach transfers API
  slug: postman-narmi-ach-transfers-api
- collection_type: postman
  name: Narmi Public account balances alerts API
  slug: postman-narmi-alerts-api
- collection_type: postman
  name: Narmi Public account balances automatic savings enrollment API
  slug: postman-narmi-automatic-savings-enrollment-api
- collection_type: postman
  name: Narmi Public account balances card linked offers API
  slug: postman-narmi-card-linked-offers-api
- collection_type: postman
  name: Narmi Public account balances cards API
  slug: postman-narmi-cards-api
- collection_type: postman
  name: Narmi Public account balances data access management API
  slug: postman-narmi-data-access-management-api
- collection_type: postman
  name: Narmi Public account balances deposits API
  slug: postman-narmi-deposits-api
- collection_type: postman
  name: Narmi Public account balances documents API
  slug: postman-narmi-documents-api
- collection_type: postman
  name: Narmi Public account balances enrollments API
  slug: postman-narmi-enrollments-api
- collection_type: postman
  name: Narmi Public account balances express-checkout API
  slug: postman-narmi-express-checkout-api
- collection_type: postman
  name: Narmi Public account balances fedwire destinations API
  slug: postman-narmi-fedwire-destinations-api
- collection_type: postman
  name: Narmi Public account balances fedwire templates API
  slug: postman-narmi-fedwire-templates-api
- collection_type: postman
  name: Narmi Public account balances income source API
  slug: postman-narmi-income-source-api
- collection_type: postman
  name: Narmi Public account balances instant transfers API
  slug: postman-narmi-instant-transfers-api
- collection_type: postman
  name: Narmi Public account balances institution API
  slug: postman-narmi-institution-api
- collection_type: postman
  name: Narmi Public account balances international wires API
  slug: postman-narmi-international-wires-api
- collection_type: postman
  name: Narmi Public account balances me API
  slug: postman-narmi-me-api
- collection_type: postman
  name: Narmi Public account balances merchants API
  slug: postman-narmi-merchants-api
- collection_type: postman
  name: Narmi Public account balances mfa API
  slug: postman-narmi-mfa-api
- collection_type: postman
  name: Narmi Public account balances payees API
  slug: postman-narmi-payees-api
- collection_type: postman
  name: Narmi Public account balances payments API
  slug: postman-narmi-payments-api
- collection_type: postman
  name: Narmi Public account balances ping API
  slug: postman-narmi-ping-api
- collection_type: postman
  name: Narmi Public account balances recipients API
  slug: postman-narmi-recipients-api
- collection_type: postman
  name: Narmi Public account balances reports API
  slug: postman-narmi-reports-api
- collection_type: postman
  name: Narmi Public account balances same-day transfers API
  slug: postman-narmi-same-day-transfers-api
- collection_type: postman
  name: Narmi Public account balances scheduled transfers API
  slug: postman-narmi-scheduled-transfers-api
- collection_type: postman
  name: Narmi Public account balances subscriptions API
  slug: postman-narmi-subscriptions-api
- collection_type: postman
  name: Narmi Public account balances support API
  slug: postman-narmi-support-api
- collection_type: postman
  name: Narmi Public account balances surveys API
  slug: postman-narmi-surveys-api
- collection_type: postman
  name: Narmi Public account balances swift wire templates API
  slug: postman-narmi-swift-wire-templates-api
- collection_type: postman
  name: Narmi Public account balances teams API
  slug: postman-narmi-teams-api
- collection_type: postman
  name: Narmi Public account balances threads API
  slug: postman-narmi-threads-api
- collection_type: postman
  name: Narmi Public account balances transactions API
  slug: postman-narmi-transactions-api
- collection_type: postman
  name: Narmi Public account balances unverified ach transactions API
  slug: postman-narmi-unverified-ach-transactions-api
- collection_type: postman
  name: Narmi Public account balances users API
  slug: postman-narmi-users-api
- collection_type: postman
  name: Narmi Public account balances whatismyip API
  slug: postman-narmi-whatismyip-api
- collection_type: postman
  name: Narmi Public account balances wire recipients API
  slug: postman-narmi-wire-recipients-api
- collection_type: postman
  name: Narmi Public account balances wires API
  slug: postman-narmi-wires-api
- collection_type: open
  name: Narmi Public account balances API
  slug: open-narmi-account-balances-api
- collection_type: open
  name: Narmi Public account balances accounts API
  slug: open-narmi-accounts-api
- collection_type: open
  name: Narmi Public account balances ach companies API
  slug: open-narmi-ach-companies-api
- collection_type: open
  name: Narmi Public account balances ach destinations API
  slug: open-narmi-ach-destinations-api
- collection_type: open
  name: Narmi Public account balances ach import API
  slug: open-narmi-ach-import-api
- collection_type: open
  name: Narmi Public account balances ach payments API
  slug: open-narmi-ach-payments-api
- collection_type: open
  name: Narmi Public account balances ach transfers API
  slug: open-narmi-ach-transfers-api
- collection_type: open
  name: Narmi Public account balances alerts API
  slug: open-narmi-alerts-api
- collection_type: open
  name: Narmi Public account balances automatic savings enrollment API
  slug: open-narmi-automatic-savings-enrollment-api
- collection_type: open
  name: Narmi Public account balances card linked offers API
  slug: open-narmi-card-linked-offers-api
- collection_type: open
  name: Narmi Public account balances cards API
  slug: open-narmi-cards-api
- collection_type: open
  name: Narmi Public account balances data access management API
  slug: open-narmi-data-access-management-api
- collection_type: open
  name: Narmi Public account balances deposits API
  slug: open-narmi-deposits-api
- collection_type: open
  name: Narmi Public account balances documents API
  slug: open-narmi-documents-api
- collection_type: open
  name: Narmi Public account balances enrollments API
  slug: open-narmi-enrollments-api
- collection_type: open
  name: Narmi Public account balances express-checkout API
  slug: open-narmi-express-checkout-api
- collection_type: open
  name: Narmi Public account balances fedwire destinations API
  slug: open-narmi-fedwire-destinations-api
- collection_type: open
  name: Narmi Public account balances fedwire templates API
  slug: open-narmi-fedwire-templates-api
- collection_type: open
  name: Narmi Public account balances income source API
  slug: open-narmi-income-source-api
- collection_type: open
  name: Narmi Public account balances instant transfers API
  slug: open-narmi-instant-transfers-api
- collection_type: open
  name: Narmi Public account balances institution API
  slug: open-narmi-institution-api
- collection_type: open
  name: Narmi Public account balances international wires API
  slug: open-narmi-international-wires-api
- collection_type: open
  name: Narmi Public account balances me API
  slug: open-narmi-me-api
- collection_type: open
  name: Narmi Public account balances merchants API
  slug: open-narmi-merchants-api
- collection_type: open
  name: Narmi Public account balances mfa API
  slug: open-narmi-mfa-api
- collection_type: open
  name: Narmi Public account balances payees API
  slug: open-narmi-payees-api
- collection_type: open
  name: Narmi Public account balances payments API
  slug: open-narmi-payments-api
- collection_type: open
  name: Narmi Public account balances ping API
  slug: open-narmi-ping-api
- collection_type: open
  name: Narmi Public account balances recipients API
  slug: open-narmi-recipients-api
- collection_type: open
  name: Narmi Public account balances reports API
  slug: open-narmi-reports-api
- collection_type: open
  name: Narmi Public account balances same-day transfers API
  slug: open-narmi-same-day-transfers-api
- collection_type: open
  name: Narmi Public account balances scheduled transfers API
  slug: open-narmi-scheduled-transfers-api
- collection_type: open
  name: Narmi Public account balances subscriptions API
  slug: open-narmi-subscriptions-api
- collection_type: open
  name: Narmi Public account balances support API
  slug: open-narmi-support-api
- collection_type: open
  name: Narmi Public account balances surveys API
  slug: open-narmi-surveys-api
- collection_type: open
  name: Narmi Public account balances swift wire templates API
  slug: open-narmi-swift-wire-templates-api
- collection_type: open
  name: Narmi Public account balances teams API
  slug: open-narmi-teams-api
- collection_type: open
  name: Narmi Public account balances threads API
  slug: open-narmi-threads-api
- collection_type: open
  name: Narmi Public account balances transactions API
  slug: open-narmi-transactions-api
- collection_type: open
  name: Narmi Public account balances unverified ach transactions API
  slug: open-narmi-unverified-ach-transactions-api
- collection_type: open
  name: Narmi Public account balances users API
  slug: open-narmi-users-api
- collection_type: open
  name: Narmi Public account balances whatismyip API
  slug: open-narmi-whatismyip-api
- collection_type: open
  name: Narmi Public account balances wire recipients API
  slug: open-narmi-wire-recipients-api
- collection_type: open
  name: Narmi Public account balances wires API
  slug: open-narmi-wires-api
common:
- group: design
  href: https://artifacts.apis.io/narmi/rules/narmi-rules.yml
  title: ''
  type: Spectral
  url: rules/narmi-rules.yml
- group: design
  href: https://artifacts.apis.io/narmi/json-ld/narmi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/narmi-context.jsonld
- group: design
  href: https://artifacts.apis.io/narmi/vocabulary/narmi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/narmi-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/narmi/lifecycle/narmi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/narmi-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/narmi/hosts/narmi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/narmi-hosts.yml
- group: build
  href: https://artifacts.apis.io/narmi/integrations/narmi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/narmi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/narmi/vendors/narmi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/narmi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.narmi.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.narmi.com/variable-pricing
- group: commercial
  href: https://artifacts.apis.io/narmi/plans/narmi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/narmi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/narmi/capabilities/narmi-capability-edges.yml
  title: Narmi Business Capability Map
  type: CapabilityMap
  url: capabilities/narmi-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/narmi/overlays/narmi-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/narmi-public-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/narmi/overview
- group: company
  title: ''
  type: Website
  url: https://www.narmi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.narmi.com/developers/developer-portal
- group: docs
  title: ''
  type: Documentation
  url: https://docs.narmi.com/docs/narmi-developer-docs/xl9dvbz84o11l-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.narmi.com/docs/narmi-developer-docs/68n444msv6n7x-narmi-public-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.narmi.com/docs/narmi-developer-docs/p6fy3ne24ivqc-quick-start-guide
- group: company
  title: ''
  type: Blog
  url: https://www.narmi.com/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/narmi
- group: operate
  title: ''
  type: Support
  url: mailto:support@narmi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.narmi.com/policies/developer-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.narmi.com/policies/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.narmi.com/request-a-demo
- group: operate
  href: https://artifacts.apis.io/narmi/changelog/narmi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/narmi-changelog.yml
- group: auth
  href: https://artifacts.apis.io/narmi/authentication/narmi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/narmi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/narmi/scopes/narmi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/narmi-scopes.yml
- group: agent
  href: https://artifacts.apis.io/narmi/agentic-access/narmi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/narmi-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/narmi/packages/narmi-packages.yml
  title: ''
  type: Packages
  url: packages/narmi-packages.yml
- group: build
  href: https://artifacts.apis.io/narmi/packages/narmi-packages.yml
  title: ''
  type: SDKs
  url: packages/narmi-packages.yml
- group: agent
  href: https://artifacts.apis.io/narmi/mcp/narmi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/narmi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/narmi/llms/narmi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/narmi-llms.txt
- group: design
  href: https://artifacts.apis.io/narmi/conventions/narmi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/narmi-conventions.yml
- group: design
  href: https://artifacts.apis.io/narmi/conventions/narmi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/narmi-conventions.yml
- group: design
  href: https://artifacts.apis.io/narmi/errors/narmi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/narmi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/narmi/conformance/narmi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/narmi-conformance.yml
- group: design
  href: https://artifacts.apis.io/narmi/lifecycle/narmi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/narmi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/narmi/data-model/narmi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/narmi-data-model.yml
- group: design
  href: https://artifacts.apis.io/narmi/components/narmi-components.yml
  title: ''
  type: Components
  url: components/narmi-components.yml
- group: start
  href: https://artifacts.apis.io/narmi/sandbox/narmi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/narmi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/narmi/asyncapi/narmi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/narmi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/narmi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.narmi.com/policies/security
- group: auth
  href: https://artifacts.apis.io/narmi/security/narmi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/narmi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/narmi/security/narmi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/narmi-domain-security.yml
- group: design
  href: https://artifacts.apis.io/narmi/arazzo/narmi-read-accounts.yml
  title: Read Narmi accounts, balances, and transactions
  type: Arazzo
  url: arazzo/narmi-read-accounts.yml
- group: design
  href: https://artifacts.apis.io/narmi/arazzo/narmi-originate-ach-payment.yml
  title: Originate a Narmi ACH payment
  type: Arazzo
  url: arazzo/narmi-originate-ach-payment.yml
- group: commercial
  href: https://artifacts.apis.io/narmi/terms/narmi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/narmi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/narmi/privacy/narmi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/narmi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/narmi/eligibility/narmi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/narmi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/narmi/ai-preferences/narmi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/narmi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/narmi/data-license/narmi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/narmi-data-license.yml
created: '2026-07-17'
description: Narmi is a digital banking platform for community banks and credit unions in the United States. The Narmi One platform unifies consumer and business digital banking, omnichannel account opening (Narmi Grow), instant payments over FedNow (Narmi Now), fraud prevention (Narmi Guard), lending (Narmi Lend), a digital back-office (Narmi Command), an API-driven open architecture (Narmi Open), and agentic AI capabilities (Narmi AI). Narmi integrates with major core banking systems including Corelation Keystone, Symitar, Jack Henry Silverlake, Fiserv DNA/Premier, FIS Horizon/IBS, and COCC. The Narmi Public API is a REST API (OAuth 2.0, 189 operations) exposing accounts, balances, transactions, cards, ACH, Fedwire, FedNow, SWIFT wires, deposits, alerts, and messaging. Narmi launched the first MCP server deployed by a U.S. bank (with Grasshopper Bank, August 2025).
finops:
- has_sources: true
  method: derived
  name: Narmi Finops
  primary_unit: narmi function
  service_category: ''
  slug: narmi-finops
  template: false
image: https://cdn.prod.website-files.com/6155dc277c0e6923df412e1b/6192c6364208f389eb6285e2_Narmi_OG-image-main.jpg
json_schemas:
- name: AccountAlertRuleRequest
  property_count: 5
  slug: narmi-account-alert-rule-request
- name: AccountAlertRule
  property_count: 10
  slug: narmi-account-alert-rule
- name: AccountBalanceDocResponse
  property_count: 1
  slug: narmi-account-balance-doc-response
- name: AccountBalancesDocResponse
  property_count: 1
  slug: narmi-account-balances-doc-response
- name: AchTransactionRequest
  property_count: 7
  slug: narmi-ach-transaction-request
- name: ACHDetails
  property_count: 6
  slug: narmi-achdetails
- name: ACHImportCSVUploadResponse
  property_count: 6
  slug: narmi-achimport-csvupload-response
- name: ACHImportNACHAUploadRequest
  property_count: 6
  slug: narmi-achimport-nachaupload-request
- name: ACHImportNACHAUploadResponse
  property_count: 6
  slug: narmi-achimport-nachaupload-response
- name: ACHPaymentRequest
  property_count: 10
  slug: narmi-achpayment-request
- name: ACHPayment
  property_count: 17
  slug: narmi-achpayment
- name: Address
  property_count: 7
  slug: narmi-address
- name: AutomaticSavingsEnrollmentDeserializerRequest
  property_count: 2
  slug: narmi-automatic-savings-enrollment-deserializer-request
- name: AutomaticSavingsEnrollment
  property_count: 4
  slug: narmi-automatic-savings-enrollment
- name: BaiTransactionType
  property_count: 3
  slug: narmi-bai-transaction-type
- name: BillPayDestroy
  property_count: 1
  slug: narmi-bill-pay-destroy
- name: CardInfo
  property_count: 9
  slug: narmi-card-info
- name: CardLimits
  property_count: 5
  slug: narmi-card-limits
- name: CardOfferEnrollmentStatus
  property_count: 1
  slug: narmi-card-offer-enrollment-status
- name: CardOffer
  property_count: 16
  slug: narmi-card-offer
- name: CardTravelNoteRequest
  property_count: 3
  slug: narmi-card-travel-note-request
- name: CommonCard
  property_count: 8
  slug: narmi-common-card
- name: CreateAnswerRequest
  property_count: 3
  slug: narmi-create-answer-request
- name: CreateDepositRequestRequest
  property_count: 4
  slug: narmi-create-deposit-request-request
- name: CreateDepositResponse
  property_count: 1
  slug: narmi-create-deposit-response
- name: CreateEnrollmentUrlsResponse
  property_count: 1
  slug: narmi-create-enrollment-urls-response
- name: CreateSudoRequest
  property_count: 2
  slug: narmi-create-sudo-request
- name: CreateSudo
  property_count: 1
  slug: narmi-create-sudo
- name: CSVFieldMappingRequest
  property_count: 18
  slug: narmi-csvfield-mapping-request
- name: CSVFieldMapping
  property_count: 21
  slug: narmi-csvfield-mapping
- name: DataAccessConsentRequest
  property_count: 4
  slug: narmi-data-access-consent-request
- name: DepositResponse
  property_count: 1
  slug: narmi-deposit-response
- name: DepositsResponse
  property_count: 3
  slug: narmi-deposits-response
- name: EnrollmentCompleteDocRequest
  property_count: 1
  slug: narmi-enrollment-complete-doc-request
- name: EnrollmentDocRequest
  property_count: 6
  slug: narmi-enrollment-doc-request
- name: Enrollment
  property_count: 2
  slug: narmi-enrollment
- name: EnrollmentUrlCreateRequest
  property_count: 5
  slug: narmi-enrollment-url-create-request
- name: ExternalAccountCreateRequest
  property_count: 6
  slug: narmi-external-account-create-request
- name: ExternalAccountVerificationRequest
  property_count: 1
  slug: narmi-external-account-verification-request
- name: FedNowEligibility
  property_count: 4
  slug: narmi-fed-now-eligibility
- name: FedNowTransaction
  property_count: 11
  slug: narmi-fed-now-transaction
- name: FednowPayment
  property_count: 17
  slug: narmi-fednow-payment
- name: FedwireDestinationRequest
  property_count: 4
  slug: narmi-fedwire-destination-request
- name: FedwireDestination
  property_count: 5
  slug: narmi-fedwire-destination
- name: FedwireTemplateRequest
  property_count: 6
  slug: narmi-fedwire-template-request
- name: FedwireTemplate
  property_count: 9
  slug: narmi-fedwire-template
- name: ImpressionRequest
  property_count: 1
  slug: narmi-impression-request
- name: Impression
  property_count: 3
  slug: narmi-impression
- name: IncomeSourceRequest
  property_count: 5
  slug: narmi-income-source-request
- name: IncomeSource
  property_count: 6
  slug: narmi-income-source
- name: InstitutionNameResponse
  property_count: 1
  slug: narmi-institution-name-response
- name: LoanAlertRuleRequest
  property_count: 3
  slug: narmi-loan-alert-rule-request
- name: LoanAlertRule
  property_count: 7
  slug: narmi-loan-alert-rule
- name: LoanPaymentACHRequest
  property_count: 8
  slug: narmi-loan-payment-achrequest
- name: Merchant
  property_count: 7
  slug: narmi-merchant
- name: MessageCreateRequest
  property_count: 3
  slug: narmi-message-create-request
- name: MessagesResponse
  property_count: 1
  slug: narmi-messages-response
- name: MultiAccountTransactionsDownloadRequest
  property_count: 6
  slug: narmi-multi-account-transactions-download-request
- name: NestedScheduledTransfer
  property_count: 1
  slug: narmi-nested-scheduled-transfer
- name: PaginatedAccountStopsResponse
  property_count: 3
  slug: narmi-paginated-account-stops-response
- name: PaginatedAchTransactionList
  property_count: 3
  slug: narmi-paginated-ach-transaction-list
- name: PaginatedACHCompanyList
  property_count: 4
  slug: narmi-paginated-achcompany-list
- name: PaginatedBillPayeeList
  property_count: 3
  slug: narmi-paginated-bill-payee-list
- name: PaginatedBillPaymentList
  property_count: 3
  slug: narmi-paginated-bill-payment-list
- name: PaginatedCardTravelNoteList
  property_count: 4
  slug: narmi-paginated-card-travel-note-list
- name: PaginatedCSVFieldMappingList
  property_count: 4
  slug: narmi-paginated-csvfield-mapping-list
- name: PaginatedDataAccessConsentList
  property_count: 2
  slug: narmi-paginated-data-access-consent-list
- name: PaginatedDocumentList
  property_count: 4
  slug: narmi-paginated-document-list
- name: PaginatedImpressionList
  property_count: 4
  slug: narmi-paginated-impression-list
- name: PaginatedMFAList
  property_count: 3
  slug: narmi-paginated-mfalist
- name: PaginatedRecipientList
  property_count: 4
  slug: narmi-paginated-recipient-list
- name: PaginatedScheduledTransferList
  property_count: 3
  slug: narmi-paginated-scheduled-transfer-list
- name: PaginatedSubscriptionList
  property_count: 3
  slug: narmi-paginated-subscription-list
- name: PaginatedSwiftWireTemplateList
  property_count: 4
  slug: narmi-paginated-swift-wire-template-list
- name: PaginatedSwiftWireTransactionList
  property_count: 4
  slug: narmi-paginated-swift-wire-transaction-list
- name: PaginatedTeamList
  property_count: 3
  slug: narmi-paginated-team-list
- name: PatchedAccountStopRequest
  property_count: 3
  slug: narmi-patched-account-stop-request
- name: PatchedFedwireTemplateRequest
  property_count: 6
  slug: narmi-patched-fedwire-template-request
- name: PatchedSubscriptionRequest
  property_count: 5
  slug: narmi-patched-subscription-request
- name: PatchedSwiftWireTemplateRequest
  property_count: 9
  slug: narmi-patched-swift-wire-template-request
- name: PatchedTransactionRequest
  property_count: 3
  slug: narmi-patched-transaction-request
- name: PayeeCreateDocRequest
  property_count: 10
  slug: narmi-payee-create-doc-request
- name: Payee
  property_count: 1
  slug: narmi-payee
- name: PaymentCreateDocRequest
  property_count: 7
  slug: narmi-payment-create-doc-request
- name: Payment
  property_count: 1
  slug: narmi-payment
- name: Ping
  property_count: 1
  slug: narmi-ping
- name: RecipientRequest
  property_count: 3
  slug: narmi-recipient-request
- name: Recipient
  property_count: 8
  slug: narmi-recipient
- name: RetrieveAchTransaction
  property_count: 1
  slug: narmi-retrieve-ach-transaction
- name: RetrieveSudoResponse
  property_count: 1
  slug: narmi-retrieve-sudo-response
- name: ScheduledACHPaymentRequest
  property_count: 11
  slug: narmi-scheduled-achpayment-request
- name: ScheduledACHPayment
  property_count: 16
  slug: narmi-scheduled-achpayment
- name: ScheduledTransferRequest
  property_count: 9
  slug: narmi-scheduled-transfer-request
- name: SubscriptionRequest
  property_count: 5
  slug: narmi-subscription-request
- name: SubscriptionResponse
  property_count: 1
  slug: narmi-subscription-response
- name: Subscription
  property_count: 9
  slug: narmi-subscription
- name: SupportInfoResponse
  property_count: 1
  slug: narmi-support-info-response
- name: Survey
  property_count: 3
  slug: narmi-survey
- name: SwaggerInstitutionGet
  property_count: 1
  slug: narmi-swagger-institution-get
- name: SwiftWireTemplateRequest
  property_count: 9
  slug: narmi-swift-wire-template-request
- name: SwiftWireTemplate
  property_count: 12
  slug: narmi-swift-wire-template
- name: SwiftWireTransactionRequest
  property_count: 11
  slug: narmi-swift-wire-transaction-request
- name: SwiftWireTransaction
  property_count: 15
  slug: narmi-swift-wire-transaction
- name: ThreadCreateRequest
  property_count: 4
  slug: narmi-thread-create-request
- name: ThreadUpdateRequest
  property_count: 1
  slug: narmi-thread-update-request
- name: ThreadUploadPolicyCreateDocRequest
  property_count: 2
  slug: narmi-thread-upload-policy-create-doc-request
- name: ThreadUploadPolicyResponse
  property_count: 11
  slug: narmi-thread-upload-policy-response
- name: TransactionAlertRuleRequest
  property_count: 3
  slug: narmi-transaction-alert-rule-request
- name: TransactionAlertRule
  property_count: 7
  slug: narmi-transaction-alert-rule
- name: TransactionImagesResponse
  property_count: 1
  slug: narmi-transaction-images-response
- name: TransactionStatsResponse
  property_count: 4
  slug: narmi-transaction-stats-response
- name: TransactionsDetail
  property_count: 1
  slug: narmi-transactions-detail
- name: TransactionsResponse
  property_count: 3
  slug: narmi-transactions-response
- name: TransfersFee
  property_count: 4
  slug: narmi-transfers-fee
- name: UnverifiedACHTransaction
  property_count: 17
  slug: narmi-unverified-achtransaction
- name: UpdateAccountDocRequest
  property_count: 3
  slug: narmi-update-account-doc-request
- name: UserDocument
  property_count: 0
  slug: narmi-user-document
- name: UsersResponse
  property_count: 1
  slug: narmi-users-response
- name: VerifyEnrollmentDocRequest
  property_count: 1
  slug: narmi-verify-enrollment-doc-request
jsonld:
- class_count: 120
  name: Narmi Context
  property_count: 217
  slug: narmi-context
layout: provider
mcp_servers:
- description: Narmi launched the first Model Context Protocol (MCP) server deployed by a U.S. bank — in partnership with Grasshopper Bank in August 2025 — enabling business banking customers to query their financia
  name: Narmi MCP Server
  slug: narmi-mcp-server
modified: '2026-07-20'
name: Narmi
nav: Providers
network: true
overview: 'Narmi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including account balances API, Accounts API, ach companies API, and 41 more. Tagged areas include Company, Fintech, Digital Banking, Banking, and Payments.


  The Narmi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Narmi''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 45 more developer resources.'
plans:
- name: Narmi Plans Pricing
  plan_count: 4
  slug: narmi-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Narmi API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 2
  slug: narmi-rules
scopes:
- name: Narmi Scopes
  scope_count: 11
  slug: narmi-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 19.5
      score: 36.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.09
  coverage:
    artifact_dirs: 47
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 44.8
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/narmi/narmi-2026-08-07T184633.png
security:
- kind: authentication
  name: Narmi Authentication
  slug: narmi-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Narmi Domain Security
  slug: narmi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Narmi Vulnerability Disclosure
  slug: narmi-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: manage-card-controls
  slug: narmi-manage-card-controls
  url: https://artifacts.apis.io/narmi/skills/narmi-manage-card-controls.md
- name: originate-ach-payment
  slug: narmi-originate-ach-payment
  url: https://artifacts.apis.io/narmi/skills/narmi-originate-ach-payment.md
- name: read-accounts-and-transactions
  slug: narmi-read-accounts-and-transactions
  url: https://artifacts.apis.io/narmi/skills/narmi-read-accounts-and-transactions.md
slug: narmi
tags:
- Company
- Fintech
- Digital Banking
- Banking
- Payments
- ACH
- Wires
- FedNow
- Cards
- Financial Services
website: https://www.narmi.com
---
