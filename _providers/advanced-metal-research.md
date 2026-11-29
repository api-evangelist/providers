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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/advanced-metal-research/security/advanced-metal-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advanced-metal-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advancedmetalresearch.com/
created: '2026-07-17'
description: Advanced Metal Research is a Y Combinator (Spring 2026) company based in Los Angeles building machine intelligence for American welding. The company develops American-made robotic welding cells that pair computer vision with real-time seam tracking and post-weld inspection, turning welding from a scarce manual craft into a closed-loop manufacturing system that learns from every weld as it happens. Founded in 2025 by Julian Fried, Stephen Lin, and Angus Muffatti, it targets the projected shortage of skilled welding professionals across US industrial manufacturing. The company is early-stage and hardware-focused; it does not currently publish a public developer API, SDKs, or API documentation.
image: https://advancedmetalresearch.com/amr-logo.svg
layout: provider
modified: '2026-07-17'
name: Advanced Metal Research
nav: Providers
network: true
overview: Advanced Metal Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Welding, Manufacturing, and Computer Vision.
random_paper: 0
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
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
    discoverability: 55.4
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
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advanced-metal-research/advanced-metal-research-2026-07-25T181705.png
security:
- kind: domain-security
  name: Advanced Metal Research Domain Security
  slug: advanced-metal-research-domain-security
  summary_line: TLSv1.3
slug: advanced-metal-research
tags:
- Company
- Robotics
- Welding
- Manufacturing
- Computer Vision
- Industrial Automation
- Hardware
- Machine Intelligence
- Y Combinator
website: https://advancedmetalresearch.com/
---
