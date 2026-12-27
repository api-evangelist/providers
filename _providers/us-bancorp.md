---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: US Bancorp Agentic Access
  operation_count: 15
  slug: us-bancorp-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 4
apis:
- description: The Wire Transfers API enables domestic and international wire transfer origination from U.S. Bank corporate accounts for large-value, time-sensitive payments.
  name: US Bank Wire Transfers API
  slug: us-bank-wire-transfers
- description: The Data Toolbox API provides access to U.S. Bank retail banking consumer account data including checking, savings, credit card, mortgage, and brokerage account information. Used to build personalized
  name: US Bank Data Toolbox API
  slug: us-bank-data-toolbox
- description: The Voyager Fleet API suite provides fleet management capabilities for the Voyager network, enabling access to fleet transaction data, vehicle management, account information, and reporting for corpor
  name: US Bank Voyager Fleet API
  slug: us-bank-voyager
- description: The Freight Payment API suite provides freight audit and payment processing capabilities, enabling freight shippers to submit and receive transaction data through a single API and manage freight payme
  name: US Bank Freight Payment API
  slug: us-bank-freight-payment
- description: The Instant Payments API enables instant payment origination supporting FedNow and RTP payment rails for real-time settlement.
  name: US Bank Instant Payments API
  slug: us-bank-instant-payments
- description: The Bank Holidays API provides information about U.S. Bank processing holidays and Federal Reserve banking holidays, useful for payment scheduling and clearing house availability calculations.
  name: US Bank Holidays API
  slug: us-bank-bank-holidays
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Accounts API from US Bancorp — 1 operation(s) for accounts.
  name: US Bancorp Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List a customer's deposit accounts
    question: Which deposit accounts does a customer have access to?
  phrasing_ops: 1
  slug: us-bancorp-accounts-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Balances API from US Bancorp — 2 operation(s) for balances.
  name: US Bancorp Balances API
  phrasing_intents:
  - id: getCurrentDayBalances
    intent: Get today's account balances
    question: What is the available balance in my accounts today?
  - id: getPreviousDayBalances
    intent: Get yesterday's account balances
    question: What were my account balances yesterday?
  phrasing_ops: 2
  slug: us-bancorp-balances-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Credit Transfers API from US Bancorp — 2 operation(s) for credit transfers.
  name: US Bancorp Credit Transfers API
  phrasing_intents:
  - id: initiateRTPCreditTransfer
    intent: Send a real-time RTP credit transfer
    question: How do I send a real-time payment to a recipient's account?
  - id: getRTPCreditTransferStatus
    intent: Check a real-time credit transfer
    question: Has my RTP credit transfer been settled?
  phrasing_ops: 2
  slug: us-bancorp-credit-transfers-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Exception History API from US Bancorp — 1 operation(s) for exception history.
  name: US Bancorp Exception History API
  phrasing_intents:
  - id: getExceptionHistory
    intent: Get Positive Pay exception history
    question: What Positive Pay exceptions were processed for an account last month?
  phrasing_ops: 1
  slug: us-bancorp-exception-history-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Exceptions API from US Bancorp — 2 operation(s) for exceptions.
  name: US Bancorp Exceptions API
  phrasing_intents:
  - id: getPositivePayExceptions
    intent: List Positive Pay exceptions
    question: Which checks are exceptions on my account today?
  - id: submitExceptionDecision
    intent: Pay or return a Positive Pay exception
    question: How do I decide to pay a check that's an exception?
  phrasing_ops: 2
  slug: us-bancorp-exceptions-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Push to Card Payments API from US Bancorp — 2 operation(s) for push to card payments.
  name: US Bancorp Push to Card Payments API
  phrasing_intents:
  - id: initiatePushToCardPayment
    intent: Send a push-to-card payment
    question: How do I send a customer a payout straight to their debit card?
  - id: getPushToCardPaymentStatus
    intent: Check a push-to-card payment
    question: Has the push-to-card payment I sent been credited to the recipient's card?
  phrasing_ops: 2
  slug: us-bancorp-push-to-card-payments-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Request for Payment API from US Bancorp — 2 operation(s) for request for payment.
  name: US Bancorp Request for Payment API
  phrasing_intents:
  - id: initiateRTPRequestForPayment
    intent: Request a payment over RTP
    question: How do I ask a customer to pay me over real-time payments?
  - id: getRTPRequestForPaymentStatus
    intent: Check an RTP request for payment status
    question: Has the customer paid the real-time payment request?
  phrasing_ops: 2
  slug: us-bancorp-request-for-payment-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The RTP Eligibility API from US Bancorp — 1 operation(s) for rtp eligibility.
  name: US Bancorp RTP Eligibility API
  phrasing_intents:
  - id: getRTPEligibility
    intent: Check if a bank is RTP eligible
    question: Is the bank I'm sending to part of the RTP Network?
  phrasing_ops: 1
  slug: us-bancorp-rtp-eligibility-api
- baseURL: https://api.usbank.com
  baseurl_source: declared
  description: The Transactions API from US Bancorp — 2 operation(s) for transactions.
  name: US Bancorp Transactions API
  phrasing_intents:
  - id: getCurrentDayTransactions
    intent: Get today's transactions for an account
    question: What transactions posted to an account today?
  - id: getAccountTransactions
    intent: Get an account's transactions for a date range
    question: Can I pull an account's transaction history for a past date range?
  phrasing_ops: 2
  slug: us-bancorp-transactions-api
artifact_total: 46
collections:
- collection_type: open
  name: US Bank Corporate Account Information Accounts API
  slug: open-us-bancorp-accounts-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts Balances API
  slug: open-us-bancorp-balances-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts Credit Transfers API
  slug: open-us-bancorp-credit-transfers-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts Exception History API
  slug: open-us-bancorp-exception-history-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts Exceptions API
  slug: open-us-bancorp-exceptions-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts Push to Card Payments API
  slug: open-us-bancorp-push-to-card-payments-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts Request for Payment API
  slug: open-us-bancorp-request-for-payment-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts RTP Eligibility API
  slug: open-us-bancorp-rtp-eligibility-api
- collection_type: open
  name: US Bank Corporate Account Information Accounts Transactions API
  slug: open-us-bancorp-transactions-api
- collection_type: open
  name: US Bank Corporate Account Information API
  slug: open-us-bank-corporate-account-information
- collection_type: open
  name: US Bank Positive Pay API
  slug: open-us-bank-positive-pay
- collection_type: open
  name: US Bank Push to Card API
  slug: open-us-bank-push-to-card
- collection_type: open
  name: US Bank RTP Real-Time Payments API
  slug: open-us-bank-rtp
common:
- group: commercial
  href: https://artifacts.apis.io/us-bancorp/plans/us-bancorp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-bancorp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-bancorp/rate-limits/us-bancorp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-bancorp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-bancorp/finops/us-bancorp-finops.yml
  title: ''
  type: FinOps
  url: finops/us-bancorp-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.usbank.com/
- group: other
  href: https://artifacts.apis.io/us-bancorp/capabilities/us-bancorp-capability-edges.yml
  title: US Bancorp Business Capability Map
  type: CapabilityMap
  url: capabilities/us-bancorp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/us-bancorp/agentic-access/us-bancorp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-bancorp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-bancorp/security/us-bancorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-bancorp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/us-bancorp/authentication/us-bancorp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/us-bancorp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/us-bancorp/scopes/us-bancorp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/us-bancorp-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usbank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-bank
created: '2024-11-21'
description: U.S. Bancorp is the parent company of U.S. Bank National Association, one of the largest commercial banks in the United States. U.S. Bank provides a developer portal at developer.usbank.com offering APIs for corporate banking, payments, and treasury management including RTP, ACH, Positive Pay, corporate account information, data toolbox, fleet management (Voyager), freight payment, and push-to-card capabilities. Authentication uses OAuth MFA with SinglePoint credentials.
examples:
- key_count: 2
  name: Us Bank Corporate Account Information Get Current Day Balances Example
  slug: us-bank-corporate-account-information-get-current-day-balances-example
- key_count: 2
  name: Us Bank Rtp Initiate Credit Transfer Example
  slug: us-bank-rtp-initiate-credit-transfer-example
features:
- 'U.S. Bancorp: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- U.S. Bank APIs are sold to commercial treasury and embedded payment customers via account managers.
finops:
- has_sources: true
  method: generated
  name: US Bancorp Finops
  primary_unit: ''
  service_category: Banking
  slug: us-bancorp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-bancorp.png
json_schemas:
- name: US Bank Deposit Account
  property_count: 5
  slug: us-bank-account
- name: US Bank Account Transaction
  property_count: 10
  slug: us-bank-transaction
json_structures:
- name: Us Bank Transaction Structure
  property_count: 0
  slug: us-bank-transaction-structure
jsonld:
- class_count: 30
  name: Us Bancorp Context
  property_count: 5
  slug: us-bancorp-context
layout: provider
modified: '2026-05-19'
name: US Bancorp
nav: Providers
network: true
overview: 'US Bancorp publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Balances API, Credit Transfers API, and 12 more. Tagged areas include Banking, Finance, Fortune 500, Corporate Banking, and Payments.


  The US Bancorp catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  US Bancorp''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: US Bancorp Plans Pricing
  plan_count: 1
  slug: us-bancorp-plans-pricing
press:
- date: ''
  title: U.S. Bank Expands Collaboration with AWS to Accelerate ...
  url: https://press.aboutamazon.com/aws/2026/5/u-s-bank-expands-collaboration-with-aws-to-accelerate-progressive-technology-transformation-and-ai-driven-customer-experience-innovation
- date: ''
  title: 'US Bancorp''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/us-bancorp-ai-strategy-analysis-of-dominance-in-banking-financial-services-ai/
- date: ''
  title: U.S. Bancorp Announces Leadership Changes in Its ...
  url: https://finance.yahoo.com/news/u-bancorp-announces-leadership-changes-200000201.html
- date: ''
  title: U.S. Bank Partners With Microsoft to Accelerate the Future of ...
  url: https://ir.usbank.com/news-events/news/news-details/2022/U.S.-Bank-Partners-With-Microsoft-to-Accelerate-the-Future-of-Banking-With-Cloud-Computing-02-22-2022/default.aspx
- date: ''
  title: U.S. Bancorp Annual Report 2025
  url: https://s203.q4cdn.com/711684571/files/doc_financials/2025/ar/2025-Annual-Report_ADA_F.pdf
random_paper: 18
rate_limits:
- limit_count: 1
  name: US Bancorp Rate Limits
  slug: us-bancorp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Bancorp — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-bancorp-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: US Bancorp — us bank rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: us-bank-rules
scopes:
- name: US Bancorp Scopes
  scope_count: 6
  slug: us-bancorp-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 20.4
      score: 18.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.82
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.5
    catalog_earned_first_party: 0.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 67.2
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/us-bancorp/us-bancorp-2026-06-20T200603.png
security:
- kind: authentication
  name: US Bancorp Authentication
  slug: us-bancorp-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: US Bancorp Domain Security
  slug: us-bancorp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: us-bancorp
tags:
- Banking
- Finance
- Fortune 500
- Corporate Banking
- Payments
- Open Banking
- Treasury Management
- Consumer Banking
website: https://www.usbank.com/
---
