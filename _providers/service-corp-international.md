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
- group: auth
  href: https://artifacts.apis.io/service-corp-international/security/service-corp-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/service-corp-international-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scicorp
- group: company
  title: ''
  type: Website
  url: https://www.sci-corp.com
- group: company
  title: ''
  type: Blog
  url: https://news.sci-corp.com/news-releases
- group: company
  title: ''
  type: BlogRSS
  url: https://investors.sci-corp.com/news?pagetemplate=rss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sci-corp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sci-corp.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.sci-corp.com/contact-us
- group: other
  href: https://artifacts.apis.io/service-corp-international/privacy/service-corp-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/service-corp-international-privacy-policy.yml
coverage:
  checked: '2026-09-04'
  detail: Service Corporation International sells funeral, cremation and cemetery services through physical locations, not software — developer.sci-corp.com, developers.sci-corp.com, api.sci-corp.com, docs.sci-corp.com and api.dignitymemorial.com are all NXDOMAIN, there is no GitHub organization under any SCI or Dignity Memorial name, and the only /api/ namespace on the brand sites is the one dignitymemorial.com's own robots.txt labels internal.
  evidence:
  - status: 0
    url: https://api.sci-corp.com/
  - status: 404
    url: https://api.github.com/orgs/sci-corp
  - status: 404
    url: https://www.sci-corp.com/.well-known/api-catalog
  - status: 404
    url: https://www.sci-corp.com/llms.txt
  - status: 403
    url: https://www.dignitymemorial.com/api/v1/openapi.json
  - status: 200
    url: https://www.sci-corp.com/robots.txt
  reason: not-a-software-company
  state: none
created: '2026-05-25'
description: 'Service Corporation International (NYSE: SCI), headquartered in Houston, Texas, is North America''s leading provider of deathcare products and services, owning and operating funeral homes and cemeteries across the United States and Canada. SCI markets its network under the Dignity Memorial brand, alongside Neptune Society and National Cremation, and sells funeral and cemetery services on both an at-need and a preneed basis. It publishes no developer program, no API documentation and no machine-readable API contract.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/service-corp-international.png
layout: provider
modified: '2026-09-04'
name: Service Corp International
nav: Providers
network: true
overview: 'Service Corp International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Death Care, Funeral Services, Cemeteries, and Cremation.


  Service Corp International''s developer surface includes engineering blog, support, and 7 more developer resources.'
press:
- date: ''
  title: SERVICE CORP INTERNATIONAL SEC 10-K Report
  url: https://www.tradingview.com/news/tradingview:3b11fe766b384:0-service-corp-international-sec-10-k-report/
- date: ''
  title: SERVICE CORP INTERNATIONAL (SCI) SEC Filings
  url: https://moneysense.ai/sec-filings/company/sci
- date: ''
  title: Service Corporation International (SCI) Stock Price, News ...
  url: https://finance.yahoo.com/quote/SCI/
- date: ''
  title: Service Corp International (SCI) Q1 2024 Earnings
  url: https://www.gurufocus.com/news/2424291/service-corp-international-sci-q1-2024-earnings-aligns-with-eps-projections-amidst-revenue-growth?mobile=true%3Fmobile%3Dtrue&mobile=true%3Fmobile%3Dtrue%3Fmobile%3Dtrue&mobile=true&mobile=true
- date: ''
  title: Service Corporation International at 47th Annual Raymond ...
  url: https://www.investing.com/news/transcripts/service-corporation-international-at-47th-annual-raymond-james-strategic-insights-93CH-4538716
random_paper: 39
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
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
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/service-corp-international/service-corp-international-2026-10-11T125728.png
security:
- kind: domain-security
  name: Service Corp International Domain Security
  slug: service-corp-international-domain-security
  summary_line: TLSv1.3
slug: service-corp-international
tags:
- Fortune 1000
- Death Care
- Funeral Services
- Cemeteries
- Cremation
- Consumer Services
website: https://www.sci-corp.com
---
