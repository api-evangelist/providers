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
api_count: 1
apis:
- description: VIN Decoder API provides vehicle specification data via VIN lookup.
  name: VIN Decoder API
  slug: vin-decoder-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/dataone-software/hosts/dataone-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataone-software-hosts.yml
- group: auth
  href: https://artifacts.apis.io/dataone-software/security/dataone-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataone-software-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: Provider docs list API products but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://www.dataonesoftware.com/web-services-vin-decoder-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DataOne Software provides industry‑leading VIN decoding and automotive data solutions, offering APIs for vehicle specifications, VIN lookup, OEM build data, vehicle images, and related services to support insurance, dealership, and mobility applications. Founded in 1999, the company serves automotive, insurance, and technology clients with comprehensive vehicle data across the United States and globally.
layout: provider
modified: '2026-11-30'
name: DataOne Software
nav: Providers
network: true
overview: DataOne Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Data, VIN Decoding, and Insurance.
random_paper: 12
score:
  band: minimal
  composite: 2.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.27
  coverage:
    artifact_dirs: 7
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
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DataOne Software Domain Security
  slug: dataone-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dataone-software
tags:
- Automotive
- Data
- VIN Decoding
- Insurance
---
