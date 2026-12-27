---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: OpenMM Agentic Access
  operation_count: 16
  slug: openmm-io-agentic-access
  summary_line: 16 operations · 5 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Model Context Protocol server giving AI agents market data, account, trading, Cardano DEX and grid strategy tools. Runs locally over stdio from the @qbtlabs/openmm-mcp npm package with an encrypted cr
  name: OpenMM MCP Server
  slug: openmm-mcp-server
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: Account balances and information
  name: OpenMM Account API
  slug: openmm-io-account-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: Cardano DEX prices and pool discovery
  name: OpenMM Cardano API
  slug: openmm-io-cardano-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: Health check and status endpoints
  name: OpenMM Health API
  slug: openmm-io-health-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: Ticker, orderbook, and trade data
  name: OpenMM Market Data API
  slug: openmm-io-market-data-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: Order management (place, cancel, list)
  name: OpenMM Orders API
  slug: openmm-io-orders-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: Cross-exchange price comparison
  name: OpenMM Price API
  slug: openmm-io-price-api
- baseURL: http://localhost:3000/api/v1
  baseurl_source: declared
  description: Grid and other trading strategies
  name: OpenMM Strategy API
  slug: openmm-io-strategy-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/openmm-io/agentic-access/openmm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openmm-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/openmm-io/plans/openmm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openmm-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openmm-io/rules/openmm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openmm-io-rules.yml
- group: design
  href: https://artifacts.apis.io/openmm-io/json-ld/openmm-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openmm-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/openmm-io/vocabulary/openmm-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openmm-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openmm-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openmm-io/data-model/openmm-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openmm-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/openmm-io/cli/openmm-io-cli.yml
  title: ''
  type: CLI
  url: cli/openmm-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/openmm-io/changelog/openmm-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openmm-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/openmm-io/conventions/openmm-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openmm-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openmm-io/authentication/openmm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openmm-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/openmm-io/errors/openmm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openmm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openmm-io/conformance/openmm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openmm-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/openmm-io/overlays/openmm-io-openmm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openmm-io-openmm-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/openmm-io/llms/openmm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openmm-io-llms.txt
- group: build
  href: https://artifacts.apis.io/openmm-io/mcp/openmm-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/openmm-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openmm-io/mcp/openmm-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openmm-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openmm-io/well-known/openmm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openmm-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/openmm-io/hosts/openmm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openmm-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/openmm-io/integrations/openmm-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openmm-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openmm-io/vendors/openmm-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openmm-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/openmm-io/packages/openmm-io-packages.yml
  title: ''
  type: SDKs
  url: packages/openmm-io-packages.yml
- group: build
  href: https://artifacts.apis.io/openmm-io/packages/openmm-io-packages.yml
  title: ''
  type: Packages
  url: packages/openmm-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.openmm.io/
- group: auth
  href: https://artifacts.apis.io/openmm-io/security/openmm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agents.openmm.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openmm.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openmm.io/getting-started/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openmm.io/api-reference/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QBT-Labs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3rd-Eye-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/3rd-Eye-Labs/OpenMM
- group: company
  title: ''
  type: Twitter
  url: https://x.com/QBTLabs
created: '2026-12-25'
description: OpenMM is an open-source (MIT) market making toolkit for AI agents and humans, built by QBT Labs. It gives a unified interface for trading across centralized cryptocurrency exchanges (MEXC, Gate.io, Bitget and Kraken) and for Cardano token pricing and pool discovery through Minswap and SundaeSwap via Iris Protocol. It ships as a CLI and SDK (@3rd-eye-labs/openmm) that can serve a self-hosted Fastify REST API with an OpenAPI description, a Model Context Protocol server (@qbtlabs/openmm-mcp) that runs locally over stdio or is reachable as a hosted streamable-HTTP endpoint at mcp.openmm.io paid per tool call with x402 USDC on Base, and a set of published agent skills for portfolio tracking, order management, grid trading and Cardano DEX work.
image: https://agents.openmm.io/qbt-logo.png
json_schemas:
- name: Order
  property_count: 10
  slug: openmm-io-order
jsonld:
- class_count: 2
  name: Openmm Io Context
  property_count: 11
  slug: openmm-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openmm.io; 15 tools listed.
  name: OpenMM MCP Server
  slug: openmm-mcp-server
modified: '2026-12-25'
name: OpenMM
nav: Providers
network: true
overview: 'OpenMM publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Cardano API, Health API, and 5 more. Tagged areas include Company, Cryptocurrency, Market Making, Trading, and MCP.


  The OpenMM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenMM''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, and 27 more developer resources.'
plans:
- name: OpenMM Plans Pricing
  plan_count: 4
  slug: openmm-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: OpenMM Rate Limits
  slug: openmm-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: OpenMM API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: openmm-io-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 20.6
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 57.1
    developer_ergonomics: 72.1
    discoverability: 66.7
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenMM Authentication
  slug: openmm-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OpenMM Domain Security
  slug: openmm-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: openmm-cardano-dex
  slug: openmm-io-openmm-cardano-dex
  url: https://artifacts.apis.io/openmm-io/skills/openmm-io-openmm-cardano-dex.md
- name: openmm-exchange-setup
  slug: openmm-io-openmm-exchange-setup
  url: https://artifacts.apis.io/openmm-io/skills/openmm-io-openmm-exchange-setup.md
- name: openmm-grid-trading
  slug: openmm-io-openmm-grid-trading
  url: https://artifacts.apis.io/openmm-io/skills/openmm-io-openmm-grid-trading.md
- name: openmm-order-management
  slug: openmm-io-openmm-order-management
  url: https://artifacts.apis.io/openmm-io/skills/openmm-io-openmm-order-management.md
- name: openmm-portfolio
  slug: openmm-io-openmm-portfolio
  url: https://artifacts.apis.io/openmm-io/skills/openmm-io-openmm-portfolio.md
slug: openmm-io
tags:
- Company
- Cryptocurrency
- Market Making
- Trading
- MCP
- Agent Skills
- Open Source
- Cardano
- x402
website: https://agents.openmm.io/
---
