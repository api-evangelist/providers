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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lunewave/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/lunewave/hosts/lunewave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lunewave-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lunewave/security/lunewave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunewave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lunewave.com/
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine-readable contract discovered on lunewave.com or api.lunewave.com.
  evidence:
  - status: 404
    url: https://lunewave.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Lunewave Inc. develops and sells antenna and sensor technology, including Luneburg lens radar sensors, custom lens antennas, and passive RF sensing solutions. Its products target automotive and mobility applications such as ADAS and autonomous vehicles, as well as telecommunications, 5G, construction, mining, agriculture, aerospace, defense, robotics, and drones. The company leverages millimeter‑wave and microwave designs and additive manufacturing to provide high‑resolution, long‑range detection and high‑performance antenna capabilities.
image: https://lunewave.com/wp-content/uploads/2018/08/Car_with_rings.png
layout: provider
modified: '2026-12-15'
name: Lunewave
nav: Providers
network: true
overview: Lunewave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive Radar, Luneburg Lens Antennas, Passive RF Sensing, Telecommunications, and Robotics.
random_paper: 31
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.88
      facet: regulatory
      mean: 20.4
      score: 1.2
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.2
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lunewave Domain Security
  slug: lunewave-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lunewave
tags:
- Automotive Radar
- Luneburg Lens Antennas
- Passive RF Sensing
- Telecommunications
- Robotics
- Drones
- Aerospace and Defense
- Construction
website: https://lunewave.com/
---
