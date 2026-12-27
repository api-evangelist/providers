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
  href: https://artifacts.apis.io/kwant-sh/llms/kwant-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kwant-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/kwant-sh/mcp/kwant-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kwant-sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kwant-sh/well-known/kwant-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kwant-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/kwant-sh/hosts/kwant-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kwant-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/kwant-sh/vendors/kwant-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kwant-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kwant.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kwant.sh/privacy
- group: auth
  href: https://artifacts.apis.io/kwant-sh/security/kwant-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kwant-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kwant.sh/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://kwant.sh/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kwant provides quant‑intelligence as a Model Context Protocol (MCP) service for AI agents and developers. It offers market data, technical indicators, screening, factor scoring, portfolio construction and backtesting for US and TSX equities via a single endpoint. Users obtain a free API key with $3 credit and can pay per query using card or USDC (x402). The platform emphasizes autonomous agent consumption, with tools listed via the MCP tools/list call.
image: https://kwant.sh/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at kwant.sh.
  name: Kwant MCP Server
  slug: kwant-sh-mcp-yml
modified: '2026-11-14'
name: Kwant
nav: Providers
network: true
overview: Kwant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quantitative, Finance, Artificial Intelligence, MCP, and Market Data.
random_paper: 13
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 20.6
      score: 8.5
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kwant-sh/kwant-sh-2026-12-08T223641.png
security:
- kind: domain-security
  name: Kwant Domain Security
  slug: kwant-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kwant-sh
tags:
- Quantitative
- Finance
- Artificial Intelligence
- MCP
- Market Data
website: https://kwant.sh/
---
