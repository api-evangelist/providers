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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://point.com/
- group: company
  title: ''
  type: Blog
  url: https://point.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://point.com/flex/compare
- group: start
  title: ''
  type: Login
  url: https://home.point.com/dashboard/login
- group: auth
  href: https://artifacts.apis.io/point/security/point-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/point-domain-security.yml
created: '2026-07-17'
description: Point (Point Digital Finance, Inc.) is a San Francisco fintech founded in 2015 by Eddie Lim, Eoin Matthews, and Alex Rampell that gives homeowners access to their home equity without monthly payments or income requirements. Its flagship Home Equity Investment (HEI) provides lump sums up to $600,000 in exchange for a share of a home's future appreciation over a 30-year term, alongside a HELOC product offering lines up to $750,000. Point has served more than 25,000 homeowners and facilitated over $2 billion in home equity investments, and is backed by a16z, Bloomberg Beta, and Ribbit Capital. Point is a consumer-facing platform with no public developer API; this profile was surfaced as a VC-portfolio lead and enriched with the API Evangelist pipeline (identity + domain-security probe only — no API surface found).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/point.png
layout: provider
modified: '2026-07-20'
name: Point
nav: Providers
network: true
overview: 'Point is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Home Equity, Mortgage, and Lending.


  Point''s developer surface includes engineering blog, signup flow, and 3 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.4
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
screenshot: https://apis.io/screenshots/point/point-2026-09-02T151617.png
security:
- kind: domain-security
  name: Point Domain Security
  slug: point-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: point
tags:
- Company
- Fintech
- Home Equity
- Mortgage
- Lending
- Real Estate
- Consumer Finance
- HELOC
website: https://point.com/
---
