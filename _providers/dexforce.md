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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/dexforce/hosts/dexforce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dexforce-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://dexforce.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dexforce.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://dexforce.com/resources/media
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dexforce.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DexForce
- group: auth
  href: https://artifacts.apis.io/dexforce/security/dexforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexforce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dexforce.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dexforce/EmbodiChain
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are served as JavaScript-rendered HTML, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.dexforce.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Dexforce, also known as 跨维智能, is a high‑tech enterprise founded in 2021 that develops generative world‑model driven embodied intelligence solutions. It builds robot embodiment platforms, 3D vision sensors, and AI‑powered data‑model pipelines for retail, cultural tourism, and industrial automation, offering products such as DexSense cameras, PickWiz visual guidance, and the W1 humanoid robot.
layout: provider
modified: '2026-11-30'
name: Dexforce
nav: Providers
network: true
overview: 'Dexforce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Embodied Intelligence, and Vision Sensors.


  Dexforce''s developer surface includes documentation and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dexforce/dexforce-2026-12-08T202221.png
security:
- kind: domain-security
  name: Dexforce Domain Security
  slug: dexforce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: dexforce
tags:
- Company
- Robotics
- Artificial Intelligence
- Embodied Intelligence
- Vision Sensors
website: https://dexforce.com
---
