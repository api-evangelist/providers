---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ChainHelix Agentic Access
  operation_count: 2
  slug: chainhelix-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Marketplace of pay-per-call trading and monitoring agents, a no-code agent build portal with hosted agent cards, prepaid call bundles and a lexicon of input names, documented in its own llms.txt and a
  name: ChainHelix Agentic Marketplace
  slug: agentic-marketplace
- baseURL: https://mcp.chainhelix.io
  baseurl_source: declared
  description: The ChainHelix For Machines API from ChainHelix, for chainhelix for machines.
  name: ChainHelix ChainHelix For Machines API
  slug: chainhelix-io-chainhelix-for-machines-api
- baseURL: https://chainhelix.io
  baseurl_source: declared
  description: The Lyla API from ChainHelix, for lyla.
  name: ChainHelix Lyla API
  slug: chainhelix-io-lyla-api
- baseURL: https://chainhelix.io
  baseurl_source: declared
  description: The Mev API from ChainHelix, for mev.
  name: ChainHelix Mev API
  slug: chainhelix-io-mev-api
- baseURL: https://mcp.chainhelix.io
  baseurl_source: declared
  description: The Openapi.json API from ChainHelix, for openapi.json.
  name: ChainHelix Openapi.json API
  slug: chainhelix-io-openapi-json-api
- baseURL: https://chainhelix.io
  baseurl_source: declared
  description: The Signals API from ChainHelix, for signals.
  name: ChainHelix Signals API
  slug: chainhelix-io-signals-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/chainhelix-io/agentic-access/chainhelix-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chainhelix-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chainhelix-io/rate-limits/chainhelix-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chainhelix-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chainhelix-io/plans/chainhelix-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chainhelix-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chainhelix-io/rules/chainhelix-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chainhelix-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/chainhelix-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/chainhelix-io/changelog/chainhelix-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chainhelix-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chainhelix-io/conventions/chainhelix-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chainhelix-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chainhelix-io/conventions/chainhelix-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chainhelix-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://chainhelix.io/security.html
- group: auth
  href: https://artifacts.apis.io/chainhelix-io/security/chainhelix-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chainhelix-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chainhelix-io/authentication/chainhelix-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chainhelix-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://chainhelix.io/status.html
- group: design
  href: https://artifacts.apis.io/chainhelix-io/lifecycle/chainhelix-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chainhelix-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chainhelix-io/errors/chainhelix-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chainhelix-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chainhelix-io/errors/chainhelix-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chainhelix-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chainhelix-io/conformance/chainhelix-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chainhelix-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chainhelix-io/llms/chainhelix-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainhelix-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/chainhelix-io/llms/chainhelix-io-agents-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainhelix-io-agents-llms.txt
- group: other
  href: https://artifacts.apis.io/chainhelix-io/a2a/chainhelix-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chainhelix-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/chainhelix-io/mcp/chainhelix-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chainhelix-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chainhelix-io/mcp/chainhelix-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chainhelix-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chainhelix-io/well-known/chainhelix-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chainhelix-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chainhelix-io/hosts/chainhelix-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chainhelix-io-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://chainhelix.io/
- group: auth
  href: https://artifacts.apis.io/chainhelix-io/security/chainhelix-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainhelix-io-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://chainhelix.io/docs.html
- group: docs
  title: ''
  type: Documentation
  url: https://chainhelix.io/developer-files.html
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.chainhelix.io/quickstart
- group: company
  title: ''
  type: Blog
  url: https://chainhelix.io/blog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://chainhelix.io/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chainhelix.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chainhelix.io/terms
- group: operate
  title: ''
  type: Support
  url: https://chainhelix.io/contact.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chainhelix.io/privacy
created: '2026-12-24'
description: ChainHelix sells onchain market intelligence across nine blockchains to software agents and traders. Its remote MCP server (ChainHelix for Machines, at mcp.chainhelix.io) serves free proof-stream tools and paid data tools (MEV, whale and stablecoin flows, liquidations, gas, signals, agent standing) paid per call in stablecoins or native coins over x402 and Binance B402, or with a subscription key. A key-authenticated REST API at chainhelix.io/api/v1 serves the ARNIE signal engine, LYLA market data and MEV Intel feeds, and agents.chainhelix.io runs a pay-per-call agent marketplace and no-code agent portal. Signals are committed onchain and revealed after 72 hours as a verifiable track record.
image: https://chainhelix.io/favicon.ico
json_schemas:
- name: GetApiV1MevProfitResponse
  property_count: 9
  slug: chainhelix-io-get-api-v1-mev-profit-response
- name: GetApiV1MevRecentResponse
  property_count: 10
  slug: chainhelix-io-get-api-v1-mev-recent-response
- name: GetApiV1MevStatsResponse
  property_count: 8
  slug: chainhelix-io-get-api-v1-mev-stats-response
- name: GetApiV1SignalsOpenResponse
  property_count: 12
  slug: chainhelix-io-get-api-v1-signals-open-response
- name: GetApiV1SignalsTrackRecordResponse
  property_count: 7
  slug: chainhelix-io-get-api-v1-signals-track-record-response
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chainhelix.io; 83 tools listed.
  name: ChainHelix for Machines MCP server
  slug: chainhelix-for-machines-mcp-server
modified: '2026-12-24'
name: ChainHelix
nav: Providers
network: true
overview: 'ChainHelix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including ChainHelix For Machines API, Lyla API, Mev API, and 3 more. Tagged areas include Blockchain, Cryptocurrency, MCP, On-Chain Data, and MEV.


  The ChainHelix catalog on APIs.io includes 1 Spectral governance ruleset.


  ChainHelix''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: ChainHelix Plans Pricing
  plan_count: 5
  slug: chainhelix-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: ChainHelix Rate Limits
  slug: chainhelix-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: ChainHelix API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: chainhelix-io-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 20.6
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.5
    catalog_earned_first_party: 24.0
    catalog_gap: 40.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 33.6
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ChainHelix Authentication
  slug: chainhelix-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ChainHelix Domain Security
  slug: chainhelix-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ChainHelix Vulnerability Disclosure
  slug: chainhelix-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: monitor-mev-activity
  slug: chainhelix-io-monitor-mev-activity
  url: https://artifacts.apis.io/chainhelix-io/skills/chainhelix-io-monitor-mev-activity.md
- name: track-arnie-signals
  slug: chainhelix-io-track-arnie-signals
  url: https://artifacts.apis.io/chainhelix-io/skills/chainhelix-io-track-arnie-signals.md
slug: chainhelix-io
tags:
- Blockchain
- Cryptocurrency
- MCP
- On-Chain Data
- MEV
- x402
- Market Data
- AI Agents
website: https://chainhelix.io/
---
