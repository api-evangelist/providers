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
  url: https://www.eflowtech.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eflowtech
- group: auth
  href: https://artifacts.apis.io/electroflow/security/electroflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electroflow-domain-security.yml
created: '2026-07-17'
description: Electroflow Technologies is a United States deep-tech company (founded 2023, headquartered in San Bruno, California) developing an electrochemical direct lithium extraction (DLE) process that pulls lithium from dilute North American brines containing under 200ppm lithium using renewable electricity and minimal chemicals. Its cell uses anodes that absorb lithium ions from brine on one pass and release them into a carbonate solution on the reverse pass, producing battery-grade lithium carbonate that is reacted with iron and phosphate to make lithium iron phosphate (LFP) cathode powder domestically — a three-step route versus the traditional ten-step process, targeting LFP material at roughly 40% below Chinese producers. The company raised a $10M seed round in October 2025 led by Union Square Ventures with Voyager Ventures, Fifty Years, and Harpoon Ventures, and counts Breakthrough Energy among its backers. Electroflow is a hardware and battery-materials company; it publishes no
  public API, SDK, or developer documentation, so this profile carries identity and domain-security signal only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/electroflow.png
layout: provider
modified: '2026-07-19'
name: Electroflow
nav: Providers
network: true
overview: Electroflow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Battery Materials, Lithium, and Clean Technology.
random_paper: 30
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.85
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/electroflow/electroflow-2026-07-25T213106.png
security:
- kind: domain-security
  name: Electroflow Domain Security
  slug: electroflow-domain-security
  summary_line: TLSv1.3 · HSTS
slug: electroflow
tags:
- Company
- Energy
- Battery Materials
- Lithium
- Clean Technology
- Manufacturing
- Climate Tech
website: https://www.eflowtech.com
---
