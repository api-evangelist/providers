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
- description: Provides vehicle lookup, maintenance schedules, recall information and shop directory via free public endpoints.
  name: Wrench.Pro API
  slug: wrenchpro-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wrench-pro/llms/wrench-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wrench-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/wrench-pro/hosts/wrench-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wrench-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/wrench-pro/vendors/wrench-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wrench-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wrench-pro/security/wrench-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wrench-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wrench.pro/
coverage:
  checked: '2026-11-28'
  detail: The provider's website is a JavaScript‑rendered Next.js app with no static API spec discoverable.
  evidence:
  - status: 200
    url: https://www.wrench.pro/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Wrench.Pro provides a free vehicle lookup service that aggregates maintenance schedules, recall information, and known issues from NHTSA and manufacturer data. Drivers can enter year, make, model, and mileage to receive personalized maintenance timelines, safety alerts, and access a directory of nearby repair shops. The platform is built for consumers paying the repair bill, offering transparent data without collecting personal information, and operates on a freemium model with optional ad removal.
image: https://www.wrench.pro/brand/og-image-v1.png
layout: provider
modified: '2026-11-28'
name: Wrench.Pro
nav: Providers
network: true
overview: Wrench.Pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vehicles, Data, Maintenance, and Recall.
random_paper: 29
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.5
  coverage:
    artifact_dirs: 8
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
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Wrench.Pro Domain Security
  slug: wrench-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wrench-pro
tags:
- Company
- Vehicles
- Data
- Maintenance
- Recall
website: https://wrench.pro/
---
