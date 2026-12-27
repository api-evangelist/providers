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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IMB Bank Agentic Access
  operation_count: 19
  slug: imb-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://openbank.openbanking.imb.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: IMB Bank Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for many accounts at once
    question: How do I get the current balances for all my accounts in one call?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: Can I request balances for a specific set of accounts in a single request?
  - id: getBankingBalance
    intent: Get the balance of one account
    question: What is the current balance of a single bank account?
  phrasing_ops: 3
  slug: imb-bank-banking-account-balances-api
- baseURL: https://openbank.openbanking.imb.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: IMB Bank Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for one account
    question: Which direct debit authorisations are set up on a single bank account?
  - id: listDirectDebitsBulk
    intent: List direct debits across filtered accounts
    question: Can I get direct debit authorisations for all accounts in a product category?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debits for a list of accounts
    question: Can I fetch direct debit authorisations for several accounts in one request?
  phrasing_ops: 3
  slug: imb-bank-banking-account-direct-debits-api
- baseURL: https://openbank.openbanking.imb.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: IMB Bank Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List scheduled payments on an account
    question: Which scheduled payments are set up on a particular account?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across several accounts
    question: Can I get scheduled payments for all accounts of a certain product category?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I fetch scheduled payments for a specific set of accounts in one request?
  - id: listInstalmentPlans
    intent: List instalment plans on an account
    question: What instalment plans are set up on a single account?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across several accounts
    question: Can I get instalment plans for all accounts of a certain status?
  phrasing_ops: 5
  slug: imb-bank-banking-account-scheduled-payments-api
- baseURL: https://openbank.openbanking.imb.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: IMB Bank Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions on an account
    question: What transactions have been posted to a bank account?
  - id: getBankingTransactionDetail
    intent: Get a transaction's details
    question: What are the full details of one transaction on an account?
  phrasing_ops: 2
  slug: imb-bank-banking-account-transactions-api
- baseURL: https://openbank.openbanking.imb.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: IMB Bank Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer have?
  - id: getBankingAccountDetail
    intent: Get a bank account's details
    question: What are the details of one specific bank account?
  phrasing_ops: 2
  slug: imb-bank-banking-accounts-api
- baseURL: https://openbank.openbanking.imb.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: IMB Bank Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List pre-registered payees
    question: Which payees have I registered for future payments?
  - id: getBankingPayeeDetail
    intent: Get a payee's details
    question: What details are stored for a specific payee?
  phrasing_ops: 2
  slug: imb-bank-banking-payees-api
- baseURL: https://openbank.openbanking.imb.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: IMB Bank Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List open banking products
    question: Which bank accounts and cards are currently on offer?
  - id: getBankingProductDetail
    intent: Get a product's details
    question: What are the features of a specific account?
  phrasing_ops: 2
  slug: imb-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-imb-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-imb-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-imb-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-imb-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-imb-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-imb-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-imb-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/imb-bank/capabilities/imb-bank-capability-edges.yml
  title: IMB Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/imb-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/imb-bank/agentic-access/imb-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imb-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imb-bank/security/imb-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imb-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/imb-bank/well-known/imb-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imb-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/imb-bank/authentication/imb-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imb-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/imb-bank/scopes/imb-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/imb-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/imb-bank/conformance/imb-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imb-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.imb.com.au/pdfs/consumer-data-right-policy
- group: design
  href: https://artifacts.apis.io/imb-bank/errors/imb-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imb-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imb-bank/lifecycle/imb-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imb-bank-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.imb.com.au/help-centre/banking-help/service-updates
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/imb-bank/conventions/imb-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imb-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/imb-bank/data-model/imb-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imb-bank-data-model.yml
- group: start
  href: https://artifacts.apis.io/imb-bank/sandbox/imb-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/imb-bank-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/imb-bank/mcp/imb-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/imb-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/imb-bank/overlays/imb-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/imb-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/imb-bank/llms/imb-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imb-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/imb-bank/skills/imb-bank-browse-products.md
  title: ''
  type: AgentSkill
  url: skills/imb-bank-browse-products.md
- group: company
  title: ''
  type: Website
  url: https://www.imb.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.openbanking.imb.com.au/public/apis
- group: docs
  title: ''
  type: Documentation
  url: https://www.imb.com.au/openbanking
- group: docs
  title: ''
  type: APIReference
  url: https://developer.openbanking.imb.com.au/public/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.openbanking.imb.com.au/public/apis
- group: start
  title: ''
  type: SignUp
  url: https://developer.openbanking.imb.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.imb.com.au/important-information
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imb.com.au/important-information/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.imb.com.au/help-centre
- group: company
  title: ''
  type: About
  url: https://www.imb.com.au/about-us
- group: other
  href: https://artifacts.apis.io/imb-bank/privacy/imb-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imb-bank-privacy-policy.yml
created: '2026-07-20'
description: IMB Bank (IMB Ltd, ABN 92 087 651 974) is a member-owned Australian mutual bank founded in 1880 as the Illawarra Mutual Building Society in Wollongong, New South Wales. It is an authorised deposit-taking institution (ADI) regulated by APRA and ASIC, offering home loans, personal and business banking, deposits, cards and insurance to members across NSW, Victoria and the ACT. As a mutual, IMB is owned by its members rather than external shareholders. Under Australia's Consumer Data Right (CDR / Open Banking), IMB operates as a data holder and exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Consumer Data Standards, alongside an accredited data recipient (ADR) consent flow for sharing member banking data. IMB also runs a public developer sandbox and marketplace at developer.openbanking.imb.com.au.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/imb-bank.png
layout: provider
modified: '2026-07-21'
name: IMB Bank
nav: Providers
network: true
overview: 'IMB Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The IMB Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  IMB Bank''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, signup flow, support, and 23 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: IMB Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: imb-bank-rules
scopes:
- name: IMB Bank Scopes
  scope_count: 12
  slug: imb-bank-scopes
  summary_line: 12 scopes
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.76
      facet: regulatory
      mean: 20.4
      score: 38.8
      weight: 0.15
    base: 38.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.45
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 41.5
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
screenshot: https://apis.io/screenshots/imb-bank/imb-bank-2026-07-21T114727.png
security:
- kind: authentication
  name: IMB Bank Authentication
  slug: imb-bank-authentication
  summary_line: none/openIdConnect/oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: IMB Bank Domain Security
  slug: imb-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Browse IMB Bank banking products
  slug: imb-bank-browse-products
  url: https://artifacts.apis.io/imb-bank/skills/imb-bank-browse-products.md
slug: imb-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.imb.com.au/
---
