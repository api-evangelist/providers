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
- group: other
  href: https://artifacts.apis.io/luminar/hosts/luminar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luminar-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://microvision.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://microvision.com/privacy-notices/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://microvision.com/about/press
- group: other
  title: ''
  type: Leadership
  url: https://microvision.com/about/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/luminar/security/luminar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luminar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microvision.com/
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine‑readable contract was found on the provider's website.
  evidence:
  - status: 200
    url: https://microvision.com/
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: Luminar Technologies is a leading developer of lidar and perception solutions for autonomous vehicles and mobility applications. The company designs advanced sensor hardware, software processing stacks, and development tools that enable real-time 3D mapping, object detection, and navigation for automotive, industrial, security, and aerospace markets. Luminar’s products are used by OEMs, Tier‑1 suppliers, and robotics firms to accelerate safe autonomous operations and improve situational awareness across a range of environments.
layout: provider
modified: '2026-12-15'
name: Luminar Technologies
nav: Providers
network: true
overview: Luminar Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include LiDAR, Autonomous Vehicles, Perception, Sensors, and Technology.
random_paper: 0
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Luminar Technologies Domain Security
  slug: luminar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: luminar
tags:
- LiDAR
- Autonomous Vehicles
- Perception
- Sensors
- Technology
website: https://microvision.com/
---
