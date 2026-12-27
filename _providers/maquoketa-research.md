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
- group: company
  title: ''
  type: Website
  url: https://www.maquoketa.net
- group: company
  title: ''
  type: About
  url: https://www.maquoketa.net/about
- group: other
  title: ''
  type: Products
  url: https://www.maquoketa.net/products
- group: operate
  title: ''
  type: Contact
  url: https://www.maquoketa.net/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.maquoketa.net/waitlist
- group: auth
  href: https://artifacts.apis.io/maquoketa-research/security/maquoketa-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maquoketa-research-domain-security.yml
created: '2026-07-17'
description: Maquoketa Research is a defense-technology startup (Y Combinator, Spring 2026) building autonomous terminal-guidance systems for one-way attack drones. Its platform-agnostic guidance modules add custom computer-vision object tracking to low-cost FPV drone hardware, raising strike success rates from under 25% to roughly 80% while maintaining target lock through GPS jamming and signal loss. Founded in 2025 and based in San Francisco, the five-person team ships hardware modules (product lines include GCS, Magpie, Odin, and TGS) that integrate with existing drone flight controllers rather than a public developer API. This profile was surfaced as a Y Combinator portfolio company and enriched from the company's public website; it currently exposes no public API, SDK, or developer platform surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maquoketa-research.png
layout: provider
modified: '2026-07-20'
name: Maquoketa Research
nav: Providers
network: true
overview: 'Maquoketa Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Drones, Autonomous Systems, and Guidance Systems.


  Maquoketa Research''s developer surface includes signup flow and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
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
screenshot: https://apis.io/screenshots/maquoketa-research/maquoketa-research-2026-07-25T230127.png
security:
- kind: domain-security
  name: Maquoketa Research Domain Security
  slug: maquoketa-research-domain-security
  summary_line: TLSv1.3 · HSTS
slug: maquoketa-research
tags:
- Company
- Defense
- Drones
- Autonomous Systems
- Guidance Systems
- Computer Vision
- Hardware
- Aerospace
- Y Combinator
website: https://www.maquoketa.net
---
