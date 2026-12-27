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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fifteenth/security/fifteenth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fifteenth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fifteenth.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fifteenth.com/#Pricing
- group: start
  title: ''
  type: SignUp
  url: https://login.fifteenth.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.fifteenth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fifteenth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fifteenth.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.fifteenth.com/resource-center
- group: operate
  title: ''
  type: Support
  url: mailto:hello@fifteenth.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.drata.com/trust/9a0b5ee4-d65b-489a-bbdb-0fb41a42c1e3
- group: commercial
  href: https://artifacts.apis.io/fifteenth/terms/fifteenth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fifteenth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fifteenth/privacy/fifteenth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fifteenth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fifteenth/eligibility/fifteenth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fifteenth-eligibility.yml
created: '2026-07-17'
description: 'Fifteenth is a San Francisco-based fintech company operating an AI-powered personal tax platform for ambitious earners — founders, investors, executives, and technology professionals with complex financial situations such as equity compensation (ISOs, RSOs, RSUs, NSOs), liquidity events (IPOs and acquisitions), partnership income (K-1s), and active stock and crypto trading. The service pairs dedicated human CPAs with AI-driven automation: users link their banking, payroll, and investment accounts via one-click integrations (Workday, Rippling, Robinhood, Wealthfront, Carta, Charles Schwab, AngelList, Coinbase and more), and the platform automatically detects tax-relevant transactions, organizes documents, models scenarios, and delivers proactive quarterly planning plus unlimited year-round advice at flat-fee pricing starting around $1,000 per year. Fifteenth raised $8.25M in seed funding (February 2025) led by A* and General Catalyst. It is a consumer-facing product with no
  public developer API surface; this profile captures its identity and public web properties.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fifteenth.png
layout: provider
modified: '2026-07-19'
name: Fifteenth
nav: Providers
network: true
overview: 'Fifteenth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Tax, Tax Preparation, and Tax Planning.


  Fifteenth''s developer surface includes pricing, signup flow, engineering blog, support, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fifteenth/fifteenth-2026-07-25T214427.png
security:
- kind: domain-security
  name: Fifteenth Domain Security
  slug: fifteenth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fifteenth
tags:
- Company
- Fintech
- Tax
- Tax Preparation
- Tax Planning
- Personal Finance
- Equity Compensation
- Accounting
- Artificial Intelligence
website: https://www.fifteenth.com/
---
