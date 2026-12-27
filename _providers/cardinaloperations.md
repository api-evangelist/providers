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
- description: API for Cardinal Operations' platform providing decision‑making services.
  name: Cardinal Operations API
  slug: cardinal-operations-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cardinaloperations/hosts/cardinaloperations-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardinaloperations-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cardinaloperations/security/cardinaloperations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardinaloperations-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardopt.com
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found at the known host cardopt.com.
  evidence:
  - status: 404
    url: https://cardopt.com/openapi.json
  - status: 404
    url: https://cardopt.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cardinaloperations is a technology company that provides industrial decision‑making solutions for enterprises, including income management, inventory optimization, intelligent warehousing, transportation optimization, production scheduling, and location analytics. The firm offers a full‑chain of technical services to support retail, logistics, manufacturing, finance, and other sectors, aiming to improve operational efficiency through data‑driven insights and automation.
layout: provider
modified: '2026-10-07'
name: Cardinaloperations
nav: Providers
network: true
overview: Cardinaloperations is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 2
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 6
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
  previous_composite: 2.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cardinaloperations Domain Security
  slug: cardinaloperations-domain-security
  summary_line: DNSSEC
slug: cardinaloperations
tags:
- Company
website: https://cardopt.com
---
