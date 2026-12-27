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
- group: auth
  href: https://artifacts.apis.io/kyten-technologies/security/kyten-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyten-technologies-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kyten-technologies/llms/kyten-technologies-llms.txt
  title: llms.txt for Kyten Technologies
  type: LLMsTxt
  url: llms/kyten-technologies-llms.txt
- group: company
  title: ''
  type: Website
  url: https://kytentech.com
- group: company
  title: Y Combinator company profile
  type: About
  url: https://www.ycombinator.com/companies/kyten-technologies
created: '2026-07-17'
description: Kyten Technologies is a Seattle, Washington hardware manufacturing startup building a factory to produce custom aerospace-grade battery packs. The founders spent six years at Starlink, where they put more than 5,000 battery packs into space, and are now bringing rapid development and volume production of aerospace-grade battery packs to the wider industry. The company positions itself against a legacy supply chain that cannot keep up with the 100,000+ drones, submarines, and satellites being built in the United States. Kyten Technologies is a Y Combinator Winter 2026 company, classified under Industrials / Manufacturing and Robotics, and was an early-stage two-person team at the time of profiling. As a hardware manufacturer it publishes no public API, developer portal, or machine-readable API artifacts; this profile is maintained in the API Evangelist network as a company record.
image: https://bookface-images.s3.amazonaws.com/small_logos/966b1340bdeb6a7d80ba3f1c34c89a62f57a4bff.png
layout: provider
modified: '2026-07-19'
name: Kyten Technologies
nav: Providers
network: true
overview: Kyten Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Manufacturing, Aerospace, and Batteries.
random_paper: 4
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.98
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
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyten-technologies/kyten-technologies-2026-10-11T190913.png
security:
- kind: domain-security
  name: Kyten Technologies Domain Security
  slug: kyten-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kyten-technologies
tags:
- Company
- Hardware
- Manufacturing
- Aerospace
- Batteries
- Energy Storage
- Robotics
- Industrial
- Drones
- Satellite
website: https://kytentech.com
---
