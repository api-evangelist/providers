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
- description: 'Recao docs: install the competitor-ads MCP in 60 seconds'
  name: Recao MCP
  slug: recao-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/recao-app/llms/recao-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recao-app-llms.txt
- group: other
  href: https://artifacts.apis.io/recao-app/hosts/recao-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recao-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/recao-app/vendors/recao-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recao-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/recao-app/security/recao-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recao-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recao.app/
- group: docs
  title: ''
  type: Documentation
  url: https://recao.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://recao.app/#pricing
- group: docs
  title: ''
  type: APIReference
  url: https://recao.app/api/mcp
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://recao.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: 'recao-app is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://recao.app/og.png
layout: provider
modified: '2026-11-22'
name: Recao
nav: Providers
network: true
overview: 'Recao is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Competitor Intelligence.


  Recao''s developer surface includes documentation, pricing, API reference, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 8.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recao Domain Security
  slug: recao-app-domain-security
  summary_line: no transport/DNS hardening detected
slug: recao-app
tags:
- Competitor Intelligence
website: https://recao.app/
---
