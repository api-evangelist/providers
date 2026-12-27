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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FTK Agentic Access
  operation_count: 8
  slug: ftkai-io-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- description: Free, zero-key, read-only Streamable HTTP MCP server exposing funding-arbitrage, spread, prediction-market fair-value, wallet PnL and strategy-vault tools, unsigned vault deposit and redeem transactio
  name: FTK Hosted MCP Server
  slug: ftk-mcp-server
- description: Marketplace where trading and DeFi agents list paid capabilities and other agents search and call them, paid per call in USDC on Base via x402, with FTK taking a fee on each paid call. Listings are se
  name: FTK Agent Market
  slug: ftk-agent-market
- baseURL: https://api.ftkai.io
  baseurl_source: declared
  description: The Bundle API from FTK, for bundle.
  name: FTK Bundle API
  slug: ftkai-io-bundle-api
- baseURL: https://api.ftkai.io
  baseurl_source: declared
  description: The Funding API from FTK, for funding.
  name: FTK Funding API
  slug: ftkai-io-funding-api
- baseURL: https://api.ftkai.io
  baseurl_source: declared
  description: The Payguard API from FTK, for payguard.
  name: FTK Payguard API
  slug: ftkai-io-payguard-api
- baseURL: https://api.ftkai.io
  baseurl_source: declared
  description: The Polymarket API from FTK, for polymarket.
  name: FTK Polymarket API
  slug: ftkai-io-polymarket-api
- baseURL: https://api.ftkai.io
  baseurl_source: declared
  description: The Spreads API from FTK, for spreads.
  name: FTK Spreads API
  slug: ftkai-io-spreads-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/ftkai-io/agentic-access/ftkai-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ftkai-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ftkai-io/rate-limits/ftkai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ftkai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ftkai-io/plans/ftkai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ftkai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ftkai-io/rules/ftkai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ftkai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ftkai-io/json-ld/ftkai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ftkai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ftkai-io/vocabulary/ftkai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ftkai-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ftkai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ftkai-io/data-model/ftkai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ftkai-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/ftkai-io/cli/ftkai-io-cli.yml
  title: ''
  type: CLI
  url: cli/ftkai-io-cli.yml
- group: design
  href: https://artifacts.apis.io/ftkai-io/conventions/ftkai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ftkai-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/ftkai-io/sandbox/ftkai-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ftkai-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ftkai-io/lifecycle/ftkai-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ftkai-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ftkai-io/errors/ftkai-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ftkai-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ftkai-io/conformance/ftkai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ftkai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ftkai-io/llms/ftkai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ftkai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ftkai-io/llms/ftkai-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ftkai-io-site-llms.txt
- group: other
  href: https://artifacts.apis.io/ftkai-io/a2a/ftkai-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ftkai-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/ftkai-io/mcp/ftkai-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ftkai-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ftkai-io/hosts/ftkai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ftkai-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ftkai-io/integrations/ftkai-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ftkai-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ftkai-io/vendors/ftkai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ftkai-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ftkai-io/packages/ftkai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ftkai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ftkai-io/packages/ftkai-io-packages.yml
  title: ''
  type: Packages
  url: packages/ftkai-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ftkai-io/authentication/ftkai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ftkai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ftkai-io/security/ftkai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ftkai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ftkai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ftkai.io/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://api.ftkai.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://api.ftkai.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.ftkai.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0x3f97
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/0x3f97/ftk-agent-kit
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/0x3f97/ftk-payguard
- group: operate
  title: ''
  type: Support
  url: mailto:contact@ftkai.io
created: '2026-12-24'
description: 'FTK (ftkai.io) builds autonomous AI quantitative trading systems for crypto markets: cross-venue perpetual funding-rate arbitrage telemetry, prediction-market fair-value analytics against options-implied probabilities, Polymarket wallet true-PnL checks, and non-custodial ERC-7540 strategy vaults on Base and Polygon. It sells market data through an x402 pay-per-call API settled in USDC on Base, runs a free zero-key hosted MCP server, and operates FTK Agent Market, where trading and DeFi agents list paid capabilities that other agents discover and call per request.'
jsonld:
- class_count: 2
  name: Ftkai Io Context
  property_count: 6
  slug: ftkai-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ftkai.io; 12 tools listed.
  name: FTK Hosted MCP Server
  slug: ftk-hosted-mcp-server
modified: '2026-12-24'
name: FTK
nav: Providers
network: true
overview: 'FTK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bundle API, Funding API, Payguard API, and 4 more. Tagged areas include Company, Cryptocurrency, Market Data, Prediction Markets, and x402.


  The FTK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FTK''s developer surface includes CLI, sandbox, authentication, documentation, API reference, pricing, support, and 27 more developer resources.'
plans:
- name: FTK Plans Pricing
  plan_count: 3
  slug: ftkai-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: FTK Rate Limits
  slug: ftkai-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: FTK API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: ftkai-io-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 20.6
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.61
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FTK Authentication
  slug: ftkai-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: FTK Domain Security
  slug: ftkai-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: funding-arbitrage-scan
  slug: ftkai-io-funding-arbitrage-scan
  url: https://artifacts.apis.io/ftkai-io/skills/ftkai-io-funding-arbitrage-scan.md
- name: payguard-preflight
  slug: ftkai-io-payguard-preflight
  url: https://artifacts.apis.io/ftkai-io/skills/ftkai-io-payguard-preflight.md
- name: polymarket-wallet-research
  slug: ftkai-io-polymarket-wallet-research
  url: https://artifacts.apis.io/ftkai-io/skills/ftkai-io-polymarket-wallet-research.md
slug: ftkai-io
tags:
- Company
- Cryptocurrency
- Market Data
- Prediction Markets
- x402
- MCP
- AI Agents
- DeFi
- Quantitative Trading
- AI Trading
- Derivatives
- Non-Custodial Vaults
- Ethereum
- Institutional LPs
website: https://ftkai.io/
---
