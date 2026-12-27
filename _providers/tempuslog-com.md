---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for TempusLog time‑tracking service. Provides endpoints for retrieving user info, workspaces and time entries.
  name: TempusLog API
  slug: tempuslog-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/tempuslog-com/plans/tempuslog-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tempuslog-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tempuslog-com/well-known/tempuslog-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tempuslog-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tempuslog-com/hosts/tempuslog-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tempuslog-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tempuslog.com/terms
- group: operate
  title: ''
  type: Support
  url: https://tempuslog.com/help
- group: auth
  title: ''
  type: Security
  url: https://tempuslog.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tempuslog.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tempuslog.com/pricing
- group: start
  title: ''
  type: Login
  url: https://tempuslog.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tempuslog.com/developers
- group: auth
  href: https://artifacts.apis.io/tempuslog-com/security/tempuslog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempuslog-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempuslog.com/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI or other machine‑readable contract is published; attempts to fetch https://tempuslog.com/api/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://tempuslog.com/api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TempusLog provides a free time‑tracking solution for teams, allowing users to start timers, add time entries after the fact, view weekly calendars, and generate client‑friendly reports. The service is offered without seat limits, making it suitable for small businesses and larger organizations alike. It emphasizes simplicity, transparency, and collaborative work tracking.
image: https://tempuslog.com/opengraph-image-pwu6ef?202b6f3fd23402f3
json_schemas:
- name: PatchWWorkspaceEntriesIdRequest
  property_count: 9
  slug: tempuslog-com-patch-wworkspace-entries-id-request
- name: PostApiWWsEntriesRequest
  property_count: 5
  slug: tempuslog-com-post-api-wws-entries-request
- name: PostWWorkspaceEntriesRequest
  property_count: 11
  slug: tempuslog-com-post-wworkspace-entries-request
- name: PostWWorkspaceProjectsIdTasksRequest
  property_count: 1
  slug: tempuslog-com-post-wworkspace-projects-id-tasks-request
- name: PostWWorkspaceProjectsRequest
  property_count: 4
  slug: tempuslog-com-post-wworkspace-projects-request
jsonld:
- class_count: 5
  name: Tempuslog Com Context
  property_count: 15
  slug: tempuslog-com-context
layout: provider
modified: '2026-11-26'
name: TempusLog
nav: Providers
network: true
overview: 'TempusLog is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking and Data Import.


  The TempusLog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TempusLog''s developer surface includes support, pricing, and 10 more developer resources.'
plans:
- name: TempusLog Plans Pricing
  plan_count: 1
  slug: tempuslog-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TempusLog API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 1
  slug: tempuslog-com-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.5
    catalog_earned_first_party: 8.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 19.4
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 29.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TempusLog Domain Security
  slug: tempuslog-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tempuslog-com
tags:
- Time Tracking
- Data Import
website: https://tempuslog.com/
---
