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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Australia and New Zealand Banking Group (ANZ) Agentic Access
  operation_count: 19
  slug: anz-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: ANZ's first-party Payments API suite on the ANZ Developer Portal, letting business and institutional customers automate and optimise payment workflows across domestic payment rails (NPP / direct entry
  name: Australia and New Zealand Banking Group (ANZ) Payments API
  slug: anz-payments-api
- description: ANZ's first-party PayTo API (also available as a file channel) for real-time account-to-account payments and PayTo mandate management over the New Payments Platform (NPP). Documented on the ANZ Develo
  name: Australia and New Zealand Banking Group (ANZ) PayTo API
  slug: anz-payto-api
- description: ANZ's first-party PayID Check API to verify that a PayID is registered before initiating a payment or collection, streamlining NPP payment and collection workflows. Documented on the ANZ Developer Por
  name: Australia and New Zealand Banking Group (ANZ) PayID Check API
  slug: anz-payid-check-api
- description: 'ANZ''s first-party Confirmation of Payee API matches a recipient''s account name against their BSB and account number to reduce mistaken and mistakenly-directed payments and help prevent scams before a '
  name: Australia and New Zealand Banking Group (ANZ) Confirmation of Payee API
  slug: anz-confirmation-of-payee-api
- description: ANZ's first-party Account Statements API provides real-time and end-of-day account statements so business and institutional customers can monitor transactions and support reconciliation. Documented on
  name: Australia and New Zealand Banking Group (ANZ) Account Statements API
  slug: anz-account-statements-api
- description: ANZ's first-party Real-Time Notification API delivers instant alerts for transaction and account events so business customers can enhance real-time reconciliation. Documented on the ANZ Developer Port
  name: Australia and New Zealand Banking Group (ANZ) Real-Time Notification API
  slug: anz-real-time-notification-api
- description: ANZ's first-party FX (Foreign Exchange) API to automate currency management and optimise foreign-exchange operations for business and institutional customers. Documented on the ANZ Developer Portal; a
  name: Australia and New Zealand Banking Group (ANZ) FX API
  slug: anz-fx-api
- description: ANZ's first-party ACMC (Accounts & Cash Management) API suite supports client-monies and cash-management use cases for institutional customers, enhancing financial management across accounts. Document
  name: Australia and New Zealand Banking Group (ANZ) ACMC (Accounts & Cash Management) API
  slug: anz-acmc-api
- description: ANZ's first-party NPP Agency API set (Agency Core, Agency PayTo Payer, Agency PayTo Biller, and Agency Confirmation of Payee) provides core payment and account-management capabilities for New Payments
  name: Australia and New Zealand Banking Group (ANZ) NPP Agency API
  slug: anz-npp-agency-api
- baseURL: https://api.anz/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Australia and New Zealand Banking Group (ANZ) Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for many accounts
    question: How do I get the balances for all my accounts in one call?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: How do I fetch balances for a specific set of accounts?
  - id: getBankingBalance
    intent: Get one account's balance
    question: What is the current balance of a single account?
  phrasing_ops: 3
  slug: anz-banking-account-balances-api
- baseURL: https://api.anz/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Australia and New Zealand Banking Group (ANZ) Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for one account
    question: Which direct debit authorisations are set up on a single bank account?
  - id: listDirectDebitsBulk
    intent: List direct debit authorisations across accounts
    question: Which direct debit authorisations exist across all my accounts?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debit authorisations for selected accounts
    question: Can I look up direct debit authorisations for a specific list of accounts at once?
  phrasing_ops: 3
  slug: anz-banking-account-direct-debits-api
- baseURL: https://api.anz/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Australia and New Zealand Banking Group (ANZ) Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List an account's scheduled payments
    question: Which outgoing payments are scheduled for my bank account?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across several accounts
    question: Which accounts have scheduled payments across my whole bank?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I fetch scheduled payments for a specific set of accounts in one request?
  - id: listInstalmentPlans
    intent: List instalment plans for one account
    question: What instalment plans are set up on a single account?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across several accounts
    question: Which accounts have instalment plans across my whole bank?
  phrasing_ops: 5
  slug: anz-banking-account-scheduled-payments-api
- baseURL: https://api.anz/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Australia and New Zealand Banking Group (ANZ) Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions on a bank account
    question: How do I pull all transactions on a customer's bank account?
  - id: getBankingTransactionDetail
    intent: Get a single transaction's details
    question: How do I see the full details of one transaction on a bank account?
  phrasing_ops: 2
  slug: anz-banking-account-transactions-api
- baseURL: https://api.anz/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Australia and New Zealand Banking Group (ANZ) Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which of my bank accounts are open?
  - id: getBankingAccountDetail
    intent: Get a bank account's details
    question: What are the details of one specific bank account?
  phrasing_ops: 2
  slug: anz-banking-accounts-api
- baseURL: https://api.anz/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Australia and New Zealand Banking Group (ANZ) Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List a customer's payees
    question: Which payees have I registered for future payments?
  - id: getBankingPayeeDetail
    intent: Get a payee's details
    question: What details are stored for one of my payees?
  phrasing_ops: 2
  slug: anz-banking-payees-api
- baseURL: https://api.anz/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Australia and New Zealand Banking Group (ANZ) Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List products openly offered to the market
    question: What savings and transaction accounts are currently on offer?
  - id: getBankingProductDetail
    intent: Get details of one openly offered product
    question: What features does a specific product on offer have?
  phrasing_ops: 2
  slug: anz-banking-products-api
artifact_total: 44
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-anz-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-anz-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-anz-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-anz-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-anz-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-anz-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-anz-banking-products-api
common:
- group: design
  href: https://artifacts.apis.io/anz/rules/anz-rules.yml
  title: ''
  type: Spectral
  url: rules/anz-rules.yml
- group: design
  href: https://artifacts.apis.io/anz/json-ld/anz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anz-context.jsonld
- group: design
  href: https://artifacts.apis.io/anz/vocabulary/anz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anz-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/anz/hosts/anz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anz-hosts.yml
- group: build
  href: https://artifacts.apis.io/anz/integrations/anz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anz/vendors/anz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anz-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.anz.com.au/newsroom/home/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.online.anz.com/hc/en-au/categories/360002456073-Getting-Started
- group: other
  href: https://artifacts.apis.io/anz/capabilities/anz-capability-edges.yml
  title: Australia and New Zealand Banking Group (ANZ) Business Capability Map
  type: CapabilityMap
  url: capabilities/anz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anz/agentic-access/anz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anz/security/anz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anz/authentication/anz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anz/scopes/anz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anz-scopes.yml
- group: design
  href: https://artifacts.apis.io/anz/conventions/anz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anz-conventions.yml
- group: design
  href: https://artifacts.apis.io/anz/errors/anz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anz/lifecycle/anz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anz-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.anz/cds-au/v1/discovery/status
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/anz/conformance/anz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anz-conformance.yml
- group: design
  href: https://artifacts.apis.io/anz/data-model/anz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anz-data-model.yml
- group: agent
  href: https://artifacts.apis.io/anz/mcp/anz-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/anz-mcp.yml
- group: other
  href: https://artifacts.apis.io/anz/overlays/anz-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anz-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/anz/skills/anz-product-reference-data.md
  title: ''
  type: AgentSkill
  url: skills/anz-product-reference-data.md
- group: auth
  href: https://artifacts.apis.io/anz/security/anz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anz-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/anz-vdp
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: operate
  title: ''
  type: Support
  url: https://www.anz.com.au/security/
- group: company
  title: ''
  type: Website
  url: https://www.anz.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.online.anz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.anz.com.au/support/legal/anz-apis/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ANZ-Bank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anz
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anz.com.au/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anz.com.au/support/help/website-terms-use/
- group: commercial
  href: https://artifacts.apis.io/anz/terms/anz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anz/privacy/anz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anz/eligibility/anz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anz-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anz/data-license/anz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anz-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: ANZ developer portal requires partner login and no public OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://developer.online.anz.com/
  reason: auth-required
  state: gated
created: '2026-07-20'
description: Australia and New Zealand Banking Group Limited (ANZ) is one of Australia's "Big Four" banks, a publicly listed company (ASX and NZX code ANZ) headquartered in Melbourne that provides retail, commercial, and institutional banking across Australia, New Zealand, and internationally. ANZ is not a mutual or customer-owned institution; it is a shareholder-owned Authorised Deposit-taking Institution (ADI) regulated by APRA. As a designated data holder under Australia's Consumer Data Right (CDR / Open Banking), ANZ exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body (DSB) Consumer Data Standards, and operates a separate CDR brand endpoint for ANZ Plus. Consumer data sharing beyond product reference data is gated behind the CDR accredited-data-recipient (ADR) model using OAuth2 / OpenID Connect FAPI security profiles.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anz.png
json_schemas:
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: anz-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: anz-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: anz-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: anz-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: anz-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: anz-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: anz-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: anz-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: anz-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: anz-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: anz-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: anz-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: anz-response-banking-transaction-list-v2
jsonld:
- class_count: 95
  name: Anz Context
  property_count: 280
  slug: anz-context
layout: provider
modified: '2026-07-21'
name: Australia and New Zealand Banking Group (ANZ)
nav: Providers
network: true
overview: 'Australia and New Zealand Banking Group (ANZ) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 13 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Australia and New Zealand Banking Group (ANZ) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Australia and New Zealand Banking Group (ANZ)''s developer surface includes getting-started guide, authentication, API reference, support, documentation, and 33 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Australia and New Zealand Banking Group (ANZ) API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: anz-rules
scopes:
- name: Australia and New Zealand Banking Group (ANZ) Scopes
  scope_count: 5
  slug: anz-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.42
      facet: regulatory
      mean: 20.4
      score: 43.2
      weight: 0.15
    base: 54.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.49
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 43.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/anz/anz-2026-07-21T114652.png
security:
- kind: authentication
  name: Australia and New Zealand Banking Group (ANZ) Authentication
  slug: anz-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Australia and New Zealand Banking Group (ANZ) Domain Security
  slug: anz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Australia and New Zealand Banking Group (ANZ) Vulnerability Disclosure
  slug: anz-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
skill_count: 1
skills:
- name: list-anz-banking-products-cdr-product-reference-data
  slug: anz-product-reference-data
  url: https://artifacts.apis.io/anz/skills/anz-product-reference-data.md
slug: anz
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
website: https://www.anz.com.au/
---
