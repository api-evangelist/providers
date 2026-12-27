---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: 'Raymond James Bank exposes no first-party public API. Consumer-permissioned account and transaction data is available only indirectly through third-party data aggregators (e.g., Plaid). This entry is '
  name: Raymond James Bank Consumer Data Access (Aggregator-Only)
  slug: raymond-james-bank-data-access
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/raymond-james-bank/security/raymond-james-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raymond-james-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.raymondjamesbank.com/
- group: company
  title: ''
  type: About
  url: https://www.raymondjamesbank.com/more/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.raymondjamesbank.com/more/news-and-media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raymondjamesbank.com/privacy-and-security-statements
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raymondjamesbank.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.raymondjamesbank.com/more/contact-us
- group: start
  title: ''
  type: Login
  url: https://www.raymondjamesbank.com/account-login
- group: commercial
  href: https://artifacts.apis.io/raymond-james-bank/terms/raymond-james-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raymond-james-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raymond-james-bank/eligibility/raymond-james-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raymond-james-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/raymond-james-bank/data-license/raymond-james-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raymond-james-bank-data-license.yml
created: '2026-07-23'
description: 'Raymond James Bank is a Florida-chartered state member bank headquartered in St. Petersburg, Florida, and a wholly owned subsidiary of Raymond James Financial, Inc. (NYSE: RJF), a diversified financial services holding company founded in 1962. Supervised by the Federal Reserve and the Florida Office of Financial Regulation, the bank provides securities-based lending, residential mortgages, commercial and industrial and commercial real estate loans, tax-exempt loans, and deposit products (including its Enhanced Savings Program) primarily to Raymond James wealth-management and institutional clients. On open finance, the bank runs no first-party public developer portal and publishes no downloadable API specifications; consumer-permissioned account data is reachable only indirectly through third-party aggregators such as Plaid. No FDX participation or CFPB Section 1033 data-access posture is publicly documented for this institution as of this record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Raymond James Bank
nav: Providers
network: true
overview: 'Raymond James Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Wealth Management, and Securities-Based Lending.


  Raymond James Bank''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.32
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.3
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
screenshot: https://apis.io/screenshots/raymond-james-bank/raymond-james-bank-2026-09-02T152931.png
security:
- kind: domain-security
  name: Raymond James Bank Domain Security
  slug: raymond-james-bank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: raymond-james-bank
tags:
- Financial Services
- Banking
- United States
- Wealth Management
- Securities-Based Lending
- Open Finance
website: https://www.raymondjamesbank.com/
---
