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
  url: https://www.astroforge.com/
- group: company
  title: ''
  type: Blog
  url: https://www.astroforge.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.astroforge.com/contact-us
- group: auth
  href: https://artifacts.apis.io/astroforge/security/astroforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astroforge-domain-security.yml
created: '2026-07-17'
description: AstroForge is a commercial space startup founded in 2022 and based in Huntington Beach, California, focused on asteroid mining and the in-space extraction and refining of platinum group metals and other critical minerals. Backed by Initialized Capital and a Y Combinator alum, the company designs low-cost, autonomous, replicable interplanetary spacecraft to prospect and mine near-Earth asteroids, with its DeepSpace-2 mission targeting the first commercial rendezvous with a body outside Earth's gravity well. AstroForge does not currently publish a public developer API, SDK, or documentation surface; this API Evangelist profile tracks the company as a frontier-tech lead and will be enriched further if and when a developer program appears.
image: https://framerusercontent.com/images/BWDk7FjQx2DO6Y4A5zuHP34k.png
layout: provider
modified: '2026-07-18'
name: AstroForge
nav: Providers
network: true
overview: 'AstroForge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Space, Asteroid Mining, and Space Mining.


  AstroForge''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 6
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
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/astroforge/astroforge-2026-07-25T201511.png
security:
- kind: domain-security
  name: AstroForge Domain Security
  slug: astroforge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astroforge
tags:
- Company
- Frontier Tech
- Space
- Asteroid Mining
- Space Mining
- Aerospace
- Critical Minerals
- Deep Space
website: https://www.astroforge.com/
---
