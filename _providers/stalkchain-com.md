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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 125
  human_in_the_loop: 1
  name: StalkChain Agentic Access
  operation_count: 255
  slug: stalkchain-com-agentic-access
  summary_line: 255 operations · 125 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server exposing StalkChain Data tools to AI agents, authenticated with OAuth, as described by the provider MCP server card.
  name: StalkChain MCP Server
  slug: stalkchain-mcp-server
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Account & status API from StalkChain, for account & status.
  name: StalkChain Account & status API
  slug: stalkchain-com-account-status-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Agent wallet API from StalkChain, for agent wallet.
  name: StalkChain Agent wallet API
  slug: stalkchain-com-agent-wallet-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Alerts API from StalkChain, for alerts.
  name: StalkChain Alerts API
  slug: stalkchain-com-alerts-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Catalog API from StalkChain, for catalog.
  name: StalkChain Catalog API
  slug: stalkchain-com-catalog-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Cross-chain API from StalkChain, for cross-chain.
  name: StalkChain Cross Chain API
  slug: stalkchain-com-cross-chain-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The DeFi API from StalkChain, for defi.
  name: StalkChain De Fi API
  slug: stalkchain-com-defi-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Leaderboards & boards API from StalkChain, for leaderboards & boards.
  name: StalkChain Leaderboards & boards API
  slug: stalkchain-com-leaderboards-boards-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Live activity API from StalkChain, for live activity.
  name: StalkChain Live activity API
  slug: stalkchain-com-live-activity-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Me API from StalkChain, for me.
  name: StalkChain Me API
  slug: stalkchain-com-me-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Perps API from StalkChain, for perps.
  name: StalkChain Perps API
  slug: stalkchain-com-perps-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Quote API from StalkChain, for quote.
  name: StalkChain Quote API
  slug: stalkchain-com-quote-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Solana on-chain API from StalkChain, for solana on-chain.
  name: StalkChain Solana on-chain API
  slug: stalkchain-com-solana-on-chain-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The StonkFun launchpad API from StalkChain, for stonkfun launchpad.
  name: StalkChain StonkFun launchpad API
  slug: stalkchain-com-stonkfun-launchpad-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Theses API from StalkChain, for theses.
  name: StalkChain Theses API
  slug: stalkchain-com-theses-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Tokens API from StalkChain, for tokens.
  name: StalkChain Tokens API
  slug: stalkchain-com-tokens-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Tools API from StalkChain, for tools.
  name: StalkChain Tools API
  slug: stalkchain-com-tools-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Traders API from StalkChain, for traders.
  name: StalkChain Traders API
  slug: stalkchain-com-traders-api
- baseURL: https://data.stalkchain.com
  baseurl_source: declared
  description: The Trades API from StalkChain, for trades.
  name: StalkChain Trades API
  slug: stalkchain-com-trades-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/stalkchain-com/rate-limits/stalkchain-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stalkchain-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/conventions/stalkchain-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stalkchain-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/conventions/stalkchain-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stalkchain-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/StalkC/stalkchain-plugin/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/stalkchain-com/security/stalkchain-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stalkchain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stalkchain-com/scopes/stalkchain-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stalkchain-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/lifecycle/stalkchain-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stalkchain-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/errors/stalkchain-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/stalkchain-com-error-codes.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/mcp/stalkchain-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/stalkchain-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/stalkchain-com/capabilities/stalkchain-com-capability-edges.yml
  title: StalkChain Business Capability Map
  type: X-CapabilityMap
  url: capabilities/stalkchain-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/agentic-access/stalkchain-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stalkchain-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/rules/stalkchain-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stalkchain-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/json-ld/stalkchain-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stalkchain-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stalkchain-com/vocabulary/stalkchain-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stalkchain-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/data-model/stalkchain-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stalkchain-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/errors/stalkchain-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stalkchain-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stalkchain-com/conformance/stalkchain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stalkchain-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/integrations/stalkchain-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stalkchain-com-integration-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stalkchain.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://stalkchain.com/news
- group: auth
  href: https://artifacts.apis.io/stalkchain-com/authentication/stalkchain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stalkchain-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/stalkchain-com/plans/stalkchain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stalkchain-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/cli/stalkchain-com-cli.yml
  title: ''
  type: CLI
  url: cli/stalkchain-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/llms/stalkchain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stalkchain-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/mcp/stalkchain-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stalkchain-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stalkchain-com/well-known/stalkchain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stalkchain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stalkchain-com/hosts/stalkchain-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stalkchain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stalkchain-com/vendors/stalkchain-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stalkchain-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/packages/stalkchain-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stalkchain-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stalkchain-com/packages/stalkchain-com-packages.yml
  title: ''
  type: Packages
  url: packages/stalkchain-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stalkchain.com/terms-conditions
- group: start
  title: ''
  type: GettingStarted
  url: https://stalkchain.com/docs/guides/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://data.stalkchain.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StalkC
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/StalkC/stalkchain-plugin
- group: auth
  href: https://artifacts.apis.io/stalkchain-com/security/stalkchain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stalkchain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stalkchain.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stalkchain.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://stalkchain.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://stalkchain.com/blog
- group: operate
  title: ''
  type: Support
  url: https://stalkchain.com/contact
- group: commercial
  href: https://artifacts.apis.io/stalkchain-com/terms/stalkchain-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stalkchain-com-terms-of-service.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.stalkchain.com/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stalkc/stalkchain-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://stalkchain.com/.well-known/agent-skills/index.json
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/StalkC/stalkchain-integrations
- group: start
  title: ''
  type: Login
  url: https://app.stalkchain.com/
- group: build
  title: StalkChain Postman collection
  type: Postman
  url: https://github.com/StalkC/stalkchain-integrations/blob/HEAD/openapi/stalkchain.postman_collection.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stalkchain.com/privacy-policy
- group: other
  title: ''
  type: APICatalog
  url: https://stalkchain.com/.well-known/api-catalog
created: '2026-10-21'
description: StalkChain is a crypto research company that sells the StalkChain Data API and a remote MCP server for AI agents. They cover tracked-trader wallets and PnL, token holders and flow, written trader theses, token safety checks, perps, DeFi metrics, alerts and executable exit quotes across Robinhood Chain, Solana, Base, BNB Chain, Ethereum, Monad and Hyperliquid. Callers sign in with OAuth, send an sc_ API key, or pay per call in USDC over x402. Opt-in tools can also trade from a separate agent wallet.
image: https://stalkchain.com/og/home.jpg
json_schemas:
- name: CallerAccount
  property_count: 2
  slug: stalkchain-com-caller-account
- name: ToolResult
  property_count: 4
  slug: stalkchain-com-tool-result
jsonld:
- class_count: 3
  name: Stalkchain Com Context
  property_count: 5
  slug: stalkchain-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at data.stalkchain.com over streamable HTTP requiring OAuth; 127 tools listed.
  name: StalkChain Data
  slug: stalkchain-data
modified: '2026-12-24'
name: StalkChain
nav: Providers
network: true
overview: 'StalkChain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account & status API, Agent wallet API, Alerts API, and 16 more. Tagged areas include Company, Cryptocurrency, Data, Artificial Intelligence, and Blockchain.


  The StalkChain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StalkChain''s developer surface includes authentication, CLI, getting-started guide, API reference, documentation, pricing, engineering blog, and 44 more developer resources.'
plans:
- name: StalkChain Plans Pricing
  plan_count: 5
  slug: stalkchain-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: StalkChain Rate Limits
  slug: stalkchain-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: StalkChain API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 15
  slug: stalkchain-com-rules
scopes:
- name: StalkChain Scopes
  scope_count: 1
  slug: stalkchain-com-scopes
  summary_line: 1 scope · authorization_code/refresh_token
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.7
      facet: regulatory
      mean: 15.1
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.46
  coverage:
    artifact_dirs: 32
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.2
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 65.0
    developer_ergonomics: 83.7
    discoverability: 86.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stalkchain-com/stalkchain-com-2026-11-03T143722.png
security:
- kind: authentication
  name: StalkChain Authentication
  slug: stalkchain-com-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: StalkChain Domain Security
  slug: stalkchain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: StalkChain Vulnerability Disclosure
  slug: stalkchain-com-vulnerability-disclosure
  summary_line: contact published
skill_count: 5
skills:
- name: hyperliquid-whale-check
  slug: stalkchain-com-hyperliquid-whale-check
  url: https://artifacts.apis.io/stalkchain-com/skills/stalkchain-com-hyperliquid-whale-check.md
- name: smart-money-entries
  slug: stalkchain-com-smart-money-entries
  url: https://artifacts.apis.io/stalkchain-com/skills/stalkchain-com-smart-money-entries.md
- name: token-safety-check
  slug: stalkchain-com-token-safety-check
  url: https://artifacts.apis.io/stalkchain-com/skills/stalkchain-com-token-safety-check.md
- name: trader-research
  slug: stalkchain-com-trader-research
  url: https://artifacts.apis.io/stalkchain-com/skills/stalkchain-com-trader-research.md
- name: x402-pay-per-call
  slug: stalkchain-com-x402-pay-per-call
  url: https://artifacts.apis.io/stalkchain-com/skills/stalkchain-com-x402-pay-per-call.md
slug: stalkchain-com
tags:
- Company
- Cryptocurrency
- Data
- Artificial Intelligence
- Blockchain
- Analytics
website: https://stalkchain.com/
---
