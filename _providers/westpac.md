---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    openapi_examples: verified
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
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Westpac Agentic Access
  operation_count: 19
  slug: westpac-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: First-party Westpac payment API (beyond CDR). PayWay is Westpac's merchant payment platform; its public REST API v1 processes real-time credit-card and bank-account payments, refunds, pre-authorisatio
  name: Westpac PayWay REST API
  slug: westpac-payway-rest-api
- description: First-party Westpac payment API (beyond CDR). QuickStream is Westpac's online payment gateway; its public REST API v1 exposes Transactions, Customers, Accounts, Credit Cards, Recurring Payments, PayID
  name: Westpac QuickStream REST API
  slug: westpac-quickstream-rest-api
- baseURL: https://digital-api.westpac.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Westpac Banking Corporation Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for several accounts at once
    question: How do I get the current balances for all my accounts in one call?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: How do I fetch balances for a specific set of account IDs?
  - id: getBankingBalance
    intent: Get the balance of one account
    question: What is the current balance of a single account?
  phrasing_ops: 3
  slug: westpac-banking-account-balances-api
- baseURL: https://digital-api.westpac.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Westpac Banking Corporation Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for one account
    question: Which direct debit authorisations are set up on a single bank account?
  - id: listDirectDebitsBulk
    intent: List direct debit authorisations across accounts
    question: Which direct debit authorisations exist across all my accounts?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debit authorisations for a list of accounts
    question: Can I fetch direct debit authorisations for several specific accounts at once?
  phrasing_ops: 3
  slug: westpac-banking-account-direct-debits-api
- baseURL: https://digital-api.westpac.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Westpac Banking Corporation Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List scheduled payments on an account
    question: What scheduled payments are set up on one of my accounts?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across several accounts
    question: Which accounts are paying out scheduled payments across my whole bank?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I get scheduled payments for a specific set of accounts in one request?
  - id: listInstalmentPlans
    intent: List instalment plans on an account
    question: What instalment plans are set up on one account?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across several accounts
    question: Which accounts have instalment plans across my bank?
  phrasing_ops: 5
  slug: westpac-banking-account-scheduled-payments-api
- baseURL: https://digital-api.westpac.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Westpac Banking Corporation Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions for a bank account
    question: How do I pull all transactions from a customer's bank account?
  - id: getBankingTransactionDetail
    intent: Get a transaction's details
    question: How do I see the full details of one transaction?
  phrasing_ops: 2
  slug: westpac-banking-account-transactions-api
- baseURL: https://digital-api.westpac.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account endpoints
  name: Westpac Banking Corporation Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer hold?
  - id: getBankingAccountDetail
    intent: Get a bank account's details
    question: What are the details of one bank account?
  phrasing_ops: 2
  slug: westpac-banking-accounts-api
- baseURL: https://digital-api.westpac.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Westpac Banking Corporation Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List registered payees
    question: Which payees have I registered for future payments?
  - id: getBankingPayeeDetail
    intent: Get a payee's details
    question: What details are stored for one of my payees?
  phrasing_ops: 2
  slug: westpac-banking-payees-api
- baseURL: https://digital-api.westpac.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: Westpac Banking Corporation Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List products openly offered to the market
    question: Which bank accounts and cards are currently on offer?
  - id: getBankingProductDetail
    intent: Get details of one product
    question: What are the features and fees of a specific product?
  phrasing_ops: 2
  slug: westpac-banking-products-api
artifact_total: 41
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-westpac-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-westpac-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-westpac-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-westpac-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-westpac-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-westpac-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-westpac-banking-products-api
common:
- group: agent
  href: https://artifacts.apis.io/westpac/agentic-access/westpac-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/westpac-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/westpac/rate-limits/westpac-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/westpac-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/westpac/rules/westpac-rules.yml
  title: ''
  type: Spectral
  url: rules/westpac-rules.yml
- group: design
  href: https://artifacts.apis.io/westpac/json-ld/westpac-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/westpac-context.jsonld
- group: design
  href: https://artifacts.apis.io/westpac/vocabulary/westpac-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/westpac-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/westpac/conventions/westpac-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/westpac-conventions.yml
- group: auth
  href: https://artifacts.apis.io/westpac/scopes/westpac-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/westpac-scopes.yml
- group: operate
  href: https://artifacts.apis.io/westpac/lifecycle/westpac-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/westpac-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://qvalent.statuspage.io/
- group: design
  href: https://artifacts.apis.io/westpac/errors/westpac-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/westpac-error-codes.yml
- group: other
  href: https://artifacts.apis.io/westpac/overlays/westpac-banking-account-balances-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/westpac-banking-account-balances-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/westpac/hosts/westpac-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westpac-hosts.yml
- group: build
  href: https://artifacts.apis.io/westpac/integrations/westpac-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/westpac-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/westpac/vendors/westpac-vendors.yml
  title: ''
  type: Vendors
  url: vendors/westpac-vendors.yml
- group: build
  href: https://artifacts.apis.io/westpac/packages/westpac-packages.yml
  title: ''
  type: SDKs
  url: packages/westpac-packages.yml
- group: build
  href: https://artifacts.apis.io/westpac/packages/westpac-packages.yml
  title: ''
  type: Packages
  url: packages/westpac-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.westpac.com.au/news/
- group: other
  href: https://artifacts.apis.io/westpac/capabilities/westpac-capability-edges.yml
  title: Westpac Banking Corporation Business Capability Map
  type: CapabilityMap
  url: capabilities/westpac-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/westpac/security/westpac-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/westpac-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/westpac/security/westpac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westpac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westpac.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.westpac.com.au/about-westpac/innovation/open-banking/
- group: docs
  title: ''
  type: Documentation
  url: https://www.westpac.com.au/about-westpac/innovation/open-banking/product-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/westpac
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/westpac
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westpac.com.au/privacy/privacy-statement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westpac.com.au/terms-and-conditions/
- group: other
  title: ''
  type: X-CDRPolicy
  url: https://www.westpac.com.au/content/dam/public/wbc/documents/pdf/aw/WBC_CDR_Policy.pdf
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.westpac.com.au/help/
- group: operate
  title: ''
  type: Support
  url: https://www.westpac.com.au/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://www.westpac.com.au/security/how-to-report/responsible-disclosure.html
- group: auth
  href: https://artifacts.apis.io/westpac/authentication/westpac-authentication.yml
  title: ''
  type: Authentication
  url: authentication/westpac-authentication.yml
- group: design
  href: https://artifacts.apis.io/westpac/conventions/westpac-conventions.yml
  title: ''
  type: Conventions
  url: conventions/westpac-conventions.yml
- group: design
  href: https://artifacts.apis.io/westpac/errors/westpac-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/westpac-problem-types.yml
- group: design
  href: https://artifacts.apis.io/westpac/lifecycle/westpac-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/westpac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/westpac/conformance/westpac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/westpac-conformance.yml
- group: design
  href: https://artifacts.apis.io/westpac/data-model/westpac-data-model.yml
  title: ''
  type: DataModel
  url: data-model/westpac-data-model.yml
- group: agent
  href: https://artifacts.apis.io/westpac/mcp/westpac-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/westpac-mcp.yml
- group: agent
  href: https://artifacts.apis.io/westpac/skills/westpac-browse-products.md
  title: ''
  type: AgentSkill
  url: skills/westpac-browse-products.md
- group: agent
  href: https://artifacts.apis.io/westpac/llms/westpac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westpac-llms.txt
- group: operate
  href: https://artifacts.apis.io/westpac/changelog/westpac-quickstream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/westpac-quickstream-changelog.yml
- group: start
  href: https://artifacts.apis.io/westpac/sandbox/westpac-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/westpac-sandbox.yml
- group: design
  href: https://artifacts.apis.io/westpac/components/westpac-components.yml
  title: ''
  type: Components
  url: components/westpac-components.yml
- group: build
  href: https://artifacts.apis.io/westpac/errors/westpac-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/westpac-decline-codes.yml
- group: auth
  title: ''
  type: Compliance
  url: https://quickstream.westpac.com.au/docs/general/pci-compliance/
- group: start
  title: ''
  type: GettingStarted
  url: https://quickstream.westpac.com.au/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://quickstream.westpac.com.au/docs/quickstreamapi/v1/
- group: commercial
  href: https://artifacts.apis.io/westpac/terms/westpac-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/westpac-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/westpac/privacy/westpac-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/westpac-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/westpac/compliance/westpac-compliance.yml
  title: ''
  type: Attestations
  url: compliance/westpac-compliance.yml
- group: other
  href: https://artifacts.apis.io/westpac/eligibility/westpac-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/westpac-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/westpac/data-license/westpac-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/westpac-data-license.yml
created: '2026-07-20'
description: Westpac Banking Corporation is Australia's oldest bank and company, founded in 1817 as the Bank of New South Wales, and is one of the country's "Big Four" banks. Headquartered in Sydney, it is a publicly listed company on the Australian Securities Exchange (ASX:WBC), not a customer-owned mutual, and operates a multi-brand group that includes St.George, BankSA, Bank of Melbourne, and RAMS. As an authorised deposit-taking institution (ADI) regulated by APRA, Westpac is a designated data holder under Australia's Consumer Data Right (CDR / Open Banking) regime and exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards. Consumer and account data sharing beyond product reference data is available only to accredited data recipients through the CDR's authenticated, consent-driven channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/westpac.png
json_schemas:
- name: ResponseBankingAccountByIdV5
  property_count: 3
  slug: westpac-response-banking-account-by-id-v5
- name: ResponseBankingAccountListV3
  property_count: 3
  slug: westpac-response-banking-account-list-v3
- name: ResponseBankingAccountsBalanceById
  property_count: 3
  slug: westpac-response-banking-accounts-balance-by-id
- name: ResponseBankingAccountsBalanceList
  property_count: 3
  slug: westpac-response-banking-accounts-balance-list
- name: ResponseBankingDirectDebitAuthorisationList
  property_count: 3
  slug: westpac-response-banking-direct-debit-authorisation-list
- name: ResponseBankingInstalmentPlanList
  property_count: 3
  slug: westpac-response-banking-instalment-plan-list
- name: ResponseBankingPayeeByIdV2
  property_count: 3
  slug: westpac-response-banking-payee-by-id-v2
- name: ResponseBankingPayeeListV2
  property_count: 3
  slug: westpac-response-banking-payee-list-v2
- name: ResponseBankingProductByIdV7
  property_count: 3
  slug: westpac-response-banking-product-by-id-v7
- name: ResponseBankingProductListV4
  property_count: 3
  slug: westpac-response-banking-product-list-v4
- name: ResponseBankingScheduledPaymentsListV2
  property_count: 3
  slug: westpac-response-banking-scheduled-payments-list-v2
- name: ResponseBankingTransactionByIdV3
  property_count: 3
  slug: westpac-response-banking-transaction-by-id-v3
- name: ResponseBankingTransactionListV2
  property_count: 3
  slug: westpac-response-banking-transaction-list-v2
jsonld:
- class_count: 95
  name: Westpac Context
  property_count: 280
  slug: westpac-context
layout: provider
modified: '2026-10-20'
name: Westpac
nav: Providers
network: true
overview: 'Westpac publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including QuickStream REST API, Banking Corporation Banking Account Balances API, Banking Corporation Banking Account Direct Debits API, and 6 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Westpac catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Westpac''s developer surface includes engineering blog, documentation, support, authentication, changelog, sandbox, getting-started guide, and 45 more developer resources.'
plans:
- name: Westpac Plans Pricing
  plan_count: 0
  slug: westpac-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Westpac Rate Limits
  slug: westpac-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Westpac API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: westpac-rules
scopes:
- name: Westpac Scopes
  scope_count: 5
  slug: westpac-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.34
      facet: regulatory
      mean: 20.4
      score: 49.3
      weight: 0.15
    base: 61.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.1
  coverage:
    artifact_dirs: 43
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 49.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/westpac/westpac-2026-07-21T114757.png
security:
- kind: authentication
  name: Westpac Authentication
  slug: westpac-authentication
  summary_line: http-basic · 1 scheme
- kind: domain-security
  name: Westpac Domain Security
  slug: westpac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Westpac Vulnerability Disclosure
  slug: westpac-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: westpac-browse-products
  slug: westpac-browse-products
  url: https://artifacts.apis.io/westpac/skills/westpac-browse-products.md
- name: westpac-review-account-activity
  slug: westpac-review-account-activity
  url: https://artifacts.apis.io/westpac/skills/westpac-review-account-activity.md
- name: westpac-review-payment-commitments
  slug: westpac-review-payment-commitments
  url: https://artifacts.apis.io/westpac/skills/westpac-review-payment-commitments.md
slug: westpac
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
website: https://www.westpac.com.au/
---
