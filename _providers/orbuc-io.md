---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://mcp.orbuc.io
  baseurl_source: declared
  description: Pay-per-call REST API for on-chain stablecoin market cap (total, per-coin, per-chain, daily aggregates) and Bitcoin institutional holdings by segment (current, daily, weekly, segment breakdown). Reque
  name: Orbuc Data API
  slug: orbuc-io-api
- description: Remote MCP server (Streamable HTTP, stateless, JSON responses) exposing read-only tools for stablecoin market cap and Bitcoin institutional holdings data. Open access with no authentication; listed in
  name: Orbuc MCP Server
  slug: orbuc-mcp-server
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/orbuc-io/rate-limits/orbuc-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbuc-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbuc-io/plans/orbuc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbuc-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orbuc-io/rules/orbuc-io-rules.yml
  title: ''
  type: Spectral
  url: rules/orbuc-io-rules.yml
- group: design
  href: https://artifacts.apis.io/orbuc-io/json-ld/orbuc-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orbuc-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/orbuc-io/vocabulary/orbuc-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbuc-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orbuc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orbuc-io/data-model/orbuc-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orbuc-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/orbuc-io/conventions/orbuc-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orbuc-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/orbuc-io/sandbox/orbuc-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orbuc-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/orbuc-io/authentication/orbuc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbuc-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/orbuc-io/lifecycle/orbuc-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orbuc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orbuc-io/errors/orbuc-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orbuc-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orbuc-io/conformance/orbuc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbuc-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/orbuc-io/mcp/orbuc-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/orbuc-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orbuc-io/mcp/orbuc-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orbuc-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/orbuc-io/hosts/orbuc-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orbuc-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/orbuc-io/integrations/orbuc-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orbuc-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orbuc-io/vendors/orbuc-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orbuc-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orbuc-io/security/orbuc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbuc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbuc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://orbuc.io/x402
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xOrbuc
- group: commercial
  title: ''
  type: Pricing
  url: https://orbuc.io/x402
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://mcp.orbuc.io/api/mcp
  - status: 200
    url: https://orbuc.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Orbuc (Orbuc Research Ltd) is an early-stage, UK-based research and investment firm dedicated to the digital asset market. It publishes an independent Digital Asset Liquidity Tracker covering stablecoin market capitalisation, sourced from on-chain totalSupply() RPC calls across tracked blockchain networks, and Bitcoin institutional holdings segmented by ETFs, public companies, governments, private companies, DeFi and exchanges/custodians, compiled from SEC EDGAR filings and public disclosures. The data is offered to AI agents through a free remote MCP server and a pay-per-call REST API settled in USDC via the x402 protocol, with API-key subscription access by request.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/nI2DmA72a4VRtcaWopuSfRV2L7W2/social-images/social-1774877364381-final_banner_image.webp
json_schemas:
- name: GetMcpOrbucApiV1HoldingsCurrentResponse
  property_count: 2
  slug: orbuc-io-get-mcp-orbuc-api-v1-holdings-current-response
- name: GetMcpOrbucV1StablecoinsMcapResponse
  property_count: 2
  slug: orbuc-io-get-mcp-orbuc-v1-stablecoins-mcap-response
- name: GetX402V1StablecoinsMcapResponse
  property_count: 2
  slug: orbuc-io-get-x402-v1-stablecoins-mcap-response
- name: PostMcpOrbucRequest
  property_count: 4
  slug: orbuc-io-post-mcp-orbuc-request
jsonld:
- class_count: 5
  name: Orbuc Io Context
  property_count: 10
  slug: orbuc-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.orbuc.io over streamable HTTP; 12 tools listed.
  name: Orbuc MCP Server
  slug: orbuc-mcp
modified: '2026-12-25'
name: Orbuc
nav: Providers
network: true
overview: 'Orbuc is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Data API, and 1 more. Tagged areas include Company, Cryptocurrency, Stablecoins, Bitcoin, and Market Data.


  The Orbuc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orbuc''s developer surface includes sandbox, authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: Orbuc Plans Pricing
  plan_count: 6
  slug: orbuc-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 8
  name: Orbuc Rate Limits
  slug: orbuc-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Orbuc API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: orbuc-io-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    base: 33.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 29.7
    discoverability: 68.3
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orbuc Authentication
  slug: orbuc-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Orbuc Domain Security
  slug: orbuc-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: orbuc-stablecoin-market-cap
  slug: orbuc-io-stablecoin-market-cap
  url: https://artifacts.apis.io/orbuc-io/skills/orbuc-io-stablecoin-market-cap.md
slug: orbuc-io
tags:
- Company
- Cryptocurrency
- Stablecoins
- Bitcoin
- Market Data
- MCP
- x402
- On-Chain Data
- Digital Assets
website: https://orbuc.io/
---
