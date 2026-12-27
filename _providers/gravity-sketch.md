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
  href: https://artifacts.apis.io/gravity-sketch/security/gravity-sketch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravity-sketch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gravitysketch.com/
created: '2026-07-17'
description: Gravity Sketch is a 3D design and modeling application built for spatial creation, letting designers sketch, model, and iterate on concepts in virtual reality (Meta Quest, PC VR) and on tablet. It is widely used across automotive, footwear, industrial, and product design for early-stage ideation and collaborative review, backed by a cloud collaboration platform (LandingPad) for sharing and version history. The company is a creative-tools maker rather than an API-first provider; as of this enrichment pass it publishes no public developer API, OpenAPI, developer portal, or documented webhook surface. This profile was surfaced as a portfolio company of Accel, GV, and Point Nine and captures the company identity plus a live domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gravity-sketch.png
layout: provider
modified: '2026-07-19'
name: Gravity Sketch
nav: Providers
network: true
overview: Gravity Sketch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, 3D Design, Virtual Reality, and Product Design.
random_paper: 21
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 3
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
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravity-sketch/gravity-sketch-2026-07-25T220312.png
security:
- kind: domain-security
  name: Gravity Sketch Domain Security
  slug: gravity-sketch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gravity-sketch
tags:
- Company
- Design
- 3D Design
- Virtual Reality
- Product Design
- Automotive Design
- Collaboration
- Creative Tools
website: https://www.gravitysketch.com/
---
