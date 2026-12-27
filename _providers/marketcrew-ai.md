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
    agent_skills: documented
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI‑powered stock market analysis service
  name: MarketCrew API
  slug: marketcrew-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/marketcrew-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/marketcrew-ai/llms/marketcrew-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketcrew-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketcrew-ai/mcp/marketcrew-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marketcrew-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/marketcrew-ai/hosts/marketcrew-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketcrew-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketcrew-ai/vendors/marketcrew-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketcrew-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://marketcrew.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://marketcrew.ai/markets/stock/TEAM
- group: auth
  href: https://artifacts.apis.io/marketcrew-ai/security/marketcrew-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketcrew-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketcrew.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketcrew.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketcrew.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://marketcrew.ai/support
coverage:
  checked: '2026-11-18'
  detail: OpenAPI spec at https://marketcrew.ai/openapi.json does not belong to MarketCrew, indicating no owned contract.
  evidence:
  - status: 200
    url: https://marketcrew.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: MarketCrew provides AI‑generated market analysis, real‑time data, and trading ideas for stocks, ETFs and crypto. It offers a terminal, screeners, earnings insights and AI‑driven alerts, all for informational and educational purposes. The service is not investment advice and is operated by Khachatur Gukasyan.
layout: provider
mcp_servers:
- description: Remote MCP server at marketcrew.ai.
  name: MarketCrew MCP Server
  slug: marketcrew-ai-mcp-yml
modified: '2026-11-17'
name: MarketCrew
nav: Providers
network: true
overview: 'MarketCrew is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Market Data, and Trading.


  MarketCrew''s developer surface includes support and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 20.6
      score: 6.6
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marketcrew-ai/marketcrew-ai-2026-12-08T230143.png
security:
- kind: domain-security
  name: MarketCrew Domain Security
  slug: marketcrew-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marketcrew-ai
tags:
- Company
- Artificial Intelligence
- Finance
- Market Data
- Trading
website: https://marketcrew.ai/
---
