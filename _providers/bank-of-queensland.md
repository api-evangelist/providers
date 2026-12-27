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
  - rate-limits
  - security
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bank of Queensland Agentic Access
  operation_count: 19
  slug: bank-of-queensland-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Balance endpoints
  name: Bank of Queensland Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for many accounts
    question: How do I get the balances of all my accounts in one call?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: How do I fetch balances for a specific set of account IDs?
  - id: getBankingBalance
    intent: Get one account's balance
    question: What is the current balance of a single bank account?
  phrasing_ops: 3
  slug: bank-of-queensland-banking-account-balances-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Direct Debit endpoints
  name: Bank of Queensland Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for one account
    question: Which direct debit authorisations are set up on a single bank account?
  - id: listDirectDebitsBulk
    intent: List direct debits across several accounts
    question: What direct debit authorisations exist across all my accounts?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debits for a list of accounts
    question: Can I fetch direct debit authorisations for a specific set of accounts in one request?
  phrasing_ops: 3
  slug: bank-of-queensland-banking-account-direct-debits-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Scheduled Payment endpoints
  name: Bank of Queensland Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List scheduled payments for an account
    question: Which payments are scheduled to leave my account?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across accounts
    question: What payments are scheduled across all my accounts?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I get scheduled payments for a specific set of accounts?
  - id: listInstalmentPlans
    intent: List instalment plans for an account
    question: What instalment plans does my account have?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across accounts
    question: What instalment plans exist across all my accounts?
  phrasing_ops: 5
  slug: bank-of-queensland-banking-account-scheduled-payments-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Transaction endpoints
  name: Bank of Queensland Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions for an account
    question: How do I pull all transactions for a bank account?
  - id: getBankingTransactionDetail
    intent: Get a transaction's details
    question: How do I see the full details of one transaction?
  phrasing_ops: 2
  slug: bank-of-queensland-banking-account-transactions-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account endpoints
  name: Bank of Queensland Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer have?
  - id: getBankingAccountDetail
    intent: Get a single bank account's details
    question: What are the details of one specific bank account?
  phrasing_ops: 2
  slug: bank-of-queensland-banking-accounts-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Payee endpoints
  name: Bank of Queensland Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List registered payees
    question: Which payees have I registered for future payments?
  - id: getBankingPayeeDetail
    intent: Get a payee's details
    question: What are the details of one payee I've registered?
  phrasing_ops: 2
  slug: bank-of-queensland-banking-payees-api
- baseURL: https://api.cds.boq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: Bank of Queensland Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List bank products openly offered to the market
    question: Which bank accounts and cards are currently on offer?
  - id: getBankingProductDetail
    intent: Get details of one bank product
    question: What are the features and fees of a specific bank product?
  phrasing_ops: 2
  slug: bank-of-queensland-banking-products-api
artifact_total: 37
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-bank-of-queensland-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-bank-of-queensland-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-bank-of-queensland-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-bank-of-queensland-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-bank-of-queensland-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-bank-of-queensland-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-bank-of-queensland-banking-products-api
common:
- group: operate
  href: https://artifacts.apis.io/bank-of-queensland/rate-limits/bank-of-queensland-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bank-of-queensland-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/rules/bank-of-queensland-rules.yml
  title: ''
  type: Spectral
  url: rules/bank-of-queensland-rules.yml
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/json-ld/bank-of-queensland-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bank-of-queensland-context.jsonld
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/vocabulary/bank-of-queensland-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bank-of-queensland-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: other
  href: https://artifacts.apis.io/bank-of-queensland/overlays/bank-of-queensland-banking-account-balances-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-queensland-banking-account-balances-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bank-of-queensland/hosts/bank-of-queensland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bank-of-queensland-hosts.yml
- group: build
  href: https://artifacts.apis.io/bank-of-queensland/integrations/bank-of-queensland-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bank-of-queensland-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bank-of-queensland/vendors/bank-of-queensland-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bank-of-queensland-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://internetbanking.boq.com.au/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.boq.com.au/personal/help-and-support/business/getting-started-business
- group: company
  title: ''
  type: Blog
  url: https://www.boq.com.au/blog/
- group: other
  href: https://artifacts.apis.io/bank-of-queensland/capabilities/bank-of-queensland-capability-edges.yml
  title: Bank of Queensland Business Capability Map
  type: CapabilityMap
  url: capabilities/bank-of-queensland-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-queensland/agentic-access/bank-of-queensland-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-of-queensland-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-queensland/scopes/bank-of-queensland-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bank-of-queensland-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-queensland/security/bank-of-queensland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-queensland-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-queensland/authentication/bank-of-queensland-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-of-queensland-authentication.yml
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/conventions/bank-of-queensland-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bank-of-queensland-conventions.yml
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/errors/bank-of-queensland-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bank-of-queensland-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/conformance/bank-of-queensland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-of-queensland-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-queensland/conformance/bank-of-queensland-conformance.yml
  title: ''
  type: Compliance
  url: conformance/bank-of-queensland-conformance.yml
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/lifecycle/bank-of-queensland-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bank-of-queensland-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bank-of-queensland/data-model/bank-of-queensland-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bank-of-queensland-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-queensland/mcp/bank-of-queensland-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bank-of-queensland-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-queensland/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.boq.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.boq.com.au/personal/help-and-support/forms-and-important-information/open-banking
- group: operate
  title: ''
  type: Support
  url: https://www.boq.com.au/personal/help-and-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boq.com.au/personal/help-and-support/forms-and-important-information/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boq.com.au/personal/help-and-support/forms-and-important-information/terms-and-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bank-of-queensland
- group: other
  href: https://artifacts.apis.io/bank-of-queensland/privacy/bank-of-queensland-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bank-of-queensland-privacy-policy.yml
created: '2026-07-20'
description: Bank of Queensland Limited (ASX code BOQ) is one of Australia's oldest banks, founded in Brisbane in 1874, and today an APRA-regulated authorised deposit-taking institution (ADI) and ASX-listed regional retail and commercial bank - a publicly listed company, not a customer-owned mutual. Its banking group includes the ME Bank, Virgin Money Australia and BOQ Specialist brands. As an accredited Consumer Data Right (CDR) data holder, BOQ exposes a public, unauthenticated Product Reference Data (PRD) API that conforms to the Australian Consumer Data Standards, while consumer data sharing runs through the regulated CDR / Accredited Data Recipient (ADR) model with OAuth2 / OIDC (FAPI) authorization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-of-queensland.png
json_schemas:
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: bank-of-queensland-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: bank-of-queensland-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: bank-of-queensland-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: bank-of-queensland-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: bank-of-queensland-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: bank-of-queensland-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: bank-of-queensland-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: bank-of-queensland-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: bank-of-queensland-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: bank-of-queensland-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: bank-of-queensland-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: bank-of-queensland-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: bank-of-queensland-response-banking-transaction-list-v2
jsonld:
- class_count: 95
  name: Bank Of Queensland Context
  property_count: 280
  slug: bank-of-queensland-context
layout: provider
modified: '2026-10-20'
name: Bank of Queensland
nav: Providers
network: true
overview: 'Bank of Queensland publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Bank of Queensland catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bank of Queensland''s developer surface includes getting-started guide, engineering blog, authentication, documentation, support, and 27 more developer resources.'
plans:
- name: Bank of Queensland Plans Pricing
  plan_count: 0
  slug: bank-of-queensland-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: Bank of Queensland Rate Limits
  slug: bank-of-queensland-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Bank of Queensland API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: bank-of-queensland-rules
scopes:
- name: Bank of Queensland Scopes
  scope_count: 9
  slug: bank-of-queensland-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 20.4
      score: 38.8
      weight: 0.15
    base: 48.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.5
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 64.3
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bank-of-queensland/bank-of-queensland-2026-07-21T114702.png
security:
- kind: authentication
  name: Bank of Queensland Authentication
  slug: bank-of-queensland-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: Bank of Queensland Domain Security
  slug: bank-of-queensland-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
skill_count: 2
skills:
- name: bank-of-queensland-cdr-account-data
  slug: bank-of-queensland-cdr-account-data
  url: https://artifacts.apis.io/bank-of-queensland/skills/bank-of-queensland-cdr-account-data.md
- name: bank-of-queensland-product-reference
  slug: bank-of-queensland-product-reference
  url: https://artifacts.apis.io/bank-of-queensland/skills/bank-of-queensland-product-reference.md
slug: bank-of-queensland
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
website: https://www.boq.com.au/
---
