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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/firmfax-com/mcp/firmfax-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firmfax-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/firmfax-com/hosts/firmfax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmfax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/firmfax-com/vendors/firmfax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firmfax-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firmfax.com/privacy/
- group: auth
  href: https://artifacts.apis.io/firmfax-com/security/firmfax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmfax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmfax.com/
coverage:
  checked: '2026-11-08'
  detail: The provider only offers a JSON-RPC MCP endpoint which requires POST, yielding no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 405
    url: https://firmfax.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FirmFax provides independent scoring and comparison of prop firm rules, pricing, platforms, and discounts across forex, futures, and crypto markets. It aggregates trader‑review reputation data, offers detailed account size calculators, and tracks rule changes to help traders choose the best prop‑firm for their needs.
image: https://firmfax.com/og/site.png
layout: provider
mcp_servers:
- description: Remote MCP server at firmfax.com.
  name: FirmFax MCP Server
  slug: firmfax-com-mcp-yml
modified: '2026-11-08'
name: FirmFax
nav: Providers
network: true
overview: FirmFax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Prop Trading, Comparison, Discounts, Research, and Scores.
random_paper: 33
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.4
      facet: regulatory
      mean: 20.6
      score: 4.6
      weight: 0.15
    base: 6.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.47
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FirmFax Domain Security
  slug: firmfax-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: firmfax-com
tags:
- Prop Trading
- Comparison
- Discounts
- Research
- Scores
- Market Data
website: https://firmfax.com/
---
