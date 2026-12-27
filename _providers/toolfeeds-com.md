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
- description: API for ToolFeeds (no public documentation discovered)
  name: ToolFeeds API
  slug: toolfeeds-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/toolfeeds-com/llms/toolfeeds-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolfeeds-com-llms.txt
- group: other
  href: https://artifacts.apis.io/toolfeeds-com/hosts/toolfeeds-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolfeeds-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolfeeds-com/vendors/toolfeeds-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolfeeds-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toolfeeds-com/security/toolfeeds-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolfeeds-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolfeeds.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found after probing known hosts and paths.
  evidence:
  - status: 530
    url: https://api.toolfeeds.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: ToolFeeds provides pay-per-call data APIs and MCP tools that autonomous agents can use without an account, subscription, or API key. The services include normalized SEC EDGAR fundamentals, ticker resolution, filing browsing, and financial metric comparison, with payment settled in USDC via the x402 protocol.
layout: provider
modified: '2026-11-26'
name: ToolFeeds
nav: Providers
network: true
overview: ToolFeeds is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pay-per-call APIs, MCP Tools, SEC EDGAR, Autonomous Agents, and Data API.
random_paper: 9
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.6
      score: 3.2
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ToolFeeds Domain Security
  slug: toolfeeds-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toolfeeds-com
tags:
- Pay-per-call APIs
- MCP Tools
- SEC EDGAR
- Autonomous Agents
- Data API
website: https://toolfeeds.com/
---
