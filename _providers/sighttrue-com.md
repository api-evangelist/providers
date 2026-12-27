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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only MCP endpoint providing programmatic access to a user's stack and badge image.
  name: Sighttrue API
  slug: sighttrue-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sighttrue-com/llms/sighttrue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sighttrue-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sighttrue-com/hosts/sighttrue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sighttrue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sighttrue-com/vendors/sighttrue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sighttrue-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sighttrue-com/security/sighttrue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sighttrue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sighttrue.com/
coverage:
  checked: '2026-11-24'
  detail: Only a read‑only MCP JSON‑RPC endpoint is available, which requires POST and provides no OpenAPI spec.
  evidence:
  - status: 200
    url: https://sighttrue.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sighttrue provides a continuous monitoring service that reads open‑source package registries, tracks releases, incidents, end‑of‑life dates and other health signals for thousands of software libraries. Every four hours it redraws a dashboard showing package age, last release, bus‑factor, security‑fix timelines and incident counts, publishing the data as JSON, RSS feeds and iCal calendars. The service also offers a read‑only MCP endpoint for programmatic access to a user’s own stack and a badge image for README integration.
image: https://sighttrue.com/share.png
layout: provider
modified: '2026-11-24'
name: Sighttrue
nav: Providers
network: true
overview: Sighttrue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Open Source, Software-Health, Dashboards, and Data Feed.
random_paper: 35
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.75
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
  previous_composite: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sighttrue Domain Security
  slug: sighttrue-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sighttrue-com
tags:
- Monitoring
- Open Source
- Software-Health
- Dashboards
- Data Feed
website: https://sighttrue.com/
---
