---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 1
  name: Falcon Agentic Access
  operation_count: 110
  slug: falcon-agentic-access
  summary_line: 110 operations · 57 acting · 1 human-in-the-loop
api_count: 93
apis:
- description: Falcon's RESTful embedded-finance API for card issuance, lending, and program management. All responses are JSON; authentication is a JWT bearer token obtained from a client-id/client-secret login, wi
  name: Falcon API
  slug: falcon-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Account API from Falcon — 18 operation(s) for account.
  name: Falcon Account API
  phrasing_intents:
  - id: putAccount
    intent: Update a user account's credit limit and due date
    question: How do I raise a user's credit limit and change their due date?
  - id: fund-user-account
    intent: Fund a user account from an enterprise account
    question: How do I move money from an enterprise account into a user's account?
  - id: getAccountUsers
    intent: List user accounts
    question: Which user accounts exist in my tenant?
  - id: getAccountByAccountId
    intent: View a user account's details
    question: What are the details of a specific user account?
  - id: add-card
    intent: Issue a new credit card to a user
    question: How do I issue a virtual or physical card to an active user?
  - id: post-fee
    intent: Post a fee to an account
    question: How do I charge a fee to a user account?
  - id: get-account-fees
    intent: List the fees on an account
    question: What fees have been posted to an account?
  - id: reverse-funding
    intent: Reverse a funding from a user to an enterprise account
    question: How do I return money from a user account back to the enterprise account?
  phrasing_ops: 19
  slug: falcon-account-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Aggregator API from Falcon — 2 operation(s) for aggregator.
  name: Falcon Aggregator API
  phrasing_intents:
  - id: postAggregator
    intent: Add an aggregator
    question: How do I onboard a new aggregator?
  - id: view-enterprise-list
    intent: List enterprises onboarded by an aggregator
    question: Which enterprises has an aggregator onboarded?
  phrasing_ops: 2
  slug: falcon-aggregator-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Balance API from Falcon — 1 operation(s) for balance.
  name: Falcon Balance API
  phrasing_intents:
  - id: convert-outstanding-balance
    intent: Convert an outstanding balance to EMI
    question: How do I turn a customer's unpaid balance into an EMI plan?
  phrasing_ops: 1
  slug: falcon-balance-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Banking API from Falcon — 2 operation(s) for banking.
  name: Falcon Banking API
  phrasing_intents:
  - id: fetch-payment-options
    intent: List payment options for a payment
    question: Which payment modes are available for a payment?
  - id: validate-vpa
    intent: Validate a UPI virtual payment address
    question: How do I check that a UPI virtual payment address is valid?
  phrasing_ops: 2
  slug: falcon-banking-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Card API from Falcon — 9 operation(s) for card.
  name: Falcon Card API
  phrasing_intents:
  - id: view-add-on-card-limit
    intent: View an add-on card's spend limit
    question: What credit limit is set on my add-on card?
  - id: add-on-card
    intent: Issue an add-on card
    question: How do I issue a supplementary card to an active user?
  - id: getCardCardDetailsByAccountId
    intent: List cards linked to an account
    question: Which cards are linked to a given account?
  - id: generate-otp
    intent: Generate an OTP for a card PIN
    question: How do I generate an OTP to set a physical card's PIN?
  - id: change-spend-limits
    intent: Change a card's domestic and international limits
    question: How do I raise the daily spending limit on a card?
  - id: set-pin
    intent: Set or change a card PIN
    question: How do I set a PIN on a physical card?
  - id: enable-disable-card
    intent: Enable or disable a card
    question: How do I disable a card that was stolen?
  - id: change-channel-statuses
    intent: Turn on or off card channels
    question: How do I switch off international transactions on a card?
  phrasing_ops: 9
  slug: falcon-card-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Card Cvv API from Falcon — 1 operation(s) for card cvv.
  name: Falcon Card Cvv API
  phrasing_intents:
  - id: view-card-cvv
    intent: View a card's CVV
    question: How do I see the CVV of a card?
  phrasing_ops: 1
  slug: falcon-card-cvv-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Cc Open Api API from Falcon — 4 operation(s) for cc open api.
  name: Falcon Cc Open API
  phrasing_intents:
  - id: block-card
    intent: Block a card permanently
    question: How do I permanently block a card?
  - id: view-channel-status
    intent: Check a card's channel status
    question: Is a particular channel on a card enabled?
  - id: replace-blocked-card
    intent: Replace a permanently blocked card
    question: How do I get a replacement card after permanently blocking one?
  - id: validate-card-details
    intent: Validate card details
    question: Can I check that a card number, expiry and CVV are valid?
  phrasing_ops: 4
  slug: falcon-cc-open-api-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Close API from Falcon — 1 operation(s) for close.
  name: Falcon Close API
  phrasing_intents:
  - id: postCloseAccountByAccountIdByBankCode
    intent: Close a zero-balance credit card account
    question: Can I close a credit card account that still has accrued interest?
  phrasing_ops: 1
  slug: falcon-close-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Convert Emi API from Falcon — 1 operation(s) for convert emi.
  name: Falcon Convert Emi API
  phrasing_intents:
  - id: convert-emi
    intent: Convert a transaction to an EMI
    question: Can I turn a single transaction into an EMI plan?
  phrasing_ops: 1
  slug: falcon-convert-emi-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Dispute API from Falcon — 4 operation(s) for dispute.
  name: Falcon Dispute API
  phrasing_intents:
  - id: add-dispute
    intent: Raise a dispute over a transaction
    question: How do I dispute a charge a customer paid with a card?
  - id: update-dispute-status
    intent: Update a dispute's status
    question: How do I mark a dispute as won or lost?
  - id: view-dispute-details
    intent: Get a dispute's details
    question: What are the details of a specific dispute?
  - id: view-dispute-list
    intent: List a user's disputes
    question: Which disputes has a particular user raised?
  phrasing_ops: 4
  slug: falcon-dispute-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Due Date API from Falcon — 1 operation(s) for due date.
  name: Falcon Due Date API
  phrasing_intents:
  - id: change-account-duedate
    intent: Change an account's due date
    question: How do I move an account's due date to a new day?
  phrasing_ops: 1
  slug: falcon-due-date-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Emi Details API from Falcon — 1 operation(s) for emi details.
  name: Falcon Emi Details API
  phrasing_intents:
  - id: view-emi-details
    intent: View an EMI plan
    question: What does a particular EMI plan include?
  phrasing_ops: 1
  slug: falcon-emi-details-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Emi Plan API from Falcon — 1 operation(s) for emi plan.
  name: Falcon Emi Plan API
  phrasing_intents:
  - id: get-emi-plan
    intent: View an EMI plan by program ID
    question: How do I look up an EMI plan using its program ID?
  phrasing_ops: 1
  slug: falcon-emi-plan-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Employee API from Falcon — 1 operation(s) for employee.
  name: Falcon Employee API
  phrasing_intents:
  - id: getEmployeeByEnterpriseID
    intent: List users of an enterprise
    question: Who are the users registered to my enterprise?
  phrasing_ops: 1
  slug: falcon-employee-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Enterprise API from Falcon — 3 operation(s) for enterprise.
  name: Falcon Enterprise API
  phrasing_intents:
  - id: add-enterprise-admin
    intent: Add an administrator to an enterprise
    question: How do I add an admin to an enterprise?
  - id: updateEnterprise
    intent: Update an enterprise's details
    question: Can I change an enterprise's registered name or GSTIN?
  - id: set-auto-debit-configuration-enterprise
    intent: Set auto-debit for an enterprise account
    question: How do I set up auto-pay for an enterprise account?
  - id: view-enterprise-auto-debit-configuration
    intent: View an enterprise's auto-debit setup
    question: What auto-debit configuration is set up for an enterprise account?
  phrasing_ops: 4
  slug: falcon-enterprise-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Enterprise Details API from Falcon — 1 operation(s) for enterprise details.
  name: Falcon Enterprise Details API
  phrasing_intents:
  - id: getEnterpriseDetails
    intent: Look up enterprise details by CIF
    question: How do I get the registered details of a company using its CIF?
  phrasing_ops: 1
  slug: falcon-enterprise-details-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Enterprise Summary API from Falcon — 1 operation(s) for enterprise summary.
  name: Falcon Enterprise Summary API
  phrasing_intents:
  - id: viewEnterpriseSummary
    intent: Summarize an enterprise's employee accounts
    question: How many employee accounts does an enterprise have across its programs?
  phrasing_ops: 1
  slug: falcon-enterprise-summary-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The FD API from Falcon — 1 operation(s) for fd.
  name: Falcon FD API
  phrasing_intents:
  - id: fetch-payment-status
    intent: Check a PhonePe payment's status
    question: Has the customer's PhonePe payment gone through?
  phrasing_ops: 1
  slug: falcon-fd-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Fee API from Falcon — 6 operation(s) for fee.
  name: Falcon Fee API
  phrasing_intents:
  - id: assign-fee-model
    intent: Assign a fee model to a program
    question: How do I attach a fee model to a card program?
  - id: add-fee-model
    intent: Create a fee model
    question: How do I create a new fee model with a revolving interest rate?
  - id: post-pending-fee
    intent: Post a pending fee for account closure
    question: How do I post a fee that was pending at account closure?
  - id: reverse-fee
    intent: Reverse a posted fee or interest
    question: How do I reverse a fee I already posted?
  - id: get-yet-to-be-posted-fee
    intent: View fees pending at account closure
    question: What fees would be charged if a customer closed their account today?
  - id: get-fee-model
    intent: View a fee model's charges
    question: What fees and charges are in a particular fee model?
  phrasing_ops: 6
  slug: falcon-fee-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Foreclose API from Falcon — 1 operation(s) for foreclose.
  name: Falcon Foreclose API
  phrasing_intents:
  - id: foreclose-emi
    intent: Raise a foreclosure request on an EMI
    question: How do I raise a foreclosure request on an EMI plan?
  phrasing_ops: 1
  slug: falcon-foreclose-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Foreclose Quote API from Falcon — 1 operation(s) for foreclose quote.
  name: Falcon Foreclose Quote API
  phrasing_intents:
  - id: foreclosure-quote
    intent: Get a foreclosure quote for an EMI plan
    question: How much will I pay to foreclose an EMI plan early?
  phrasing_ops: 1
  slug: falcon-foreclose-quote-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Initiate Payment API from Falcon — 1 operation(s) for initiate payment.
  name: Falcon Initiate Payment API
  phrasing_intents:
  - id: initiate-payment-pg
    intent: Repay a loan with a payment gateway
    question: How do I pay a loan amount through a payment gateway?
  phrasing_ops: 1
  slug: falcon-initiate-payment-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Interest API from Falcon — 2 operation(s) for interest.
  name: Falcon Interest API
  phrasing_intents:
  - id: post-accrued-interest
    intent: Post accrued interest to an account
    question: How do I post interest that has accrued on a credit card account?
  - id: view-accrued-interest
    intent: View accrued interest on an account
    question: How much interest has accrued on a card account?
  phrasing_ops: 2
  slug: falcon-interest-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Issuer API from Falcon — 4 operation(s) for issuer.
  name: Falcon Issuer API
  phrasing_intents:
  - id: add-issuer
    intent: Add a card issuer
    question: How do I add a new card issuer to Falcon?
  - id: update-issuer
    intent: Update an issuer's details
    question: Can I change an issuer's registered name after it is added?
  - id: activate-card
    intent: Activate a card
    question: How do I activate a card that was added but not yet activated?
  - id: view-issuer
    intent: View an issuer
    question: What details are stored for a given issuer?
  - id: view-issuer-programs
    intent: List an issuer's programs
    question: Which card programs does an issuer offer?
  phrasing_ops: 5
  slug: falcon-issuer-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The List Emi API from Falcon — 1 operation(s) for list emi.
  name: Falcon List Emi API
  phrasing_intents:
  - id: list-emi-list
    intent: List EMI plans matching a parameter
    question: Which EMI plans are running under a given parameter?
  phrasing_ops: 1
  slug: falcon-list-emi-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Non Pci Card API from Falcon — 1 operation(s) for non pci card.
  name: Falcon Non Pci Card API
  phrasing_intents:
  - id: view-non-pci-card-details
    intent: Get non-sensitive details of a non-PCI card
    question: What card number and expiry does a non-PCI card show?
  phrasing_ops: 1
  slug: falcon-non-pci-card-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Npa API from Falcon — 1 operation(s) for npa.
  name: Falcon Npa API
  phrasing_intents:
  - id: postNpaBankInduceStatus
    intent: Tag an account as bank-induced NPA
    question: How do I mark an enterprise account as bank-induced NPA?
  phrasing_ops: 1
  slug: falcon-npa-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Pci Card API from Falcon — 1 operation(s) for pci card.
  name: Falcon Pci Card API
  phrasing_intents:
  - id: view-pci-card-details
    intent: View a PCI card's details
    question: What are the details of a PCI card?
  phrasing_ops: 1
  slug: falcon-pci-card-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Product API from Falcon — 4 operation(s) for product.
  name: Falcon Product API
  phrasing_intents:
  - id: assign-program-aggregator
    intent: Assign a program to an aggregator
    question: Can I attach a new program to an aggregator?
  - id: view-aggregator-program
    intent: List programs subscribed by an aggregator
    question: Which programs is an aggregator subscribed to?
  - id: view-enterprise-program
    intent: List programs subscribed by an enterprise
    question: Which programs is a given enterprise subscribed to?
  - id: view-user-programs
    intent: List programs subscribed by a user
    question: What programs has a specific user subscribed to?
  phrasing_ops: 4
  slug: falcon-product-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Program API from Falcon — 5 operation(s) for program.
  name: Falcon Program API
  phrasing_intents:
  - id: add-program
    intent: Create a new credit card program
    question: How do I launch a new credit card program for my issuer?
  - id: create-duedate
    intent: Add a due date to a program
    question: How do I set a new due date for a card program?
  - id: get-program-duedates
    intent: List a program's due dates
    question: What are the due dates set for a credit card program?
  - id: program-config-honor
    intent: Set a program's fees and limits
    question: How do I set the annual fee and cash advance fee on a card program?
  - id: view-program-details
    intent: View a credit card program
    question: What are the details of a credit card program?
  - id: add-emi-plan
    intent: Add an EMI plan to a program
    question: How do I add a new EMI plan to a card program?
  phrasing_ops: 6
  slug: falcon-program-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Programs API from Falcon — 2 operation(s) for programs.
  name: Falcon Programs API
  phrasing_intents:
  - id: update-duedate
    intent: Update a program due date
    question: How do I change the due date of a program?
  - id: view-programs
    intent: List programs
    question: Which programs exist in my tenant?
  phrasing_ops: 2
  slug: falcon-programs-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Repayment API from Falcon — 1 operation(s) for repayment.
  name: Falcon Repayment API
  phrasing_intents:
  - id: repay-user-account
    intent: Pay a credit card bill
    question: How do I pay a customer's credit card bill?
  phrasing_ops: 1
  slug: falcon-repayment-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Reward API from Falcon — 3 operation(s) for reward.
  name: Falcon Reward API
  phrasing_intents:
  - id: get-reward-point-balance
    intent: View an account's reward point balance
    question: How many reward points does a cardholder have?
  - id: get-reward-point-details
    intent: View reward point activity for a date range
    question: How did a cardholder earn or lose reward points over a period?
  - id: get-reward-redemption-history
    intent: View reward redemption history
    question: What has a cardholder redeemed their reward points for?
  phrasing_ops: 3
  slug: falcon-reward-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Statement API from Falcon — 2 operation(s) for statement.
  name: Falcon Statement API
  phrasing_intents:
  - id: email-enterprise-statement
    intent: Email an enterprise statement to a contact
    question: How do I email a PDF statement to a corporate contact?
  - id: get-user-account-statement
    intent: View or download a user statement
    question: How do I download a user's statement?
  phrasing_ops: 2
  slug: falcon-statement-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Statement Past API from Falcon — 1 operation(s) for statement past.
  name: Falcon Statement Past API
  phrasing_intents:
  - id: get-past-user-account-statement
    intent: View or download a past user statement
    question: How do I download a past statement for a user account?
  phrasing_ops: 1
  slug: falcon-statement-past-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Statementlist API from Falcon — 4 operation(s) for statementlist.
  name: Falcon Statementlist API
  phrasing_intents:
  - id: get-enterprise-statement-list
    intent: List an enterprise account's statements
    question: What statements does an enterprise account have?
  - id: get-enterprise-past-statements
    intent: List past enterprise card statements
    question: What past credit card statements does a corporate account have?
  - id: get-enterprise-statement
    intent: View or download one enterprise statement
    question: Can I fetch a single past statement for a corporate account?
  - id: get-user-statement-list
    intent: List a user account's statements
    question: What statements does a user account have?
  phrasing_ops: 4
  slug: falcon-statementlist-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Transaction Eligibility API from Falcon — 1 operation(s) for transaction eligibility.
  name: Falcon Transaction Eligibility API
  phrasing_intents:
  - id: transaction-eligibility
    intent: Check if a transaction is EMI-eligible
    question: Is this transaction eligible for EMI conversion?
  phrasing_ops: 1
  slug: falcon-transaction-eligibility-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The Update Status Emi Plan API from Falcon — 1 operation(s) for update status emi plan.
  name: Falcon Update Status Emi Plan API
  phrasing_intents:
  - id: putUpdateStatusEmiPlan
    intent: Update an EMI plan's status
    question: How do I mark an EMI plan as completed?
  phrasing_ops: 1
  slug: falcon-update-status-emi-plan-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The User API from Falcon — 8 operation(s) for user.
  name: Falcon User API
  phrasing_intents:
  - id: add-user
    intent: Add a new user to a program
    question: How do I add a new user to a Falcon program?
  - id: postUserByUserIdAccount
    intent: Open a new account for an existing user
    question: How do I open a savings account for a user who is already in the system?
  - id: get-user-by-cif
    intent: Look up a user by CIF number
    question: How do I find a user's details from their CIF number?
  - id: get-all-repayments
    intent: Get all repayments for an account
    question: How do I pull every repayment made on an account between two dates?
  - id: view-user-auto-debit-configuration
    intent: View a user's auto-debit settings
    question: How do I check whether auto debit is enabled for a user's account?
  - id: post-repayment
    intent: Post a repayment to a user's account
    question: How do I record a payment made to a user's credit card account?
  - id: update-user-details
    intent: Update a user's contact details
    question: How do I update a user's mobile number and email?
  - id: view-user-details
    intent: View a user's details
    question: How do I see the details of a particular user?
  phrasing_ops: 9
  slug: falcon-user-api
- baseURL: https://credituat.falconfs.com
  baseurl_source: declared
  description: The View Amortisation Schedules API from Falcon — 1 operation(s) for view amortisation schedules.
  name: Falcon View Amortisation Schedules API
  phrasing_intents:
  - id: view-amortisation-schedules
    intent: View an EMI amortisation schedule
    question: How do I see the repayment schedule for an EMI plan?
  phrasing_ops: 1
  slug: falcon-view-amortisation-schedules-api
artifact_total: 64
common:
- group: other
  href: https://artifacts.apis.io/falcon/capabilities/falcon-capability-edges.yml
  title: Falcon Business Capability Map
  type: CapabilityMap
  url: capabilities/falcon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/falcon/agentic-access/falcon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/falcon-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/falcon/rules/falcon-rules.yml
  title: ''
  type: Spectral
  url: rules/falcon-rules.yml
- group: design
  href: https://artifacts.apis.io/falcon/json-ld/falcon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/falcon-context.jsonld
- group: design
  href: https://artifacts.apis.io/falcon/vocabulary/falcon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/falcon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/falcon/data-model/falcon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/falcon-data-model.yml
- group: design
  href: https://artifacts.apis.io/falcon/errors/falcon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/falcon-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/falcon/well-known/falcon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/falcon-well-known.yml
- group: other
  href: https://artifacts.apis.io/falcon/hosts/falcon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/falcon-hosts.yml
- group: other
  href: https://artifacts.apis.io/falcon/vendors/falcon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/falcon-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://falconfs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.falconfs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.falconfs.com/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://docs.falconfs.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.falconfs.com/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://falconfs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://falconfs.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://falconfs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://falconfs.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://docs.falconfs.com/docs/certifications
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.falconfs.com/reference/versioning
- group: auth
  href: https://artifacts.apis.io/falcon/authentication/falcon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/falcon-authentication.yml
- group: design
  href: https://artifacts.apis.io/falcon/conventions/falcon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/falcon-conventions.yml
- group: design
  href: https://artifacts.apis.io/falcon/lifecycle/falcon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/falcon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/falcon/conformance/falcon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/falcon-conformance.yml
- group: design
  href: https://artifacts.apis.io/falcon/errors/falcon-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/falcon-error-codes.yml
- group: start
  href: https://artifacts.apis.io/falcon/sandbox/falcon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/falcon-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/falcon/security/falcon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falcon-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/falcon/llms/falcon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/falcon-llms.txt
- group: other
  href: https://artifacts.apis.io/falcon/privacy/falcon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/falcon-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/falcon/deprecation/falcon-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/falcon-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/falcon/compliance/falcon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/falcon-compliance.yml
created: '2026-07-17'
description: 'Falcon (Falcon Financial Services, falconfs.com) is a global embedded-finance and Banking-as-a-Service platform that lets fintechs, banks, and enterprises launch credit and payment products in days rather than months. Its developer-first REST APIs and no-code tooling cover the full issuance and lending lifecycle: issuer and program onboarding, enterprise and user KYC, credit-card issuance (virtual, physical, add-on, co-branded, corporate), accounts and credit limits, transactions, statements, repayments and auto-debit, EMI conversion and amortisation, disputes, rewards, interest, fees, funding, and reconciliations. Falcon holds its own lending and issuance licenses, is built on a modular multi-tenant architecture, and is certified against PCI DSS, ISO 27001:2022, and SOC 2. Product lines include Falcon CardFX (issuance), CreditFX (lending), WalletFX (prepaid/wallets), and SurgeFX (AI growth and portfolio tools).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/falcon.png
json_schemas:
- name: AddCorporateAdminRequest
  property_count: 5
  slug: falcon-add-corporate-admin-request
- name: AddCorporateAdminResponse
  property_count: 1
  slug: falcon-add-corporate-admin-response
- name: Address
  property_count: 6
  slug: falcon-address
- name: EmployeeResponse
  property_count: 4
  slug: falcon-employee-response
- name: EnterpriseCreditLimitRequest
  property_count: 3
  slug: falcon-enterprise-credit-limit-request
- name: EnterpriseProgramActionRequest
  property_count: 4
  slug: falcon-enterprise-program-action-request
- name: EnterpriseRequest
  property_count: 19
  slug: falcon-enterprise-request
- name: EnterpriseResponse
  property_count: 2
  slug: falcon-enterprise-response
- name: EnterpriseSummaryRequest
  property_count: 3
  slug: falcon-enterprise-summary-request
- name: EnterpriseSummaryResponse
  property_count: 23
  slug: falcon-enterprise-summary-response
- name: EnterpriseUpdateRequest
  property_count: 9
  slug: falcon-enterprise-update-request
- name: FeeWaiver
  property_count: 2
  slug: falcon-fee-waiver
- name: ProductRequest
  property_count: 17
  slug: falcon-product-request
- name: ProductResponse
  property_count: 6
  slug: falcon-product-response
- name: SpendLimits
  property_count: 5
  slug: falcon-spend-limits
- name: SuccessResponse
  property_count: 0
  slug: falcon-success-response
- name: TransactionCategory
  property_count: 8
  slug: falcon-transaction-category
- name: TransactionLimits
  property_count: 5
  slug: falcon-transaction-limits
jsonld:
- class_count: 28
  name: Falcon Context
  property_count: 131
  slug: falcon-context
layout: provider
modified: '2026-07-19'
name: Falcon
nav: Providers
network: true
overview: 'Falcon publishes 93 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Account API, Aggregator API, Balance API, and 38 more. Tagged areas include Company, Infrastructure, Financial Services, Banking, and Payments.


  The Falcon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Falcon''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 25 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Falcon API Rules
  rule_count: 14
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 5
  slug: falcon-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.72
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 35.6
    contract_quality: 72.4
    developer_ergonomics: 55.8
    discoverability: 89.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 40
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/falcon/falcon-2026-07-25T214200.png
security:
- kind: authentication
  name: Falcon Authentication
  slug: falcon-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Falcon Domain Security
  slug: falcon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: falcon
tags:
- Company
- Infrastructure
- Financial Services
- Banking
- Payments
- Credit Cards
- Embedded Finance
- Fintech
- Card Issuing
- Lending
- Banking as a Service
- India
website: https://falconfs.com/
---
