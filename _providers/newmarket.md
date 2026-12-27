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
  href: https://artifacts.apis.io/newmarket/security/newmarket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newmarket-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/newmarket-corporation
- group: company
  title: ''
  type: Website
  url: https://www.newmarket.com
- group: company
  title: ''
  type: About
  url: https://www.newmarket.com/about
- group: company
  title: ''
  type: Investor Relations
  url: https://www.newmarket.com/investors
- group: company
  title: ''
  type: Blog
  url: https://www.newmarket.com/news/feed/
created: '2026-04-28'
description: 'NewMarket Corporation (NYSE: NEU) is a publicly traded specialty chemicals holding company headquartered in Richmond, Virginia. Through subsidiaries Afton Chemical and Ethyl Corporation, NewMarket develops petroleum additives for fuels and lubricants used worldwide.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newmarket.png
layout: provider
modified: '2026-04-28'
name: NewMarket
nav: Providers
network: true
overview: 'NewMarket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Specialty Chemicals, Petroleum Additives, Publicly Traded, and Fortune 1000.


  NewMarket''s developer surface includes engineering blog and 5 more developer resources.'
press:
- date: ''
  title: NewMarket Corporation Increases Quarterly Dividend
  url: https://www.newmarket.com/news/2025/10/newmarket-corporation-increases-quarterly-dividend-4/
- date: ''
  title: NewMarket Corporation Completes the Acquisition of Calca Solutions, LLC
  url: https://www.newmarket.com/news/2025/10/newmarket-corporation-completes-the-acquisition-of-calca-solutions-llc/
- date: ''
  title: Newmarket-Aurora MPP's motion passes for 'responsible ...
  url: https://www.newmarkettoday.ca/local-news/newmarket-aurora-mpps-motion-passes-for-responsible-use-of-ai-8758380
- date: ''
  title: NewMarket Corporation Reports First Quarter 2026 Results
  url: https://www.newmarket.com/news/2026/04/newmarket-corporation-reports-first-quarter-2026-results/
- date: ''
  title: NewMarket Corporation Schedules Conference Call and Webcast to Review Third Quarter 2025 Financial Results
  url: https://www.newmarket.com/news/2025/10/newmarket-corporation-schedules-conference-call-and-webcast-to-review-third-quarter-2025-financial-results/
- date: ''
  title: NewMarket Corporation Schedules Conference Call and Webcast to Review Fourth Quarter and Full Year 2025 Financial Results
  url: https://www.newmarket.com/news/2026/01/newmarket-corporation-schedules-conference-call-and-webcast-to-review-fourth-quarter-and-full-year-2025-financial-results/
- date: ''
  title: NewMarket Corporation Announces Quarterly Dividend
  url: https://www.newmarket.com/news/2026/04/newmarket-corporation-announces-quarterly-dividend-4/
- date: ''
  title: NewMarket Corporation Reports Fourth Quarter and Full Year 2025 Results
  url: https://www.newmarket.com/news/2026/02/newmarket-corporation-reports-fourth-quarter-and-full-year-2025-results/
random_paper: 14
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newmarket/newmarket-2026-06-20T190240.png
security:
- kind: domain-security
  name: NewMarket Domain Security
  slug: newmarket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newmarket
tags:
- Specialty Chemicals
- Petroleum Additives
- Publicly Traded
- Fortune 1000
website: https://www.newmarket.com
---
