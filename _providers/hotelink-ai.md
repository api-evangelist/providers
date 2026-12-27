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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hotelink-ai/llms/hotelink-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotelink-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hotelink-ai/well-known/hotelink-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotelink-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotelink-ai/hosts/hotelink-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotelink-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotelink-ai/vendors/hotelink-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotelink-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hotelink-ai/security/hotelink-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelink-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotelink.ai/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI or other machine‑readable contract discovered at the API host.
  evidence:
  - status: 0
    url: https://api.hotelink.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: hotelink provides a data platform that connects independent hotels' PMS, POS, sales, operations and revenue systems into a unified warehouse. The platform offers AI‑driven insights, briefings and recommendations directly within the hotel’s existing AI assistant, enabling teams to make data‑backed decisions without manual data aggregation. It supports read‑only integrations, automated reporting, and actionable recommendations to improve occupancy, ADR and overall performance.
image: https://hotelink.ai/og-hotelink-v2.jpg
layout: provider
modified: '2026-11-11'
name: hotelink
nav: Providers
network: true
overview: hotelink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hotels, Data Platform, Hospitality, Artificial Intelligence, and Integration.
random_paper: 29
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotelink-ai/hotelink-ai-2026-12-08T215112.png
security:
- kind: domain-security
  name: hotelink Domain Security
  slug: hotelink-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hotelink-ai
tags:
- Hotels
- Data Platform
- Hospitality
- Artificial Intelligence
- Integration
website: https://hotelink.ai/
---
