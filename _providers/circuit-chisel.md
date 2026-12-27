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
  href: https://artifacts.apis.io/circuit-chisel/hosts/circuit-chisel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circuit-chisel-hosts.yml
- group: other
  href: https://artifacts.apis.io/circuit-chisel/vendors/circuit-chisel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circuit-chisel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/circuit-chisel/security/circuit-chisel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circuit-chisel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://circuitandchisel.com/
coverage:
  checked: '2026-10-08'
  detail: No OpenAPI or other machine‑readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.circuitandchisel.com/openapi.json
  - status: 0
    url: https://api.circuitandchisel.com/openapi.yaml
  - status: 0
    url: https://api.circuitandchisel.com/swagger.json
  - status: 0
    url: https://api.circuitandchisel.com/v1/openapi.json
  - status: 0
    url: https://api.circuitandchisel.com/api-docs
  - status: 0
    url: https://api.circuitandchisel.com/docs
  - status: 0
    url: https://api.circuitandchisel.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-08'
description: Circuit & Chisel is an AI frontier lab focused on reducing the cost of advanced models. Founded by former Stripe engineers, they offer the Unbiased platform with the Pareto model, providing high‑performance AI at significantly lower prices. Their services include API and CLI access, a credit‑based pricing model, and open benchmarks. The company aims to increase AI accessibility for all while maintaining transparency through published model cards and performance scores.
image: https://circuitandchisel.com/assets/og.png
layout: provider
modified: '2026-10-08'
name: Circuit & Chisel
nav: Providers
network: true
overview: Circuit & Chisel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Platform, CLI, Frontier AI, and Token Pricing.
random_paper: 32
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 1.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/circuit-chisel/circuit-chisel-2026-11-03T124208.png
security:
- kind: domain-security
  name: Circuit & Chisel Domain Security
  slug: circuit-chisel-domain-security
  summary_line: TLSv1.3
slug: circuit-chisel
tags:
- AI Platform
- CLI
- Frontier AI
- Token Pricing
website: https://circuitandchisel.com/
---
