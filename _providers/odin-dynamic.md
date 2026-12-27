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
- group: agent
  href: https://artifacts.apis.io/odin-dynamic/llms/odin-dynamic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odin-dynamic-llms.txt
- group: other
  href: https://artifacts.apis.io/odin-dynamic/hosts/odin-dynamic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/odin-dynamic-hosts.yml
- group: other
  href: https://artifacts.apis.io/odin-dynamic/vendors/odin-dynamic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/odin-dynamic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/odin-dynamic/security/odin-dynamic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odin-dynamic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odindynamics.ai/
coverage:
  checked: '2026-12-23'
  detail: Odin Dynamics builds physical unmanned undersea and surface vehicles; its single-page site (sitemap lists only the homepage) and its llms.txt name only the launch news, Lever job listings and an email contact, with no developer docs, API host or SDK.
  evidence:
  - status: 200
    url: https://odindynamics.ai/
  - status: 200
    url: https://odindynamics.ai/llms.txt
  - status: 200
    url: https://odindynamics.ai/sitemap.xml
  - status: 404
    url: https://odindynamics.ai/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Odin Dynamics is a Torrance, California defense technology company developing autonomous maritime systems: the Dolphin family of unmanned undersea vehicles (UUVs), unmanned surface vessels and expeditionary power. It emerged from stealth in November 2026 following a U.S. Department of War prototype award, backed by Freestyle VC, BlueYard Capital and Sierra Ventures. The company builds physical vehicles and publishes no public developer API, documentation or SDKs.'
image: https://odindynamics.ai/og.jpg
layout: provider
modified: '2026-12-23'
name: Odin Dynamics
nav: Providers
network: true
overview: Odin Dynamics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Maritime, Autonomous Systems, and Unmanned Underwater Vehicles.
random_paper: 12
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odin Dynamics Domain Security
  slug: odin-dynamic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: odin-dynamic
tags:
- Company
- Defense
- Maritime
- Autonomous Systems
- Unmanned Underwater Vehicles
- Robotics
website: https://odindynamics.ai/
---
