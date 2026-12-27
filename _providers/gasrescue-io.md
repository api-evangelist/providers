---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: gasrescue Agentic Access
  operation_count: 8
  slug: gasrescue-io-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://gasrescue.io
  baseurl_source: declared
  description: The Balances API from gasrescue, for balances.
  name: gasrescue Balances API
  slug: gasrescue-io-balances-api
- baseURL: https://gasrescue.io
  baseurl_source: declared
  description: The Config API from gasrescue, for config.
  name: gasrescue Config API
  slug: gasrescue-io-config-api
- baseURL: https://gasrescue.io
  baseurl_source: declared
  description: The Quote API from gasrescue, for quote.
  name: gasrescue Quote API
  slug: gasrescue-io-quote-api
- baseURL: https://gasrescue.io
  baseurl_source: declared
  description: The Swap Quote API from gasrescue, for swap quote.
  name: gasrescue Swap Quote API
  slug: gasrescue-io-swap-quote-api
- baseURL: https://gasrescue.io
  baseurl_source: declared
  description: The Transfers API from gasrescue, for transfers.
  name: gasrescue Transfers API
  slug: gasrescue-io-transfers-api
- baseURL: https://gasrescue.io
  baseurl_source: declared
  description: The Wallet Check API from gasrescue, for wallet check.
  name: gasrescue Wallet Check API
  slug: gasrescue-io-wallet-check-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/gasrescue-io/agentic-access/gasrescue-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gasrescue-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gasrescue-io/rate-limits/gasrescue-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gasrescue-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gasrescue-io/plans/gasrescue-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gasrescue-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gasrescue-io/rules/gasrescue-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gasrescue-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gasrescue-io/json-ld/gasrescue-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gasrescue-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gasrescue-io/vocabulary/gasrescue-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gasrescue-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gasrescue-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gasrescue-io/data-model/gasrescue-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gasrescue-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/gasrescue-io/conventions/gasrescue-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gasrescue-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/gasrescue/gasrescue-contracts/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/gasrescue-io/authentication/gasrescue-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gasrescue-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/gasrescue-io/errors/gasrescue-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gasrescue-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gasrescue-io/conformance/gasrescue-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gasrescue-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gasrescue-io/llms/gasrescue-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gasrescue-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gasrescue-io/mcp/gasrescue-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gasrescue-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gasrescue-io/mcp/gasrescue-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gasrescue-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gasrescue-io/well-known/gasrescue-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gasrescue-io-security.txt
- group: agent
  href: https://artifacts.apis.io/gasrescue-io/well-known/gasrescue-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gasrescue-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gasrescue-io/hosts/gasrescue-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gasrescue-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gasrescue-io/packages/gasrescue-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gasrescue-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gasrescue-io/packages/gasrescue-io-packages.yml
  title: ''
  type: Packages
  url: packages/gasrescue-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://gasrescue.io/openapi.json
- group: auth
  href: https://artifacts.apis.io/gasrescue-io/security/gasrescue-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gasrescue-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gasrescue-io/security/gasrescue-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gasrescue-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gasrescue.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gasrescue.io/agents
- group: docs
  title: Guides
  type: Documentation
  url: https://gasrescue.io/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gasrescue
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/gasrescue/gasrescue-mcp
- group: build
  title: Contracts
  type: SourceCode
  url: https://github.com/gasrescue/gasrescue-contracts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gasrescue.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gasrescue.io/agents
- group: operate
  title: Telegram
  type: Support
  url: https://t.me/gasrescue
- group: other
  title: ''
  type: X
  url: https://x.com/gasrescue
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gasrescue.io/privacy
created: '2026-12-25'
description: gasrescue (gasrescue.io, provider GasRescue.io) sends or swaps stablecoins (USDC, USDT, USDG) from a wallet that has no gas. The wallet signs, gasrescue submits the transaction and pays the network fee, and its fees come out of the amount. It covers Base, Arbitrum, Ethereum, Polygon, Avalanche, BNB Chain, HyperEVM, Robinhood Chain, Solana and Tron, with no account and no API key, and publishes an OpenAPI-described HTTP API plus an open-source MCP server (npx -y gasrescue-mcp) for AI agents.
image: https://gasrescue.io/assets/og-image.png
json_schemas:
- name: Address
  property_count: 0
  slug: gasrescue-io-address
- name: Amount
  property_count: 0
  slug: gasrescue-io-amount
- name: Chain
  property_count: 0
  slug: gasrescue-io-chain
- name: Ref
  property_count: 0
  slug: gasrescue-io-ref
- name: Token
  property_count: 0
  slug: gasrescue-io-token
- name: Transfer
  property_count: 19
  slug: gasrescue-io-transfer
jsonld:
- class_count: 2
  name: Gasrescue Io Context
  property_count: 19
  slug: gasrescue-io-context
layout: provider
mcp_servers:
- description: Open-source MCP server published by gasrescue on npm (gasrescue-mcp) and listed in the official MCP Registry as io.github.gasrescue/gasrescue. It wraps the gasrescue HTTP API so an agent can check wal
  name: gasrescue MCP server
  slug: gasrescue-mcp-server
modified: '2026-12-25'
name: gasrescue
nav: Providers
network: true
overview: 'gasrescue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Balances API, Config API, Quote API, and 3 more. Tagged areas include Company, Stablecoins, Cryptocurrency, Payments, and Blockchain.


  The gasrescue catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  gasrescue''s developer surface includes authentication, API reference, documentation, pricing, support, and 30 more developer resources.'
plans:
- name: gasrescue Plans Pricing
  plan_count: 1
  slug: gasrescue-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: gasrescue Rate Limits
  slug: gasrescue-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: gasrescue API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: gasrescue-io-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.24
  coverage:
    artifact_dirs: 24
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: gasrescue Authentication
  slug: gasrescue-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: gasrescue Domain Security
  slug: gasrescue-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: gasrescue Vulnerability Disclosure
  slug: gasrescue-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: send-stablecoins-without-gas
  slug: gasrescue-io-send-stablecoins-without-gas
  url: https://artifacts.apis.io/gasrescue-io/skills/gasrescue-io-send-stablecoins-without-gas.md
- name: swap-stablecoins-for-gas
  slug: gasrescue-io-swap-stablecoins-for-gas
  url: https://artifacts.apis.io/gasrescue-io/skills/gasrescue-io-swap-stablecoins-for-gas.md
slug: gasrescue-io
tags:
- Company
- Stablecoins
- Cryptocurrency
- Payments
- Blockchain
- Gasless Transactions
- MCP
- AI Agents
website: https://gasrescue.io/
---
