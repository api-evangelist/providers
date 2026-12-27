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
  href: https://artifacts.apis.io/resilient-power-systems/security/resilient-power-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resilient-power-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resilientpower.com/
created: '2026-07-17'
description: Resilient Power Systems is a power-electronics hardware company known for solid-state and medium-voltage power distribution and conversion systems, including solid-state transformers for grid, EV fast-charging, and industrial applications. The company was surfaced as a Techstars portfolio company. As of this enrichment pass its web presence (resilientpower.com) has moved and now redirects to Eaton, following acquisition; the company publishes no developer portal, API, documentation, SDKs, or other API-consumable surface, so this profile is identity-only. Enrichment probes confirmed the redirect and captured live domain-security posture for the remaining host.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resilient-power-systems.png
layout: provider
modified: '2026-07-20'
name: Resilient Power Systems
nav: Providers
network: true
overview: Resilient Power Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Power Electronics, Energy, Hardware, and EV Charging.
random_paper: 14
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 13.2
      score: 1.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 2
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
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
  name: Resilient Power Systems Domain Security
  slug: resilient-power-systems-domain-security
  summary_line: no transport/DNS hardening detected
slug: resilient-power-systems
tags:
- Company
- Power Electronics
- Energy
- Hardware
- EV Charging
- Electrical Grid
- Manufacturing
website: https://resilientpower.com/
---
