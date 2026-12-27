---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: x402Pulse Agentic Access
  operation_count: 55
  slug: x402pulse-dev-agentic-access
  summary_line: 55 operations
api_count: 1
apis:
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: Trending topics and sudden spikes of public interest from Wikipedia pageviews, any topic's attention history, and the prediction markets they touch.
  name: x402Pulse Attention API
  slug: x402pulse-dev-attention-api
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: Drug safety and signals, recalls, labels, approvals and shortages, plus hospital scorecards and rankings.
  name: x402Pulse Health API
  slug: x402pulse-dev-health-api
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: Prices, U.S. inventories and supply, hedge-fund positioning, and oil prediction markets with smart money.
  name: x402Pulse Oil API
  slug: x402pulse-dev-oil-api
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: Stock trades by members of Congress with how each stock moved since, member profiles and holdings, federal contracts, lobbying, PAC donations, revolving-door lobbyists and bills linked to all of it.
  name: x402Pulse Politics & money API
  slug: x402pulse-dev-politics-money-api
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: Who is actually good at prediction markets, what they hold, and where skilled money disagrees with the odds.
  name: x402Pulse Prediction markets API
  slug: x402pulse-dev-prediction-markets-api
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: '30-day pass: unlimited calls within fair use, plus an MCP server.'
  name: x402Pulse Pro API
  slug: x402pulse-dev-pro-api
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: Trip delay-risk checks, live FAA airport delays and ground stops, decoded airport weather and forecasts worldwide, weather forecasts for any place, State Department advisories and official exchange ra
  name: x402Pulse Travel API
  slug: x402pulse-dev-travel-api
- baseURL: https://www.x402pulse.dev
  baseurl_source: declared
  description: Company briefs from SEC filings, insider buying and selling, daily prices, off-exchange volume, top shareholders and hedge-fund moves, plus the Treasury yield curve.
  name: x402Pulse Wall Street API
  slug: x402pulse-dev-wall-street-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/x402pulse-dev/capabilities/x402pulse-dev-capability-edges.yml
  title: x402Pulse Business Capability Map
  type: CapabilityMap
  url: capabilities/x402pulse-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/x402pulse-dev/agentic-access/x402pulse-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/x402pulse-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/x402pulse-dev/rules/x402pulse-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/x402pulse-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/x402pulse-dev/vocabulary/x402pulse-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/x402pulse-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/x402pulse-dev/errors/x402pulse-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/x402pulse-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/x402pulse-dev/conformance/x402pulse-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/x402pulse-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/x402pulse-dev/llms/x402pulse-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/x402pulse-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/x402pulse-dev/a2a/x402pulse-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/x402pulse-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/x402pulse-dev/mcp/x402pulse-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/x402pulse-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/x402pulse-dev/hosts/x402pulse-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/x402pulse-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/x402pulse-dev/vendors/x402pulse-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/x402pulse-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/x402pulse-dev/authentication/x402pulse-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/x402pulse-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/x402pulse-dev/security/x402pulse-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/x402pulse-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.x402pulse.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.x402pulse.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.x402.org
- group: docs
  title: ''
  type: APIReference
  url: https://www.x402pulse.dev/catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.x402pulse.dev/try
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/x402-foundation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.x402pulse.dev/pro
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/x402pulse/workspace
created: '2026-11-28'
description: 'x402pulse-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at www.x402pulse.dev.
  name: x402Pulse MCP Server
  slug: x402pulse-dev-mcp-yml
modified: '2026-11-28'
name: x402Pulse
nav: Providers
network: true
overview: 'x402Pulse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Attention API, Health API, Oil API, and 5 more. Tagged areas include Data API, AI Agents, Market Data, Health Data, and Travel Data.


  The x402Pulse catalog on APIs.io includes 1 Spectral governance ruleset.


  x402Pulse''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 16 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: x402Pulse API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: x402pulse-dev-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 36.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 58.7
    developer_ergonomics: 51.2
    discoverability: 63.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: x402Pulse Authentication
  slug: x402pulse-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: x402Pulse Domain Security
  slug: x402pulse-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: x402pulse-dev
tags:
- Data API
- AI Agents
- Market Data
- Health Data
- Travel Data
- Pay-per-call
- Developer Tools
- Financial Data
website: https://www.x402pulse.dev/
---
