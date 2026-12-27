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
  - security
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: St.George Bank Agentic Access
  operation_count: 19
  slug: st-george-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://digital-api.stgeorge.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: St.George Bank Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for many accounts
    question: How do I get the balances for all my accounts at once?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: How do I fetch balances for a specific set of accounts in one request?
  - id: getBankingBalance
    intent: Get the balance of one account
    question: What is the current balance of a single account?
  phrasing_ops: 3
  slug: st-george-bank-banking-account-balances-api
- baseURL: https://digital-api.stgeorge.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: St.George Bank Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for an account
    question: Which direct debit authorisations are set up on one of my accounts?
  - id: listDirectDebitsBulk
    intent: List direct debit authorisations across accounts
    question: Can I get direct debit authorisations for all my accounts in one call?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debit authorisations for selected accounts
    question: Can I fetch direct debit authorisations for a specific list of accounts?
  phrasing_ops: 3
  slug: st-george-bank-banking-account-direct-debits-api
- baseURL: https://digital-api.stgeorge.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: St.George Bank Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List scheduled payments on an account
    question: Which recurring payments are set up on one of my accounts?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across many accounts
    question: What scheduled payments are set up across several accounts at once?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I fetch scheduled payments for a specific set of accounts in one request?
  - id: listInstalmentPlans
    intent: List instalment plans on an account
    question: What instalment plans are set up on one account?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across many accounts
    question: What instalment plans exist across multiple accounts?
  phrasing_ops: 5
  slug: st-george-bank-banking-account-scheduled-payments-api
- baseURL: https://digital-api.stgeorge.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: St.George Bank Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions on an account
    question: How do I pull all transactions from a bank account?
  - id: getBankingTransactionDetail
    intent: Get a transaction's details
    question: What are the full details of one transaction?
  phrasing_ops: 2
  slug: st-george-bank-banking-account-transactions-api
- baseURL: https://digital-api.stgeorge.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: St.George Bank Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer hold?
  - id: getBankingAccountDetail
    intent: Get a bank account's details
    question: What are the details of one specific bank account?
  phrasing_ops: 2
  slug: st-george-bank-banking-accounts-api
- baseURL: https://digital-api.stgeorge.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: St.George Bank Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List registered payees
    question: Which payees have I registered for payments?
  - id: getBankingPayeeDetail
    intent: Get a payee's details
    question: What are the details of one payee?
  phrasing_ops: 2
  slug: st-george-bank-banking-payees-api
- baseURL: https://digital-api.stgeorge.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: St.George Bank Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List products openly offered to the market
    question: Which bank accounts and cards are currently on offer?
  - id: getBankingProductDetail
    intent: Get detailed information on one product
    question: What are the features and fees of a specific product?
  phrasing_ops: 2
  slug: st-george-bank-banking-products-api
artifact_total: 25
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-st-george-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-st-george-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-st-george-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-st-george-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-st-george-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-st-george-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-st-george-bank-banking-products-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stgeorge.com.au/business/payment-solutions/eftpos-fees
- group: commercial
  href: https://artifacts.apis.io/st-george-bank/plans/st-george-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/st-george-bank-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/st-george-bank/capabilities/st-george-bank-capability-edges.yml
  title: St.George Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/st-george-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/st-george-bank/agentic-access/st-george-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/st-george-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/st-george-bank/security/st-george-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/st-george-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stgeorge.com.au/
- group: start
  title: ''
  type: Portal
  url: https://www.stgeorge.com.au/online-services/open-banking
- group: docs
  title: ''
  type: Documentation
  url: https://www.stgeorge.com.au/online-services/open-banking/error-mapping
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stgeorge.com.au/privacy/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stgeorge.com.au/help/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.stgeorge.com.au/online-services/security-centre
- group: other
  href: https://artifacts.apis.io/st-george-bank/overlays/st-george-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/st-george-bank-cds-banking-products-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/st-george-bank/authentication/st-george-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/st-george-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/st-george-bank/scopes/st-george-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/st-george-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/st-george-bank/conventions/st-george-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/st-george-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/st-george-bank/errors/st-george-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/st-george-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/st-george-bank/conformance/st-george-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/st-george-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.stgeorge.com.au/content/dam/public/wbc/documents/pdf/aw/WBC_CDR_Policy.pdf
- group: design
  href: https://artifacts.apis.io/st-george-bank/lifecycle/st-george-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/st-george-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/st-george-bank/data-model/st-george-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/st-george-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/st-george-bank/mcp/st-george-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/st-george-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/st-george-bank/llms/st-george-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/st-george-bank-llms.txt
- group: auth
  href: https://artifacts.apis.io/st-george-bank/security/st-george-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/st-george-bank-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.westpac.com.au/security/how-to-report/responsible-disclosure/
- group: agent
  href: https://artifacts.apis.io/st-george-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/st-george-bank/privacy/st-george-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/st-george-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/st-george-bank/compliance/st-george-bank-compliance.yml
  title: ''
  type: Attestations
  url: compliance/st-george-bank-compliance.yml
- group: other
  href: https://artifacts.apis.io/st-george-bank/eligibility/st-george-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/st-george-bank-eligibility.yml
created: '2026-07-20'
description: St.George Bank is one of Australia's largest retail and business banks and a division of Westpac Banking Corporation (ASX:WBC), one of the country's "Big Four" banks. Originally a New South Wales building society that grew into an independent ADI, St.George merged into the Westpac Group in 2008 and today operates as a Westpac brand alongside BankSA, Bank of Melbourne and RAMS. As an authorised deposit-taking institution it is a designated Data Holder under Australia's Consumer Data Right (CDR / Open Banking), and therefore exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards, alongside the consented, ADR-gated CDR data-sharing APIs. St.George does not operate a broad public developer portal beyond its CDR Open Banking surface.
finops:
- has_sources: true
  method: derived
  name: St.George Bank Finops
  primary_unit: terminal
  service_category: ''
  slug: st-george-bank-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/st-george-bank.png
layout: provider
modified: '2026-07-21'
name: St.George Bank
nav: Providers
network: true
overview: 'St.George Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The St.George Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  St.George Bank''s developer surface includes pricing, developer portal, documentation, support, authentication, and 24 more developer resources.'
plans:
- name: St.George Bank Plans Pricing
  plan_count: 5
  slug: st-george-bank-plans-pricing
- name: St.George Bank Price Estimates
  plan_count: 0
  slug: st-george-bank-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: St.George Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: st-george-bank-rules
scopes:
- name: St.George Bank Scopes
  scope_count: 9
  slug: st-george-bank-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.11
      facet: regulatory
      mean: 20.4
      score: 47.8
      weight: 0.15
    base: 49.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.41
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 53.4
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
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/st-george-bank/st-george-bank-2026-07-21T114749.png
security:
- kind: authentication
  name: St.George Bank Authentication
  slug: st-george-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: St.George Bank Domain Security
  slug: st-george-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: St.George Bank Vulnerability Disclosure
  slug: st-george-bank-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: Read consented accounts, balances and transactions (CDR ADR)
  slug: st-george-bank-accounts-and-transactions
  url: https://artifacts.apis.io/st-george-bank/skills/st-george-bank-accounts-and-transactions.md
- name: Browse St.George banking products (public CDR PRD)
  slug: st-george-bank-product-reference-data
  url: https://artifacts.apis.io/st-george-bank/skills/st-george-bank-product-reference-data.md
slug: st-george-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- Westpac Group
website: https://www.stgeorge.com.au/
---
