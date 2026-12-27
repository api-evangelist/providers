---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Machine Control Protocol (MCP) API providing access to trading agent data and tools.
  name: TradingAgentStack MCP
  slug: tradingagentstack-mcp
- description: TradingAgentStack API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TradingAgentStack API
  slug: tradingagentstack-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/tradingagentstack-com/plans/tradingagentstack-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradingagentstack-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tradingagentstack-com/rules/tradingagentstack-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tradingagentstack-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tradingagentstack-com/vocabulary/tradingagentstack-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradingagentstack-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tradingagentstack-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tradingagentstack-com/authentication/tradingagentstack-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradingagentstack-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tradingagentstack-com/conformance/tradingagentstack-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradingagentstack-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradingagentstack-com/llms/tradingagentstack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradingagentstack-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradingagentstack-com/mcp/tradingagentstack-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradingagentstack-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tradingagentstack-com/hosts/tradingagentstack-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradingagentstack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradingagentstack-com/vendors/tradingagentstack-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradingagentstack-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://tradingagentstack.com/guides/
- group: auth
  href: https://artifacts.apis.io/tradingagentstack-com/security/tradingagentstack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradingagentstack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradingagentstack.com/
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation is HTML guides without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://tradingagentstack.com/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TradingAgentStack provides a public platform that aggregates and scores AI trading tools, bots, agents, vaults, and copy‑trading services. It collects data from public blockchain venues and exchanges, computes performance metrics, and presents rankings, safety scores, and incident reports. The site also offers market‑data API pricing comparisons, open‑source bot listings, and a marketplace for verified AI agents. All information is sourced from publicly available data and is updated daily.
layout: provider
mcp_servers:
- description: Remote MCP server at tradingagentstack.com.
  name: TradingAgentStack MCP Server
  slug: tradingagentstack-com-mcp-yml
modified: '2026-11-26'
name: TradingAgentStack
nav: Providers
network: true
overview: 'TradingAgentStack is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Bots, Market Data, and Rankings.


  The TradingAgentStack catalog on APIs.io includes 1 Spectral governance ruleset.


  TradingAgentStack''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: TradingAgentStack Plans Pricing
  plan_count: 6
  slug: tradingagentstack-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: TradingAgentStack API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: tradingagentstack-com-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 20.6
      score: 16.9
      weight: 0.15
    base: 22.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.63
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.8
    catalog_earned_first_party: 12.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.2
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TradingAgentStack Authentication
  slug: tradingagentstack-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TradingAgentStack Domain Security
  slug: tradingagentstack-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradingagentstack-com
tags:
- Artificial Intelligence
- Trading
- Bots
- Market Data
- Rankings
website: https://tradingagentstack.com/
---
