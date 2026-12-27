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
- description: Sovargen API (no public documentation or contract discovered)
  name: Sovargen API
  slug: sovargen-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sovargen/hosts/sovargen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sovargen-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sovargen/security/sovargen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sovargen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sovargen.com/main?lang=ko
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite probing known hosts.
  evidence:
  - status: 404
    url: https://www.sovargen.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Sovargen is a South Korean technology company focusing on advanced research and development in semiconductor and AI solutions. It operates offices in Daejeon and Seoul, offering innovative products and services in the tech sector. The company provides contact information and corporate details on its website, emphasizing its commitment to cutting‑edge technology and industry collaboration.
layout: provider
modified: '2026-12-22'
name: Sovargen
nav: Providers
network: true
overview: Sovargen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Semiconductors, Artificial Intelligence, and South Korea.
random_paper: 29
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sovargen Domain Security
  slug: sovargen-domain-security
  summary_line: TLSv1.3
slug: sovargen
tags:
- Company
- Technology
- Semiconductors
- Artificial Intelligence
- South Korea
website: https://www.sovargen.com/main?lang=ko
---
