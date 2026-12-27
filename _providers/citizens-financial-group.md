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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Citizens Financial Group Agentic Access
  operation_count: 21
  slug: citizens-financial-group-agentic-access
  summary_line: 21 operations · 4 acting · 1 human-in-the-loop
api_count: 24
apis:
- description: Citizens Open Banking API is the FDX-aligned API surface launched in Q1 2025 that gives business, commercial, wealth, and private- banking customers a single endpoint to share account balances, transa
  name: Citizens Open Banking API
  slug: citizens-open-banking-api
- baseURL: https://api.citizensbank.com/fdx/v1.0
  baseurl_source: declared
  description: The Citizens Accounts API is the FDX-aligned account surface - account list, account detail, transactions, contact and payment networks - for authorized retrieval of Citizens Bank customer account inf
  name: Citizens Accounts API
  slug: citizens-accounts-api
- baseURL: https://api.citizensbank.com/fdx/v1.0
  baseurl_source: declared
  description: The Citizens Statements API enables authorized retrieval of Citizens Bank customer monthly statements for personal financial management and document workflows. Two operations - list an account's state
  name: Citizens Statements API
  slug: citizens-statements-api
- baseURL: https://api.citizensbank.com/authorize/v1.0
  baseurl_source: declared
  description: The Citizens Authorize API is the Citizens identity provider that authenticates a partner and grants access to bank resources such as accounts and transactions. The published contract declares only th
  name: Citizens Authorize API
  slug: citizens-authorize-api
- baseURL: https://sandboxapi.citizensbank.com/v1/atm-locator
  baseurl_source: declared
  description: The Citizens ATM Locator API enables searching for Citizens Bank ATMs throughout the USA using zip code, street address, or geographical coordinates, returning location, hours of operation and whether
  name: Citizens ATM Locator API
  slug: citizens-atm-locator-api
- baseURL: https://sandboxapi.citizensbank.com/v1/branch-locator
  baseurl_source: declared
  description: The Citizens Branch Locator API enables searching for Citizens Bank branches throughout the USA using zip code, street address, geographical coordinates or routing number. Like the ATM Locator it is p
  name: Citizens Branch Locator API
  slug: citizens-branch-locator-api
- description: Citizens Pay is the buy-now-pay-later embedded financing platform offered by Citizens Bank. The Citizens Pay developer portal that previously exposed merchant integration, underwriting and installment
  name: Citizens Pay API
  slug: citizens-pay-api
- baseURL: https://apis.citizensbank.com/v1/account-transfer
  baseurl_source: contract
  description: The Account Transfer API from Citizens Financial Group — 1 operation(s) for account transfer.
  name: Citizens Financial Group Account Transfer API
  phrasing_intents:
  - id: initiateTransfer
    intent: Transfer funds between my accounts
    question: How do I move money from one of my Citizens accounts to another?
  phrasing_ops: 1
  slug: citizens-financial-group-account-transfer-api
- baseURL: https://api.citizensbank.com/fdx/v1.0
  baseurl_source: declared
  description: The Accounts API from Citizens Financial Group — 7 operation(s) for accounts.
  name: Citizens Financial Group Accounts API
  phrasing_intents:
  - id: getAccountsByAccountIdContact
    intent: Get the contact for an account
    question: Who is the contact person on a specific account?
  - id: getAccountsByAccountIdPaymentNetworks
    intent: List payment networks linked to an account
    question: Which payment networks are linked to a given account?
  - id: getAccountsByAccountIdTransactions
    intent: List transactions on an account
    question: What transactions have happened on a specific account?
  - id: getAccountsByAccountId
    intent: Get an account's details
    question: What are the details of a specific account?
  - id: getAccounts
    intent: List the user's accounts
    question: Which accounts does the user have?
  - id: getAccountsByAccountIdStatements
    intent: List statements for an account
    question: What statements have been issued for an account?
  - id: getAccountsByAccountIdStatementsByStatementId
    intent: Get one account statement
    question: How do I read a customer's account statement?
  phrasing_ops: 7
  slug: citizens-financial-group-accounts-api
- baseURL: https://apis.citizensbank.com/v1/account-validation
  baseurl_source: contract
  description: The Get Account Inquiry Status API from Citizens Financial Group — 1 operation(s) for get account inquiry status.
  name: Citizens Financial Group Get Account Inquiry Status API
  phrasing_intents:
  - id: getAccountInquiryByRefId
    intent: Check an account inquiry's status
    question: Has the account validation inquiry I submitted finished?
  phrasing_ops: 1
  slug: citizens-financial-group-get-account-inquiry-status-api
- baseURL: https://apis.citizensbank.com/v1/information-reporting
  baseurl_source: contract
  description: The Information Reporting API from Citizens Financial Group — 3 operation(s) for information reporting.
  name: Citizens Financial Group Information Reporting API
  phrasing_intents:
  - id: getAccountDetails
    intent: Get balances for my authorized accounts
    question: Can my non-human account system look up the balances of the accounts it holds?
  - id: getAccountList
    intent: List accounts for an API user
    question: Which accounts does my API user have access to?
  - id: getTransactions
    intent: List transactions for an account
    question: Can my system fetch the transaction history of an account it is entitled to?
  phrasing_ops: 3
  slug: citizens-financial-group-information-reporting-api
- baseURL: https://apis.citizensbank.com/v1/account-validation
  baseurl_source: contract
  description: The Initiate Account Validation Inquiry API from Citizens Financial Group — 1 operation(s) for initiate account validation inquiry.
  name: Citizens Financial Group Initiate Account Validation Inquiry API
  phrasing_intents:
  - id: getAccountInquiry
    intent: Validate a payee's account details
    question: How do I check whether a beneficiary's bank account number is valid?
  phrasing_ops: 1
  slug: citizens-financial-group-initiate-account-validation-inquiry-api
- baseURL: https://apis.citizensbank.com/v3/payments
  baseurl_source: contract
  description: The Initiate Payment API from Citizens Financial Group — 1 operation(s) for initiate payment.
  name: Citizens Financial Group Initiate Payment API
  phrasing_intents:
  - id: initiatePayment
    intent: Submit a payment instruction
    question: How do I send a payment to a counterparty account?
  phrasing_ops: 1
  slug: citizens-financial-group-initiate-payment-api
- baseURL: https://api.citizensbank.com/fdx/v1.0
  baseurl_source: declared
  description: The Latitude API from Citizens Financial Group — 1 operation(s) for latitude.
  name: Citizens Financial Group Latitude API
  phrasing_intents:
  - id: getLatitude\{latitude}LongitudeByLongitude
    intent: Find the branch at a latitude and longitude
    question: Which Citizens branch is located at a given latitude and longitude?
  phrasing_ops: 1
  slug: citizens-financial-group-latitude-api
- baseURL: https://apis.citizensbank.com/v3/payments
  baseurl_source: contract
  description: The Participant Status API from Citizens Financial Group — 1 operation(s) for participant status.
  name: Citizens Financial Group Participant Status API
  phrasing_intents:
  - id: checkParticipantStatus
    intent: Check participant status for a routing number
    question: Is a routing number a wire or RTP participant?
  phrasing_ops: 1
  slug: citizens-financial-group-participant-status-api
- baseURL: https://apis.citizensbank.com/v3/payments
  baseurl_source: contract
  description: The Payment Status API from Citizens Financial Group — 1 operation(s) for payment status.
  name: Citizens Financial Group Payment Status API
  phrasing_intents:
  - id: retrievePaymentStatus
    intent: Check the status of a payment
    question: Has the payment I submitted been processed yet?
  phrasing_ops: 1
  slug: citizens-financial-group-payment-status-api
- baseURL: https://api.citizensbank.com/fdx/v1.0
  baseurl_source: declared
  description: The Postalcode API from Citizens Financial Group — 1 operation(s) for postalcode.
  name: Citizens Financial Group Postalcode API
  phrasing_intents:
  - id: findBranchesByPostalCode
    intent: Find branches by postal code
    question: Which Citizens Bank branches are near a given zip code?
  phrasing_ops: 1
  slug: citizens-financial-group-postalcode-api
- baseURL: https://api.citizensbank.com/authorize/v1.0
  baseurl_source: contract
  description: The Revoke API from Citizens Financial Group — 1 operation(s) for revoke.
  name: Citizens Financial Group Revoke API
  phrasing_intents:
  - id: postRevoke
    intent: Revoke a client's access token
    question: How do I revoke a partner's token so they lose access to accounts?
  phrasing_ops: 1
  slug: citizens-financial-group-revoke-api
- baseURL: https://api.citizensbank.com/fdx/v1.0
  baseurl_source: declared
  description: The Routingnumber API from Citizens Financial Group — 1 operation(s) for routingnumber.
  name: Citizens Financial Group Routingnumber API
  phrasing_intents:
  - id: getRoutingnumberByRoutingnumber
    intent: Look up a bank by routing number
    question: Which bank uses a given routing number?
  phrasing_ops: 1
  slug: citizens-financial-group-routingnumber-api
- baseURL: https://api.citizensbank.com/fdx/v1.0
  baseurl_source: declared
  description: The State API from Citizens Financial Group — 1 operation(s) for state.
  name: Citizens Financial Group State API
  phrasing_intents:
  - id: getStateByStateCityByCity
    intent: Get state and city details
    question: What state and city details are available for a given city?
  phrasing_ops: 1
  slug: citizens-financial-group-state-api
artifact_total: 59
common:
- group: other
  href: https://artifacts.apis.io/citizens-financial-group/capabilities/citizens-financial-group-capability-edges.yml
  title: Citizens Financial Group Business Capability Map
  type: CapabilityMap
  url: capabilities/citizens-financial-group-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/vocabulary/citizens-financial-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citizens-financial-group-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/citizens-financial-group/hosts/citizens-financial-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citizens-financial-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/citizens-financial-group/vendors/citizens-financial-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/citizens-financial-group-vendors.yml
- group: other
  href: https://artifacts.apis.io/citizens-financial-group/overlays/citizens-financial-group-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citizens-financial-group-payments-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-initiate-payment.md
  title: ''
  type: AgentSkill
  url: skills/citizens-financial-group-initiate-payment.md
- group: other
  href: https://artifacts.apis.io/citizens-financial-group/overlays/citizens-financial-group-account-validation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citizens-financial-group-account-validation-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-validate-payee-account.md
  title: ''
  type: AgentSkill
  url: skills/citizens-financial-group-validate-payee-account.md
- group: other
  href: https://artifacts.apis.io/citizens-financial-group/overlays/citizens-financial-group-account-transfer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citizens-financial-group-account-transfer-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-transfer-between-own-accounts.md
  title: ''
  type: AgentSkill
  url: skills/citizens-financial-group-transfer-between-own-accounts.md
- group: other
  href: https://artifacts.apis.io/citizens-financial-group/overlays/citizens-financial-group-information-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citizens-financial-group-information-reporting-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-report-balances-and-transactions.md
  title: ''
  type: AgentSkill
  url: skills/citizens-financial-group-report-balances-and-transactions.md
- group: agent
  href: https://artifacts.apis.io/citizens-financial-group/agentic-access/citizens-financial-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citizens-financial-group-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.citizensbank.com
- group: start
  title: ''
  type: Portal
  url: https://developer.citizensbank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.citizensbank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.citizensbank.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.citizensbank.com/product
- group: start
  title: ''
  type: Sandbox
  url: https://sandboxdeveloper.citizensbank.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.citizensbank.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.citizensbank.com/customer-service/contact-us.aspx
- group: start
  title: ''
  type: Login
  url: https://developer.citizensbank.com/user/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rbs-citizens-financial-group
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.citizensbank.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://investor.citizensbank.com/about-us/newsroom/latest-news/2025/2025-03-27.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.citizensbank.com/account-safeguards/privacy.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.citizensbank.com/account-safeguards/terms-of-use.aspx
- group: auth
  href: https://artifacts.apis.io/citizens-financial-group/authentication/citizens-financial-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citizens-financial-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/citizens-financial-group/scopes/citizens-financial-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/citizens-financial-group-scopes.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/conventions/citizens-financial-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citizens-financial-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/conventions/citizens-financial-group-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/citizens-financial-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/conformance/citizens-financial-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citizens-financial-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/lifecycle/citizens-financial-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/citizens-financial-group-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/data-model/citizens-financial-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citizens-financial-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/errors/citizens-financial-group-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/citizens-financial-group-error-codes.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/errors/citizens-financial-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citizens-financial-group-problem-types.yml
- group: build
  href: https://artifacts.apis.io/citizens-financial-group/errors/citizens-financial-group-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/citizens-financial-group-decline-codes.yml
- group: commercial
  href: https://artifacts.apis.io/citizens-financial-group/plans/citizens-financial-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citizens-financial-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/citizens-financial-group/rate-limits/citizens-financial-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citizens-financial-group-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/citizens-financial-group/sandbox/citizens-financial-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/citizens-financial-group-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/citizens-financial-group/security/citizens-financial-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citizens-financial-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/citizens-financial-group/security/citizens-financial-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citizens-financial-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/citizens-financial-group/security/citizens-financial-group-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/citizens-financial-group-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/citizens-financial-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/citizens-financial-group/mcp/citizens-financial-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/citizens-financial-group-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/citizens-financial-group/finops/citizens-financial-group-finops.yml
  title: ''
  type: FinOps
  url: finops/citizens-financial-group-finops.yml
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/json-ld/citizens-financial-group-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citizens-financial-group-context.jsonld
- group: design
  href: https://artifacts.apis.io/citizens-financial-group/rules/citizens-financial-group-rules.yml
  title: ''
  type: Spectral
  url: rules/citizens-financial-group-rules.yml
created: '2026-03-23'
description: 'Citizens Financial Group is one of the oldest and largest financial institutions in the United States, serving individuals, small businesses, middle-market companies and large corporations through Citizens Bank and its subsidiaries. Citizens runs a public IBM API Connect developer portal at developer.citizensbank.com, with a matching sandbox at sandboxdeveloper.citizensbank.com, publishing twelve machine-readable contracts across four surfaces: an FDX-aligned account and statement surface, a commercial-banking surface (RTP and ACH payments, account validation, information reporting, internal transfer), an identity/authorize surface, and ATM and branch locators. The FDX Open Banking API launched in Q1 2025 gives business, commercial, wealth and private-banking customers one endpoint for sharing account and transaction data with authorized third parties. Access is partner-gated throughout, and sandbox testing is mandatory.'
finops:
- has_sources: true
  method: derived
  name: Citizens Financial Group Finops
  primary_unit: ''
  service_category: ''
  slug: citizens-financial-group-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/citizens-financial-group.png
json_schemas:
- name: Account Contact entity
  property_count: 4
  slug: citizens-financial-group-account-contact
- name: AccountDetailRequest
  property_count: 2
  slug: citizens-financial-group-account-detail-request
- name: AccountInquiryResponse
  property_count: 6
  slug: citizens-financial-group-account-inquiry-response
- name: AccountListResponseData
  property_count: 6
  slug: citizens-financial-group-account-list-response-data
- name: Account Payment Network entity
  property_count: 6
  slug: citizens-financial-group-account-payment-network
- name: AccountStatusInquiryRequest
  property_count: 2
  slug: citizens-financial-group-account-status-inquiry-request
- name: AccountTransactionRequest
  property_count: 6
  slug: citizens-financial-group-account-transaction-request
- name: AccountTransactionResponse
  property_count: 6
  slug: citizens-financial-group-account-transaction-response
- name: AccountTransferRequest
  property_count: 4
  slug: citizens-financial-group-account-transfer-request
- name: AccountTransferResponse
  property_count: 6
  slug: citizens-financial-group-account-transfer-response
- name: Accounts entity
  property_count: 3
  slug: citizens-financial-group-accounts
- name: BalanceInquiryResponseData
  property_count: 6
  slug: citizens-financial-group-balance-inquiry-response-data
- name: BalanceInquiryResponseData2
  property_count: 6
  slug: citizens-financial-group-balance-inquiry-response-data2
- name: inline_response_200
  property_count: 0
  slug: citizens-financial-group-inline-response-200
- name: ParticipantStatusQuery
  property_count: 2
  slug: citizens-financial-group-participant-status-query
- name: ParticipantStatusSummary
  property_count: 7
  slug: citizens-financial-group-participant-status-summary
- name: PaymentInitiationRequest
  property_count: 8
  slug: citizens-financial-group-payment-initiation-request
- name: PaymentInitiationResponse
  property_count: 3
  slug: citizens-financial-group-payment-initiation-response
- name: PaymentStatusRequest
  property_count: 2
  slug: citizens-financial-group-payment-status-request
- name: PaymentStatusResponse
  property_count: 9
  slug: citizens-financial-group-payment-status-response
- name: SearchByPostalResponse
  property_count: 1
  slug: citizens-financial-group-search-by-postal-response
- name: An array of statements
  property_count: 3
  slug: citizens-financial-group-statements
- name: String255
  property_count: 0
  slug: citizens-financial-group-string255
- name: Transactions Entity
  property_count: 3
  slug: citizens-financial-group-transactions
jsonld:
- class_count: 18
  name: Citizens Financial Group Context
  property_count: 0
  slug: citizens-financial-group-context
layout: provider
modified: '2026-09-05'
name: Citizens Financial Group
nav: Providers
network: true
overview: 'Citizens Financial Group publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Citizens Accounts API, Citizens Statements API, Citizens Authorize API, and 17 more. Tagged areas include Banking, Buy Now Pay Later, Financial Services, FDX, and Locator.


  The Citizens Financial Group catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Citizens Financial Group''s developer surface includes developer portal, documentation, API reference, sandbox, support, authentication, and 42 more developer resources.'
plans:
- name: Citizens Financial Group Plans Pricing
  plan_count: 11
  slug: citizens-financial-group-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 8
  name: Citizens Financial Group Rate Limits
  slug: citizens-financial-group-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Citizens Financial Group API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: citizens-financial-group-rules
scopes:
- name: Citizens Financial Group Scopes
  scope_count: 5
  slug: citizens-financial-group-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.46
      facet: regulatory
      mean: 20.4
      score: 50.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 49.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.07
  coverage:
    artifact_dirs: 34
    catalog_earned: 81.0
    catalog_earned_first_party: 24.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 33.3
    contract_quality: 62.1
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 30.8
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fdx
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 50.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/citizens-financial-group/citizens-financial-group-2026-06-20T174413.png
security:
- kind: authentication
  name: Citizens Financial Group Authentication
  slug: citizens-financial-group-authentication
  summary_line: oauth2/apiKey/mutualTLS · 5 schemes
- kind: domain-security
  name: Citizens Financial Group Domain Security
  slug: citizens-financial-group-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Citizens Financial Group Vulnerability Disclosure
  slug: citizens-financial-group-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 5
skills:
- name: citizens-find-atm-or-branch
  slug: citizens-financial-group-find-atm-or-branch
  url: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-find-atm-or-branch.md
- name: citizens-initiate-payment
  slug: citizens-financial-group-initiate-payment
  url: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-initiate-payment.md
- name: citizens-report-balances-and-transactions
  slug: citizens-financial-group-report-balances-and-transactions
  url: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-report-balances-and-transactions.md
- name: citizens-transfer-between-own-accounts
  slug: citizens-financial-group-transfer-between-own-accounts
  url: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-transfer-between-own-accounts.md
- name: citizens-validate-payee-account
  slug: citizens-financial-group-validate-payee-account
  url: https://artifacts.apis.io/citizens-financial-group/skills/citizens-financial-group-validate-payee-account.md
slug: citizens-financial-group
tags:
- Banking
- Buy Now Pay Later
- Financial Services
- FDX
- Locator
- Open Banking
- Payments
website: https://www.citizensbank.com
---
