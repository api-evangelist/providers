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
- description: Asset‑based finance platform offering data, analytics, and deal infrastructure.
  name: Cascade Debt API
  slug: cascade-debt-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cascade-debt/hosts/cascade-debt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cascade-debt-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cascade-debt/security/cascade-debt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cascade-debt-domain-security.yml
- group: company
  title: ''
  type: website
  url: https://www.cascadedebt.com
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 403
    url: https://api.cascadedebt.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: Cascade Debt provides a precision-focused asset‑based finance platform that empowers originators and investors with real‑time data, risk analytics, and integrated deal infrastructure. Their suite includes Cascade Analyst AI, a data platform, structuring and monitoring tools, and a comprehensive deal infrastructure suite, all designed to accelerate capital deployment, reduce risk, and streamline operations across the structured finance ecosystem.
layout: provider
modified: '2026-11-29'
name: Cascade Debt
nav: Providers
network: true
overview: Cascade Debt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Asset-Based Finance, Data Analytics, and Software-as-a-Service.
random_paper: 8
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cascade Debt Domain Security
  slug: cascade-debt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cascade-debt
tags:
- Company
- Finance
- Asset-Based Finance
- Data Analytics
- Software-as-a-Service
---
