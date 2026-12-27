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
- description: API for Inner Logic platform (no public machine‑readable contract discovered)
  name: Inner Logic API
  slug: inner-logic-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/inner-logic/hosts/inner-logic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inner-logic-hosts.yml
- group: other
  href: https://artifacts.apis.io/inner-logic/vendors/inner-logic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inner-logic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inner-logic/security/inner-logic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inner-logic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://innerlogic.io/
coverage:
  checked: '2026-12-17'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite probing known hosts.
  evidence:
  - status: no-response
    url: https://api.innerlogic.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Inner Logic provides a development infrastructure platform for creating next‑generation procedural medical devices, including orthopedic implants, heart valves, and surgical robots. Their platform enables rapid iteration, compliance support, and integration of advanced manufacturing processes, aiming to accelerate innovation in the med‑tech industry.
image: https://innerlogic.io/assets/favicon-192.png
layout: provider
modified: '2026-12-17'
name: Inner Logic
nav: Providers
network: true
overview: Inner Logic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Technology, Platform, Development, and Innovation.
random_paper: 31
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 12.1
      score: 2.2
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.23
  coverage:
    artifact_dirs: 6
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
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Inner Logic Domain Security
  slug: inner-logic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: inner-logic
tags:
- Company
- Medical Technology
- Platform
- Development
- Innovation
website: https://innerlogic.io/
---
