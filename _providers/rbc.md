---
access_model:
  confidence: medium
  label: Enterprise business APIs (advisor onboarding) + self-serve informational APIs on the developer portal
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - authentication
  - documentation
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: Self-serve informational API on the RBC External Developer Portal that accepts a postal code or keyword search and returns the address and hours of operation of the closest RBC branch, or a list of ne
  name: RBC Branch Locator API
  slug: branch-locator-api
- description: Self-serve informational API on the RBC External Developer Portal exposing RBC credit card product details, rates, and fees through a programmatic interface.
  name: RBC Credit Card Catalog API
  slug: credit-card-catalog-api
- description: Self-serve calculator API on the RBC External Developer Portal that computes the minimum down payment required for a given home purchase price under Canadian mortgage rules.
  name: RBC Minimum Down Payment API
  slug: minimum-down-payment-api
- description: Self-serve calculator API on the RBC External Developer Portal that returns the number of payments and amortization schedule for a mortgage given amount, amortization period, interest, and payment det
  name: RBC Amortization Schedule API
  slug: amortization-schedule-api
- description: Partner-gated Business Banking payment API that lets companies send near real-time Interac e-Transfer transactions in Canada from an embedded, real-time service, with optional enriched remittance/invo
  name: RBC Move Money API (Interac e-Transfer)
  slug: move-money-interac-api
- description: 'Partner-gated Business Banking payment API for embedding RBC payment capabilities into a company''s financial systems. Documented on the RBC Royal Bank Business Banking APIs page; onboarding is via an '
  name: RBC Pay API
  slug: rbc-pay-api
- description: Partner-gated Business Banking informational API providing real-time account balance and transaction information for a company's RBC accounts. Onboarding is via an RBC Advisor.
  name: RBC Balance and Transactions API
  slug: balance-and-transactions-api
- description: Partner-gated Business Banking informational API for tracking the status of payments and transfers within RBC business banking. Onboarding is via an RBC Advisor.
  name: RBC Tracking API
  slug: tracking-api
- description: Partner-gated Business Banking informational API for validating account or payment details prior to initiating a transaction. Onboarding is via an RBC Advisor.
  name: RBC Validation API
  slug: validation-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/rbc/security/rbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rbc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rbc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.rbc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rbcroyalbank.com/business/api/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rbc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rbc
- group: company
  title: ''
  type: Blog
  url: https://www.rbc.com/newsroom/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rbc.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rbc.com/privacysecurity/ca/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.rbc.com/
- group: start
  title: ''
  type: SignUp
  url: https://developer.rbc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.rbc.com/
- group: agent
  href: https://artifacts.apis.io/rbc/llms/rbc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rbc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rbc/terms/rbc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rbc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rbc/eligibility/rbc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rbc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rbc/ai-preferences/rbc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rbc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rbc/data-license/rbc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rbc-data-license.yml
created: '2026-07-23'
description: 'Royal Bank of Canada (RBC) is Canada''s largest bank by market capitalization and one of the country''s Big Six, a Schedule I domestic bank chartered under the federal Bank Act and publicly traded (TSX/NYSE: RY) with headquarters in Toronto. RBC serves personal, commercial, wealth, capital-markets, and insurance clients in Canada, the U.S., and internationally. It was the first Canadian bank to launch a public API developer portal (developer.rbc.com — the "RBC External Developer Portal"), which offers self-serve informational/utility APIs (branch locator, credit card catalog, mortgage down-payment and amortization calculators) alongside a partner-gated Business Banking API suite for corporate treasury integration (RBC Move Money via Interac e-Transfer, RBC Pay, and Balance/Transactions, Tracking, and Validation APIs). RBC exposes no first-party open-banking consumer-data API; consumer data sharing today is aggregator-based via bilateral agreements (e.g. Plaid, Yodlee). Canada''s
  federal Consumer-Driven Banking framework (Budget 2024 / Fall Economic Statement 2024, overseen by the FCAC) is legislated but not yet operational, so open finance in Canada remains voluntary and fragmented.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Royal Bank of Canada
nav: Providers
network: true
overview: 'Royal Bank of Canada is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Big Six, and Payments.


  Royal Bank of Canada''s developer surface includes documentation, engineering blog, getting-started guide, signup flow, API reference, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 23.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 69.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rbc/rbc-2026-09-02T152934.png
security:
- kind: domain-security
  name: Royal Bank of Canada Domain Security
  slug: rbc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rbc
tags:
- Financial Services
- Banking
- Canada
- Big Six
- Payments
- Interac
- Open Banking
website: https://www.rbc.com/
---
