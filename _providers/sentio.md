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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Sentio Agentic Access
  operation_count: 81
  slug: sentio-agentic-access
  summary_line: 81 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  conformant_ops: 1
  description: The AI API from Sentio — 4 operation(s) for ai.
  name: Sentio AI API
  slug: sentio-ai-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Alerts API from Sentio — 4 operation(s) for alerts.
  name: Sentio Alerts API
  slug: sentio-alerts-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Data API from Sentio — 25 operation(s) for data.
  name: Sentio Data API
  slug: sentio-data-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Debug and Simulation API from Sentio — 9 operation(s) for debug and simulation.
  name: Sentio Debug and Simulation API
  slug: sentio-debug-and-simulation-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Forks API from Sentio — 8 operation(s) for forks.
  name: Sentio Forks API
  slug: sentio-forks-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Move API from Sentio — 2 operation(s) for move.
  name: Sentio Move API
  slug: sentio-move-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  conformant_ops: 2
  description: The Price API from Sentio — 5 operation(s) for price.
  name: Sentio Price API
  slug: sentio-price-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Prices API from Sentio — 6 operation(s) for prices.
  name: Sentio Prices API
  slug: sentio-prices-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Processor API from Sentio — 2 operation(s) for processor.
  name: Sentio Processor API
  slug: sentio-processor-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The ProcessorExt API from Sentio — 1 operation(s) for processorext.
  name: Sentio ProcessorExt API
  slug: sentio-processorext-api
- baseURL: https://api.sentio.xyz
  baseurl_source: declared
  description: The Web API from Sentio — 8 operation(s) for web.
  name: Sentio Web API
  slug: sentio-web-api
artifact_total: 33
asyncapis:
- description: ''
  name: Sentio Webhooks
  slug: sentio-webhooks
collections:
- collection_type: open
  name: Sentio AI API
  slug: open-sentio-ai-api
- collection_type: open
  name: Sentio AI Alerts API
  slug: open-sentio-alerts-api
- collection_type: open
  name: Sentio AI Data API
  slug: open-sentio-data-api
- collection_type: open
  name: Sentio AI Debug and Simulation API
  slug: open-sentio-debug-and-simulation-api
- collection_type: open
  name: Sentio AI Forks API
  slug: open-sentio-forks-api
- collection_type: open
  name: Sentio AI Move API
  slug: open-sentio-move-api
- collection_type: open
  name: Sentio AI Price API
  slug: open-sentio-price-api
- collection_type: open
  name: Sentio AI Prices API
  slug: open-sentio-prices-api
- collection_type: open
  name: Sentio AI Processor API
  slug: open-sentio-processor-api
- collection_type: open
  name: Sentio AI ProcessorExt API
  slug: open-sentio-processorext-api
- collection_type: open
  name: Sentio AI Web API
  slug: open-sentio-web-api
common:
- group: commercial
  href: https://artifacts.apis.io/sentio/plans/sentio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sentio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sentio/capabilities/sentio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sentio-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sentio.xyz/
- group: other
  href: https://artifacts.apis.io/sentio/overlays/sentio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sentio-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sentio/agentic-access/sentio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sentio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sentio/security/sentio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sentio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sentio/authentication/sentio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sentio-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sentio.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sentio.xyz/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sentio.xyz/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sentio.xyz/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.sentio.xyz/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sentio.xyz/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sentio.xyz/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sentio.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sentio.xyz/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.sentio.xyz/docs/getting-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sentioxyz
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sentio.xyz/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sentio.xyz
- group: other
  title: ''
  type: X
  url: https://twitter.com/sentioxyz
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/vSdkMYqnjb
- group: agent
  href: https://artifacts.apis.io/sentio/llms/sentio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sentio-llms.txt
- group: build
  href: https://artifacts.apis.io/sentio/packages/sentio-packages.yml
  title: ''
  type: Packages
  url: packages/sentio-packages.yml
- group: build
  href: https://artifacts.apis.io/sentio/packages/sentio-packages.yml
  title: ''
  type: SDKs
  url: packages/sentio-packages.yml
- group: build
  href: https://artifacts.apis.io/sentio/cli/sentio-cli.yml
  title: ''
  type: CLI
  url: cli/sentio-cli.yml
- group: agent
  href: https://artifacts.apis.io/sentio/mcp/sentio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sentio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sentio/well-known/sentio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sentio-well-known.yml
- group: design
  href: https://artifacts.apis.io/sentio/errors/sentio-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sentio-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sentio/conventions/sentio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sentio-conventions.yml
- group: design
  href: https://artifacts.apis.io/sentio/lifecycle/sentio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sentio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sentio/changelog/sentio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sentio-changelog.yml
- group: design
  href: https://artifacts.apis.io/sentio/conformance/sentio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sentio-conformance.yml
- group: design
  href: https://artifacts.apis.io/sentio/data-model/sentio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sentio-data-model.yml
- group: design
  href: https://artifacts.apis.io/sentio/asyncapi/sentio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sentio-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sentio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/sentio/privacy/sentio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sentio-privacy-policy.yml
created: '2026-07-17'
description: Sentio is a developer-first, AI-powered Web3 data and observability platform for building, monitoring, and debugging on-chain applications. It provides indexing processors and hosted subgraphs across EVM, Aptos, Sui, IOTA, Solana and Fuel; a Data API that turns SQL or GraphQL into REST endpoints; metrics, event logs, dashboards and alerts; a crypto price API; and a transaction debugger with forks, simulations and call-trace/fund-tracing tools. Sentio exposes a REST API at api.sentio.xyz (api-key auth), TypeScript SDK and CLI, webhooks, and an official Model Context Protocol server. Backed by Lightspeed Faction and added to the API Evangelist network; profile enriched from Sentio's published developer surface.
finops:
- has_sources: true
  method: derived
  name: Sentio Finops
  primary_unit: 1m sentio units
  service_category: ''
  slug: sentio-finops
  template: false
image: https://www.sentio.xyz/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: Sentio MCP Server
  slug: sentio
modified: '2026-07-21'
name: Sentio
nav: Providers
network: true
overview: 'Sentio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AI API, Alerts API, Data API, and 8 more. Tagged areas include Web3, Blockchain, Observability, Analytics, and Data.


  The Sentio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sentio''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: Sentio Plans Pricing
  plan_count: 3
  slug: sentio-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sentio API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 4
  slug: sentio-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.04
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 73.2
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sentio/sentio-2026-08-17T081807.png
security:
- kind: authentication
  name: Sentio Authentication
  slug: sentio-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sentio Domain Security
  slug: sentio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Look up crypto prices with Sentio
  slug: sentio-coin-prices
- name: Query Sentio on-chain data with SQL
  slug: sentio-query-onchain-data
- name: Simulate and trace a transaction with Sentio
  slug: sentio-simulate-transaction
slug: sentio
tags:
- Web3
- Blockchain
- Observability
- Analytics
- Data
- Indexing
- Monitoring
- Developer Tools
- Cryptocurrency
website: https://www.sentio.xyz/
---
