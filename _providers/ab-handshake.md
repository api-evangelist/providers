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
- description: Public API documentation not publicly available.
  name: AB Handshake API
  slug: ab-handshake-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ab-handshake/hosts/ab-handshake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ab-handshake-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ab-handshake/security/ab-handshake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ab-handshake-domain-security.yml
coverage:
  checked: '2026-11-29'
  detail: The provider's website contains no public API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://abhandshake.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: AB Handshake protects telcos, businesses and regulators from voice and SMS fraud in real time, stopping fraudulent calls and messages before they connect. The platform provides real‑time detection, analytics, and mitigation tools to safeguard communications infrastructure and end‑users from fraudulent activity, ensuring service integrity and reducing revenue loss.
layout: provider
modified: '2026-11-29'
name: AB Handshake
nav: Providers
network: true
overview: AB Handshake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, Telecommunications, Real-Time Analytics, and API Platform.
random_paper: 15
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.59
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
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AB Handshake Domain Security
  slug: ab-handshake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ab-handshake
tags:
- Company
- Fraud Prevention
- Telecommunications
- Real-Time Analytics
- API Platform
---
