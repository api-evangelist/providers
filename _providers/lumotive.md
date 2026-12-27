---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/lumotive/rate-limits/lumotive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumotive-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/lumotive/security/lumotive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumotive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumotive.com/
- group: company
  title: ''
  type: Blog
  url: https://lumotive.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://lumotive.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumotive.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://lumotive.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumotive
- group: agent
  href: https://artifacts.apis.io/lumotive/llms/lumotive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumotive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lumotive/plans/lumotive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumotive-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lumotive/privacy/lumotive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumotive-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: Lumotive markets an "Open Lidar API" for software-defined lidar, but its own announcement says the API "and its supporting hardware platform are available now to selected partners by contacting Lumotive" — the C/C++ control libraries and Python bindings ship only inside the LCM Evaluation Kit, and lumotive.com serves no developer, docs or API-reference page at all (none appears in its own page sitemap).
  evidence:
  - status: 200
    url: https://lumotive.com/press-releases/lumotive-introduces-open-lidar-api-to-accelerate-market-adoption-of-software-defined-solid-state-lidar-2-0-solutions/
  - status: 200
    url: https://lumotive.com/products/lek/
  - status: 404
    url: https://lumotive.com/developers/
  - status: 404
    url: https://lumotive.com/docs/
  - status: 404
    url: https://lumotive.com/openapi.json
  - status: 404
    url: https://lumotive.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-08-25'
description: 'Lumotive is a Seattle-based semiconductor company building programmable optics on its patented Light Control Metasurface (LCM) technology — solid-state, software-defined beam steering implemented in a standard CMOS process with no moving parts. Its products include the LM10 and LX10 LCM beam-steering chips, the LCM Evaluation Kit (LEK), the M30 iToF and NM120 3D-sensing development kits, and the M30/TX10 reference designs, applied to industrial automation, intelligent traffic systems, automotive ADAS and autonomy, defense, and optical circuit switching for AI data centers. Lumotive publishes an "Open Lidar API" — a real-time control interface for software-defined Lidar 2.0 hardware covering region-of-interest scanning, frame rate, resolution and range, plus a common point-cloud format — and ships C/C++ LCM control libraries with Python bindings alongside its evaluation kits. That interface is an embedded hardware-control API, not a public web API: no developer portal, documentation
  site, machine-readable specification, or self-service sign-up is published, and access is granted to selected partners through the Technology Access Program by contacting the company.'
image: https://lumotive.com/wp-content/uploads/2024/10/LM10-chip-1024x787.png
layout: provider
modified: '2026-08-25'
name: Lumotive
nav: Providers
network: true
overview: 'Lumotive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Photonics, LiDAR, and 3D Sensing.


  Lumotive''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Lumotive Plans Pricing
  plan_count: 0
  slug: lumotive-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Lumotive Rate Limits
  slug: lumotive-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumotive/lumotive-2026-09-02T150336.png
security:
- kind: domain-security
  name: Lumotive Domain Security
  slug: lumotive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lumotive
tags:
- Company
- Semiconductors
- Photonics
- LiDAR
- 3D Sensing
- Programmable Optics
- Beam Steering
- Robotics
- Automotive
- Industrial Automation
- Defense
- Optical Networking
- Hardware
website: https://lumotive.com/
---
