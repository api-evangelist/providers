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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/coinfuty-com/llms/coinfuty-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinfuty-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coinfuty-com/mcp/coinfuty-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coinfuty-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coinfuty-com/well-known/coinfuty-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinfuty-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinfuty-com/hosts/coinfuty-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinfuty-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coinfuty-com/vendors/coinfuty-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinfuty-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.coinfuty.com/coin/TRUST/overview
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coinfuty.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coinfuty
- group: auth
  href: https://artifacts.apis.io/coinfuty-com/security/coinfuty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinfuty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinfuty.com/
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://api.coinfuty.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Coinfuty is an independent crypto derivatives analytics platform providing live futures market data including open interest, funding rates, long/short ratios, volume and liquidations across major exchanges. It offers real-time insights for traders and researchers, aggregating data from multiple sources to deliver comprehensive market analytics.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coinfuty.com.
  name: Coinfuty MCP Server
  slug: coinfuty-com-mcp-yml
modified: '2026-11-04'
name: Coinfuty
nav: Providers
network: true
overview: Coinfuty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Crypto Futures, Market Data, Open Interest, Funding Rates, and Liquidations.
random_paper: 5
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 20.6
      score: 10.0
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 4.8
  previous_composite: 8.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinfuty-com/coinfuty-com-2026-12-08T200528.png
security:
- kind: domain-security
  name: Coinfuty Domain Security
  slug: coinfuty-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coinfuty-com
tags:
- Crypto Futures
- Market Data
- Open Interest
- Funding Rates
- Liquidations
- Indicators
website: https://coinfuty.com/
---
