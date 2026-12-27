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
  href: https://artifacts.apis.io/somfy/well-known/somfy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/somfy-security.txt
- group: agent
  href: https://artifacts.apis.io/somfy/well-known/somfy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/somfy-well-known.yml
- group: other
  href: https://artifacts.apis.io/somfy/hosts/somfy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/somfy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/somfy/security/somfy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somfy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://somfy.com/
created: '2026-10-28'
description: Somfy (TaHoma / Overkiz) provides smart home solutions, including motorized controls for blinds, shutters, awnings, curtains, gates, garage doors, as well as lighting, heating, alarm, and camera integration. Through its TaHoma and Overkiz platforms, it offers a unified API for home automation, enabling developers to integrate and manage devices across its ecosystem.
layout: provider
modified: '2026-10-28'
name: Somfy (TaHoma / Overkiz)
nav: Providers
network: true
overview: Somfy (TaHoma / Overkiz) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, IoT, Home Automation, and Lighting.
random_paper: 38
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/somfy/somfy-2026-11-03T143516.png
security:
- kind: domain-security
  name: Somfy (TaHoma / Overkiz) Domain Security
  slug: somfy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: somfy
tags:
- Company
- Smart Home
- IoT
- Home Automation
- Lighting
- Security
website: https://somfy.com/
---
