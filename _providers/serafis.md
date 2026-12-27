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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/serafis/hosts/serafis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/serafis-hosts.yml
- group: other
  href: https://artifacts.apis.io/serafis/vendors/serafis-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/serafis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/serafis/security/serafis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serafis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serafis.ai
- group: start
  title: ''
  type: Login
  url: https://app.serafis.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Serafis-AI
coverage:
  checked: '2026-12-23'
  detail: The serafis.ai homepage advertises a REST API, an MCP server and Snowflake/BigQuery delivery, but every route to them is a "Request demo" Tally form; no docs host, API reference, spec or MCP endpoint is public (docs.serafis.ai and api.serafis.ai do not resolve, /docs and /pricing 404).
  evidence:
  - status: 200
    url: https://www.serafis.ai/
  - status: 404
    url: https://www.serafis.ai/docs
  - status: 404
    url: https://www.serafis.ai/llms.txt
  - status: 200
    url: https://app.serafis.ai/
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Serafis (R9A Labs Inc. DBA Serafis, a Y Combinator-backed company) builds deep intelligence for private markets, turning podcast conversations with CEOs, founders and industry experts into source-attributed, structured research on companies and themes. Its Serafis Index of curated, entity-tagged transcripts with timestamped citations is offered through a web platform, a mobile app, a REST API, an MCP server for AI agents and Snowflake/BigQuery data-warehouse delivery, all available by demo request.
image: https://serafis.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Serafis
nav: Providers
network: true
overview: Serafis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Intelligence, Private Markets, Data Platform, Research Tools, and Data Warehouse.
plans:
- name: Serafis Plans Pricing
  plan_count: 0
  slug: serafis-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Serafis Rate Limits
  slug: serafis-rate-limits
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Serafis Domain Security
  slug: serafis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serafis
tags:
- Market Intelligence
- Private Markets
- Data Platform
- Research Tools
- Data Warehouse
website: https://serafis.ai
---
