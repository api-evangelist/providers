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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sahi.com/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.sahi.com/
- group: company
  title: ''
  type: About
  url: https://www.sahi.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sahi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sahi.com/blogs/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.sahi.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sahi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sahi.com/privacy-policy
- group: other
  title: ''
  type: Regulatory
  url: https://www.sahi.com/regulatory
- group: agent
  href: https://artifacts.apis.io/sahi/llms/sahi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sahi-llms.txt
- group: agent
  href: https://artifacts.apis.io/sahi/well-known/sahi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sahi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sahi/security/sahi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sahi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sahi/terms/sahi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sahi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sahi/eligibility/sahi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sahi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sahi/data-license/sahi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sahi-data-license.yml
created: '2026-07-17'
description: Sahi is a high-performance Indian stock trading platform built for active retail traders, operated by Aaritya Broking Private Limited (SEBI INZ000317632) and based in Bangalore. Founded by Dale Vaz (former Swiggy CTO) and Manish Jain (former Kotak Securities executive), Sahi offers futures & options trading, equity/stock trading, IPO applications, and ETF investing at a flat brokerage of Rs.10 per executed order. The mobile-native platform emphasizes millisecond order-execution latency, an in-house charting tool (Sahi Charts), real-time stock scanners, AI-backed market intelligence, and SEBI-registered research. Sahi is an Accel portfolio company. It does not currently publish a public developer API, but it does publish a machine-readable /llms.txt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sahi.png
layout: provider
modified: '2026-10-06'
name: Sahi
nav: Providers
network: true
overview: 'Sahi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Stock Trading, Brokerage, and Investing.


  Sahi''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.46
      facet: regulatory
      mean: 20.6
      score: 10.9
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sahi/sahi-2026-09-02T154303.png
security:
- kind: domain-security
  name: Sahi Domain Security
  slug: sahi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sahi
tags:
- Company
- Fintech
- Stock Trading
- Brokerage
- Investing
- Options Trading
- India
- Capital Markets
website: https://www.sahi.com/
---
