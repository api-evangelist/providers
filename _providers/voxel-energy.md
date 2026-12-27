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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/voxel-energy/security/voxel-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voxel-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voxelenergy.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voxel-energy/
- group: other
  title: ''
  type: YCombinatorProfile
  url: https://www.ycombinator.com/companies/voxel-energy
- group: agent
  href: https://artifacts.apis.io/voxel-energy/llms/voxel-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voxel-energy-llms.txt
created: '2026-07-17'
description: Voxel Energy is a Y Combinator Winter 2026 company building energy-independent, off-grid data centers powered by on-site solar generation and second-life EV batteries over a DC microgrid architecture. Founded in 2025 by ex-Tesla engineers Casey Spencer, Max Pfeiffer, and Evan Schmidt, the San Francisco company delivers modular, prefabricated data center power systems that bypass multi-year utility interconnection queues, taking facilities from site selection to commissioning in months. Voxel Energy is an infrastructure hardware company and does not currently publish a public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voxel-energy.png
layout: provider
modified: '2026-07-21'
name: Voxel Energy
nav: Providers
network: true
overview: Voxel Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Energy, Solar Power, and Renewable Energy.
random_paper: 13
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 13.2
      score: 1.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 6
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
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voxel-energy/voxel-energy-2026-09-02T170256.png
security:
- kind: domain-security
  name: Voxel Energy Domain Security
  slug: voxel-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voxel-energy
tags:
- Company
- Data Center
- Energy
- Solar Power
- Renewable Energy
- Batteries
- Hardware
- Infrastructure
- Artificial Intelligence
website: https://www.voxelenergy.com/
---
