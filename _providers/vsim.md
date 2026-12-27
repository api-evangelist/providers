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
  type: Website
  url: https://v-sim.co.uk/
- group: operate
  title: ''
  type: Support
  url: https://v-sim.co.uk/contact
- group: auth
  href: https://artifacts.apis.io/vsim/security/vsim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vsim-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vsim/llms/vsim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vsim-llms.txt
created: '2026-07-17'
description: Vsim (Vsim Technology Ltd) is a Manchester, UK physics-simulation startup founded in 2022 by ex-NVIDIA simulation engineers Michelle Lu (CEO) and Kier Storey (CTO). The company builds a next-generation physics simulation platform and an end-to-end reinforcement-learning training framework for robotics, reporting up to 100x training performance speed-ups over existing solutions, with applications across robotics, AI, visual effects, aerodynamics, gaming, and e-commerce. Vsim raised a $21.5M seed round led by EQT Ventures (total ~$24M). It does not currently publish a public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vsim.png
layout: provider
modified: '2026-07-21'
name: Vsim
nav: Providers
network: true
overview: 'Vsim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Physics Simulation, and Reinforcement Learning.


  Vsim''s developer surface includes support and 3 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/vsim/vsim-2026-09-02T170319.png
security:
- kind: domain-security
  name: Vsim Domain Security
  slug: vsim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vsim
tags:
- Company
- Artificial Intelligence
- Robotics
- Physics Simulation
- Reinforcement Learning
- Simulation
- United Kingdom
website: https://v-sim.co.uk/
---
