---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Investec Agentic Access
  operation_count: 74
  slug: investec-agentic-access
  summary_line: 74 operations · 20 acting
api_count: 3
apis:
- description: First-party Programmable Banking API to retrieve data and perform actions on your own or your business's Investec Private Banking account, including accounts, balances, transactions, transfers, and pa
  name: Investec Private Bank API
  slug: investec-private-bank-api
- description: First-party Programmable Banking API to retrieve data and perform actions on Investec business and commercial banking accounts.
  name: Investec Business & Commercial Banking API
  slug: investec-business-commercial-banking-api
- description: First-party Programmable Banking API to retrieve data and perform actions on behalf of your clients, including forex quoting and trading.
  name: Investec Intermediaries API
  slug: investec-intermediaries-api
- description: First-party Programmable Banking API for Balance of Payments (BOP) reporting and foreign-exchange information retrieval on behalf of your clients.
  name: Investec Intermediaries Forex API
  slug: investec-intermediaries-forex-api
- description: First-party Programmable Banking Card API to retrieve card data and programmatically attach rules that run before and after transactions on Investec programmable cards.
  name: Investec Card API
  slug: investec-card-api
- description: First-party OAuth2 authorisation endpoint that generates and refreshes the access tokens authorising calls to the Investec Programmable Banking APIs.
  name: Investec Authorisation API (OAuth)
  slug: investec-authorisation-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Account Access Consents API from Investec — 2 operation(s) for account access consents.
  name: Investec Account Access Consents API
  slug: investec-account-access-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Accounts API from Investec — 2 operation(s) for accounts.
  name: Investec Accounts API
  slug: investec-accounts-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Balances API from Investec — 2 operation(s) for balances.
  name: Investec Balances API
  slug: investec-balances-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Beneficiaries API from Investec — 2 operation(s) for beneficiaries.
  name: Investec Beneficiaries API
  slug: investec-beneficiaries-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Direct Debits API from Investec — 2 operation(s) for direct debits.
  name: Investec Direct Debits API
  slug: investec-direct-debits-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Domestic Payment Consents API from Investec — 3 operation(s) for domestic payment consents.
  name: Investec Domestic Payment Consents API
  slug: investec-domestic-payment-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Domestic Payments API from Investec — 3 operation(s) for domestic payments.
  name: Investec Domestic Payments API
  slug: investec-domestic-payments-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Domestic Scheduled Payment Consents API from Investec — 2 operation(s) for domestic scheduled payment consents.
  name: Investec Domestic Scheduled Payment Consents API
  slug: investec-domestic-scheduled-payment-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Domestic Scheduled Payments API from Investec — 3 operation(s) for domestic scheduled payments.
  name: Investec Domestic Scheduled Payments API
  slug: investec-domestic-scheduled-payments-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Domestic Standing Order Consents API from Investec — 2 operation(s) for domestic standing order consents.
  name: Investec Domestic Standing Order Consents API
  slug: investec-domestic-standing-order-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Domestic Standing Orders API from Investec — 3 operation(s) for domestic standing orders.
  name: Investec Domestic Standing Orders API
  slug: investec-domestic-standing-orders-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The File Payment Consents API from Investec — 3 operation(s) for file payment consents.
  name: Investec File Payment Consents API
  slug: investec-file-payment-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The File Payments API from Investec — 4 operation(s) for file payments.
  name: Investec File Payments API
  slug: investec-file-payments-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Funds Confirmation Consents API from Investec — 2 operation(s) for funds confirmation consents.
  name: Investec Funds Confirmation Consents API
  slug: investec-funds-confirmation-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Funds Confirmations API from Investec — 1 operation(s) for funds confirmations.
  name: Investec Funds Confirmations API
  slug: investec-funds-confirmations-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The International Payment Consents API from Investec — 3 operation(s) for international payment consents.
  name: Investec International Payment Consents API
  slug: investec-international-payment-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The International Payments API from Investec — 3 operation(s) for international payments.
  name: Investec International Payments API
  slug: investec-international-payments-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The International Scheduled Payments API from Investec — 3 operation(s) for international scheduled payments.
  name: Investec International Scheduled Payments API
  slug: investec-international-scheduled-payments-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The International Scheduled Payments Consents API from Investec — 3 operation(s) for international scheduled payments consents.
  name: Investec International Scheduled Payments Consents API
  slug: investec-international-scheduled-payments-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The International Standing Orders API from Investec — 3 operation(s) for international standing orders.
  name: Investec International Standing Orders API
  slug: investec-international-standing-orders-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The International Standing Orders Consents API from Investec — 2 operation(s) for international standing orders consents.
  name: Investec International Standing Orders Consents API
  slug: investec-international-standing-orders-consents-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Offers API from Investec — 2 operation(s) for offers.
  name: Investec Offers API
  slug: investec-offers-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Parties API from Investec — 3 operation(s) for parties.
  name: Investec Parties API
  slug: investec-parties-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Products API from Investec — 2 operation(s) for products.
  name: Investec Products API
  slug: investec-products-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Scheduled Payments API from Investec — 2 operation(s) for scheduled payments.
  name: Investec Scheduled Payments API
  slug: investec-scheduled-payments-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Standing Orders API from Investec — 2 operation(s) for standing orders.
  name: Investec Standing Orders API
  slug: investec-standing-orders-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Statements API from Investec — 5 operation(s) for statements.
  name: Investec Statements API
  slug: investec-statements-api
- baseURL: https://openapi.investec.com
  baseurl_source: declared
  description: The Transactions API from Investec — 2 operation(s) for transactions.
  name: Investec Transactions API
  slug: investec-transactions-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/investec/capabilities/investec-capability-edges.yml
  title: Investec Business Capability Map
  type: CapabilityMap
  url: capabilities/investec-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/investec/agentic-access/investec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/investec-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/investec/security/investec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/investec/scopes/investec-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/investec-scopes.yml
- group: auth
  href: https://artifacts.apis.io/investec/authentication/investec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/investec-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.investec.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.investec.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.investec.com/api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://developer.investec.com/api-products
- group: company
  title: ''
  type: Blog
  url: https://investec.gitbook.io/programmable-banking-community-wiki
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/investec
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/investec
- group: operate
  title: ''
  type: Support
  url: https://developer.investec.com/support
- group: build
  href: https://artifacts.apis.io/investec/packages/investec-packages.yml
  title: ''
  type: Packages
  url: packages/investec-packages.yml
- group: design
  href: https://artifacts.apis.io/investec/conformance/investec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/investec-conformance.yml
- group: design
  href: https://artifacts.apis.io/investec/errors/investec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/investec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/investec/lifecycle/investec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/investec-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/investec/sandbox/investec-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/investec-sandbox.yml
- group: design
  href: https://artifacts.apis.io/investec/conventions/investec-conventions.yml
  title: ''
  type: Conventions
  url: conventions/investec-conventions.yml
- group: design
  href: https://artifacts.apis.io/investec/conventions/investec-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/investec-conventions.yml
- group: design
  href: https://artifacts.apis.io/investec/data-model/investec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/investec-data-model.yml
- group: agent
  href: https://artifacts.apis.io/investec/llms/investec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/investec-llms.txt
- group: other
  href: https://artifacts.apis.io/investec/overlays/investec-account-info-overlay.yaml
  title: Account Info overlay
  type: Overlay
  url: overlays/investec-account-info-overlay.yaml
- group: other
  href: https://artifacts.apis.io/investec/overlays/investec-payment-initiation-overlay.yaml
  title: Payment Initiation overlay
  type: Overlay
  url: overlays/investec-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/investec/overlays/investec-confirmation-funds-overlay.yaml
  title: Confirmation of Funds overlay
  type: Overlay
  url: overlays/investec-confirmation-funds-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/investec/skills/investec-retrieve-accounts-and-transactions.md
  title: Retrieve accounts & transactions
  type: AgentSkill
  url: skills/investec-retrieve-accounts-and-transactions.md
- group: agent
  href: https://artifacts.apis.io/investec/skills/investec-initiate-domestic-payment.md
  title: Initiate a domestic payment
  type: AgentSkill
  url: skills/investec-initiate-domestic-payment.md
- group: agent
  href: https://artifacts.apis.io/investec/skills/investec-confirm-funds.md
  title: Confirm funds availability
  type: AgentSkill
  url: skills/investec-confirm-funds.md
- group: start
  title: ''
  type: GettingStarted
  url: https://investec.gitbook.io/programmable-banking-community-wiki/get-started/get-started-overview
- group: start
  title: ''
  type: SignUp
  url: https://developer.investec.com/individuals
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/investec-open-api/workspace/programmable-banking
created: '2026-07-23'
description: Investec is an international specialist bank and wealth manager, dual-listed on the London Stock Exchange and Johannesburg Stock Exchange and operating through Investec plc (UK) and Investec Limited (South Africa). In the United Kingdom, Investec Bank plc is authorised by the PRA and regulated by the FCA and PRA and is an FCA-registered Account Servicing Payment Service Provider (ASPSP) under UK Open Banking, exposing Account and Transaction Information (AIS), Payment Initiation (PIS), and Confirmation of Funds (CBPII) interfaces built to the Open Banking Implementation Entity (OBIE) Read/Write API Standard (v3.1), secured with FAPI-grade OAuth2/OIDC, PSD2 strong customer authentication, and mutual-TLS using OBIE/eIDAS certificates. Investec is a specialist private bank and wealth manager rather than a mass-market retail bank, so it is not one of the CMA9 and does not operate a branch or ATM network. Alongside Open Banking, Investec runs a first-party Programmable Banking /
  Open API developer platform at openapi.investec.com offering Private Bank, Business & Commercial Banking, Intermediaries, Intermediaries Forex, and Card APIs secured with OAuth2 client credentials, published through the Investec Developer Portal at developer.investec.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Investec
nav: Providers
network: true
overview: 'Investec publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account Access Consents API, Accounts API, Balances API, and 31 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Investec catalog on APIs.io includes 1 Spectral governance ruleset.


  Investec''s developer surface includes authentication, documentation, API reference, engineering blog, support, sandbox, getting-started guide, and 24 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Investec API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: investec-rules
scopes:
- name: Investec Scopes
  scope_count: 4
  slug: investec-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.4
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.75
  coverage:
    artifact_dirs: 28
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/investec/investec-2026-07-25T222744.png
security:
- kind: authentication
  name: Investec Authentication
  slug: investec-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Investec Domain Security
  slug: investec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Confirm funds availability (CBPII)
  slug: investec-confirm-funds
  url: https://artifacts.apis.io/investec/skills/investec-confirm-funds.md
- name: Initiate a domestic payment (PIS)
  slug: investec-initiate-domestic-payment
  url: https://artifacts.apis.io/investec/skills/investec-initiate-domestic-payment.md
- name: Retrieve accounts, balances and transactions (AIS)
  slug: investec-retrieve-accounts-and-transactions
  url: https://artifacts.apis.io/investec/skills/investec-retrieve-accounts-and-transactions.md
slug: investec
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Specialist Bank
- Wealth Management
- FAPI
- Programmable Banking
website: https://www.investec.com/
---
