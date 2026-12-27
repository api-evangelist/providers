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
- description: Paid REST/JSON sports-data API providing real-time and historical data and charting for NFL, NBA, MLB, NHL, PGA, CFB, and CBB, sold across CSV, mid-tier API, and enterprise white-label plans. Access i
  name: FTN Sports Data API
  slug: ftn-sports-data-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ftn-network/security/ftn-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ftn-network-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://ftnfantasy.com/fantasy/mlb/articles
- group: company
  title: ''
  type: Website
  url: https://ftnfantasy.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ftnfantasy.com/stats/sports-data
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ftnnetwork
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/ftn-network
created: '2026-07-17'
description: FTN Network is a New York-based sports data, analytics, and content company founded in 2020 that helps fans, fantasy players, and sports bettors make smarter decisions. FTN operates the FTN Fantasy platform (ftnfantasy.com), publishing proprietary NFL charting data, projections, DFS ownership, and betting analytics through articles, livestreams, videos, and podcasts. FTN also sells a REST/JSON sports-data API covering NFL, NBA, MLB, NHL, PGA, CFB, and CBB across CSV, mid-tier API, and enterprise white-label plans. The company went through the Techstars Sports Tech Accelerator (2022) and is backed by 11 Tribes Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ftn-network.png
layout: provider
modified: '2026-10-06'
name: FTN Network
nav: Providers
network: true
overview: 'FTN Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports Data, Fantasy Sports, Sports Betting, and Analytics.


  FTN Network''s developer surface includes engineering blog, pricing, and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ftn-network/ftn-network-2026-10-11T185730.png
security:
- kind: domain-security
  name: FTN Network Domain Security
  slug: ftn-network-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ftn-network
tags:
- Company
- Sports Data
- Fantasy Sports
- Sports Betting
- Analytics
- Data
- Sports
- Content
website: https://ftnfantasy.com/
---
