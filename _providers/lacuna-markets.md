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
  href: https://artifacts.apis.io/lacuna-markets/mcp/lacuna-markets-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lacuna-markets-mcp.yml
- group: other
  href: https://artifacts.apis.io/lacuna-markets/hosts/lacuna-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lacuna-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/lacuna-markets/vendors/lacuna-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lacuna-markets-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lacuna.markets/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.lacuna.markets/docs
- group: auth
  href: https://artifacts.apis.io/lacuna-markets/security/lacuna-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lacuna-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lacuna.markets/
coverage:
  checked: '2026-11-14'
  detail: Provider documentation at https://mcp.lacuna.markets/docs is markdown without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://mcp.lacuna.markets/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Lacuna provides a free, read‑only Prediction Market Intelligence (MCP) service that aggregates Polymarket data and presents it via AI‑friendly tools. Users can query market rules, live order‑book depth, fees, whale activity and price movements without needing an account or API keys. The platform supports Claude, ChatGPT, Hermes, OpenClaw and other AI agents via a simple HTTP endpoint, and offers a Pro tier for advanced monitoring and alerts.
image: https://lacuna.markets/shots/book.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lacuna.markets.
  name: Lacuna MCP Server
  slug: lacuna-markets-mcp-yml
modified: '2026-11-14'
name: Lacuna
nav: Providers
network: true
overview: 'Lacuna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Prediction-Market, Polymarket, and MCP.


  Lacuna''s developer surface includes documentation and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lacuna-markets/lacuna-markets-2026-12-08T223816.png
security:
- kind: domain-security
  name: Lacuna Domain Security
  slug: lacuna-markets-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lacuna-markets
tags:
- Company
- Artificial Intelligence
- Prediction-Market
- Polymarket
- MCP
- Free
website: https://lacuna.markets/
---
