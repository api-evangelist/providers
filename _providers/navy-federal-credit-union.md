---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Details and summary information for member accounts, including name, status, activity dates, balances, and more. Part of Navy Federal's consumer- permissioned Open Banking API Catalog; access is gated
  name: Account Details API
  slug: account-details
- description: Information on account ownership and member relationships for consented member accounts. Part of Navy Federal's consumer-permissioned Open Banking API Catalog.
  name: Account Holders API
  slug: account-holders
- description: Statements for accounts over a given period, including statement names and images with details. Part of Navy Federal's consumer-permissioned Open Banking API Catalog.
  name: Account Statements API
  slug: account-statements
- description: Transactions for accounts over a given period, including amounts, description, running balance, status, and more. Part of Navy Federal's consumer-permissioned Open Banking API Catalog.
  name: Account Transactions API
  slug: account-transactions
- description: Client registration and OAuth authentication management used to onboard third parties and obtain member consent tokens for the Open Banking API Catalog.
  name: API Management API
  slug: api-management
- description: Listing of consented member accounts with basic details. Part of Navy Federal's consumer-permissioned Open Banking API Catalog.
  name: Customer Accounts API
  slug: customer-accounts
- description: Member information independent of accounts, including name, address, date of birth, IDs, and other personal information. Part of Navy Federal's consumer-permissioned Open Banking API Catalog.
  name: Customer Details API
  slug: customer-details
- description: Connection test to the API platform providing a basic message response, used to prove out a working request over mTLS with whitelisting. Part of Navy Federal's Open Banking API Catalog.
  name: Gateway Connectivity API
  slug: gateway-connectivity
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/navy-federal-credit-union/security/navy-federal-credit-union-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/navy-federal-credit-union-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/navy-federal-credit-union/security/navy-federal-credit-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navy-federal-credit-union-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.navyfederal.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.navyfederal.org/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.navyfederal.org/document-library.html
- group: start
  title: ''
  type: SignUp
  url: https://developer.navyfederal.org/register.html
- group: operate
  title: ''
  type: Support
  url: https://developer.navyfederal.org/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.navyfederal.org/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navyfederal.org/policy/privacy.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.navyfederal.org/open-banking-api-catalog.html
- group: operate
  title: Developer FAQs
  type: Support
  url: https://developer.navyfederal.org/support/faqs.html
- group: start
  title: ''
  type: Login
  url: https://developer.navyfederal.org/login.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/navy-federal-credit-union
- group: company
  title: ''
  type: Blog
  url: https://www.navyfederal.org/makingcents.html
- group: agent
  href: https://artifacts.apis.io/navy-federal-credit-union/llms/navy-federal-credit-union-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navy-federal-credit-union-llms.txt
- group: agent
  href: https://artifacts.apis.io/navy-federal-credit-union/well-known/navy-federal-credit-union-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navy-federal-credit-union-well-known.yml
- group: auth
  href: https://artifacts.apis.io/navy-federal-credit-union/well-known/navy-federal-credit-union-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/navy-federal-credit-union-security.txt
- group: auth
  title: ''
  type: Security
  url: https://navyfederal.responsibledisclosure.com/hc/en-us
- group: auth
  href: https://artifacts.apis.io/navy-federal-credit-union/authentication/navy-federal-credit-union-authentication.yml
  title: ''
  type: Authentication
  url: authentication/navy-federal-credit-union-authentication.yml
- group: design
  href: https://artifacts.apis.io/navy-federal-credit-union/conformance/navy-federal-credit-union-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navy-federal-credit-union-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/navy-federal-credit-union/terms/navy-federal-credit-union-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/navy-federal-credit-union-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/navy-federal-credit-union/privacy/navy-federal-credit-union-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/navy-federal-credit-union-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/navy-federal-credit-union/eligibility/navy-federal-credit-union-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/navy-federal-credit-union-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/navy-federal-credit-union/data-license/navy-federal-credit-union-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/navy-federal-credit-union-data-license.yml
created: '2026-07-23'
description: Navy Federal Credit Union is a federally chartered credit union headquartered in Vienna, Virginia, and the largest credit union in the world by both assets and membership, serving more than 14 million members across the armed forces, Department of Defense, veterans, and their families. As a not-for-profit, member-owned financial cooperative regulated by the National Credit Union Administration (NCUA), it offers deposit accounts, credit cards, auto and mortgage lending, and investment services. On the open-finance front, Navy Federal operates a genuine first-party developer program — the Navy Federal API Exchange at developer.navyfederal.org — that publishes a consumer- permissioned, open-banking-style API catalog of eight data-access products (account details, holders, statements, transactions, customer accounts, customer details, plus OAuth/API-management and an mTLS gateway-connectivity test). Access is partner-gated behind registration and a signed Data Access Agreement,
  secured with OAuth member consent and mutual-TLS whitelisting; no OpenAPI/Swagger is publicly downloadable pre-login. Navy Federal also exposes member-permissioned data through aggregators (Plaid, Envestnet | Yodlee via a 2021 data access agreement, Flinks) rather than solely direct first-party integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Navy Federal Credit Union
nav: Providers
network: true
overview: 'Navy Federal Credit Union is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Credit Union, and Open Finance.


  Navy Federal Credit Union''s developer surface includes documentation, signup flow, support, API reference, engineering blog, authentication, and 18 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    base: 27.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/navy-federal-credit-union/navy-federal-credit-union-2026-08-07T184739.png
security:
- kind: authentication
  name: Navy Federal Credit Union Authentication
  slug: navy-federal-credit-union-authentication
  summary_line: oauth2/mutualTLS · 2 schemes
- kind: domain-security
  name: Navy Federal Credit Union Domain Security
  slug: navy-federal-credit-union-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Navy Federal Credit Union Vulnerability Disclosure
  slug: navy-federal-credit-union-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: navy-federal-credit-union
tags:
- Financial Services
- Banking
- United States
- Credit Union
- Open Finance
- Open Banking
- Payments
website: https://www.navyfederal.org/
---
