---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: Simple JSON API providing random numbers, dice rolls, coin flips, passwords, word descrambling, and list shuffling.
  name: Tool Chest API
  slug: tool-chest-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/toolchestco/llms/toolchestco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolchestco-llms.txt
- group: other
  href: https://artifacts.apis.io/toolchestco/hosts/toolchestco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolchestco-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolchestco/vendors/toolchestco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolchestco-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toolchestco/security/toolchestco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolchestco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolchestco.com
- group: docs
  title: ''
  type: Documentation
  url: https://toolchestco.com/#api
- group: docs
  title: ''
  type: APIReference
  url: https://toolchestco.com/#api
- group: start
  title: ''
  type: GettingStarted
  url: https://toolchestco.com/random-number-generator/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://toolchestco.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Tool Chest Co. provides a free, in‑browser suite of everyday utilities—including random number generation, dice rolling, coin flipping, password creation, word descrambling, and list shuffling—exposed via a simple JSON API. All endpoints are public, require no authentication, and are served by toolchestco.com (the browser tools run locally; the JSON API runs server-side), making them ideal for developers, AI agents, and casual users alike. The service is hosted at toolchestco.com and offers clear documentation, example calls, and a machine‑readable llms.txt guide.
layout: provider
modified: '2026-11-25'
name: Tool Chest Co.
nav: Providers
network: true
overview: 'Tool Chest Co. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Utilities, Random, and Free.


  Tool Chest Co.''s developer surface includes documentation, API reference, getting-started guide, and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 9.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.45
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 19.8
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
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
  name: Tool Chest Co. Domain Security
  slug: toolchestco-domain-security
  summary_line: TLSv1.3 · HSTS
slug: toolchestco
tags:
- Company
- Utilities
- Random
- Free
website: https://toolchestco.com
---
