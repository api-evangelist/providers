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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://audos.com/news/
- group: auth
  href: https://artifacts.apis.io/audos/security/audos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audos.com/
created: '2026-07-17'
description: Audos is a New York-based AI-native startup studio and "publishing house for everyday entrepreneurs," founded in 2024 by Henrik Werdelin and Nicholas Thorne (the team behind Prehype, BarkBox, Ro, and Managed by Q). It helps non-technical solo founders turn expertise into million-dollar AI businesses, giving them AI-powered business-building tools, up to $25,000 in funding, and paid-social distribution in exchange for a ~15% revenue share, aiming to launch startups at massive scale. Audos raised an $11.5M seed round led by True Ventures (with backing from Niklas Zennstrom) and acquired No Cap. Its product surface is a consumer/entrepreneur web platform; the api.audos.com backend is private and auth-gated, with no public developer API, documentation, or SDKs at this time.
image: https://audos.com/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: Audos
nav: Providers
network: true
overview: 'Audos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Startup Studio, Venture Studio, and Entrepreneurship.


  Audos'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audos/audos-2026-07-25T201702.png
security:
- kind: domain-security
  name: Audos Domain Security
  slug: audos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: audos
tags:
- Company
- Artificial Intelligence
- Startup Studio
- Venture Studio
- Entrepreneurship
- AI Agents
- No-Code
website: https://audos.com/
---
