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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reassign provides a visual daily planner API (details not publicly documented).
  name: Reassign API
  slug: reassign-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/reassign-app/well-known/reassign-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reassign-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/reassign-app/hosts/reassign-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reassign-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/reassign-app/vendors/reassign-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reassign-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reassign-app/security/reassign-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reassign-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reassign.app/
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.reassign.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Reassign is a visual daily planner built around a 24‑hour circular dial. It lets users time‑block their day by dragging activities onto the dial, syncs with Google Calendar, and offers AI‑assisted planning. The service is free, requires no credit card, and focuses on a clean, intuitive interface for personal productivity.
image: https://reassign.app/meta-img.jpg
layout: provider
modified: '2026-11-22'
name: Reassign
nav: Providers
network: true
overview: Reassign is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Planner, Calendar, Artificial Intelligence, and Free.
random_paper: 26
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.84
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reassign Domain Security
  slug: reassign-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reassign-app
tags:
- Productivity
- Planner
- Calendar
- Artificial Intelligence
- Free
website: https://reassign.app/
---
