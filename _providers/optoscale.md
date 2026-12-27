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
  url: https://optoscale.no/feed/
- group: other
  title: Insight Partners
  type: ParentCompany
  url: https://apis.io/providers/insight-partners/
- group: auth
  href: https://artifacts.apis.io/optoscale/security/optoscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optoscale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optoscale.no/
- group: company
  title: ''
  type: About
  url: https://optoscale.no/about-us/?lang=en
- group: operate
  title: ''
  type: Support
  url: https://optoscale.no/contact/?lang=en
- group: company
  title: ''
  type: Blog
  url: https://optoscale.no/news/?lang=en
- group: start
  title: ''
  type: Login
  url: https://web.optoscale.no/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optoscale.no/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://optoscale.no/cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/optoscale/
- group: other
  href: https://artifacts.apis.io/optoscale/privacy/optoscale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/optoscale-privacy-policy.yml
created: '2026-07-17'
description: Optoscale (OptoScale AS) is a Norwegian aquaculture technology company founded in 2015 in Trondheim that builds AI-powered, camera-based edge-computing monitoring for fish farming. Its Bioscope units capture real-time measurements of fish weight, biomass, sea-lice counts, welfare, behaviour and feeding, producing tens of thousands of validated measurements each day directly on the unit rather than on remote servers. Customers view trends, graphs and high-resolution imagery through the OptoScale web portal, export to Excel/CSV, and integrate the underlying data into their own analytics and farm-management systems via OptoScale's data API. OptoScale was acquired by Insight Partners in 2025.
image: https://optoscale.no/wp-content/uploads/2021/08/OptoScale-Logo-White-2.png
layout: provider
modified: '2026-10-06'
name: Optoscale
nav: Providers
network: true
overview: 'Optoscale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aquaculture, Fish Farming, Monitoring, and Computer Vision.


  Optoscale''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/optoscale/optoscale-2026-08-07T190819.png
security:
- kind: domain-security
  name: Optoscale Domain Security
  slug: optoscale-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: optoscale
tags:
- Company
- Aquaculture
- Fish Farming
- Monitoring
- Computer Vision
- Edge Computing
- Artificial Intelligence
- IoT
- Data Integration
- Salmon
website: https://optoscale.no/
---
