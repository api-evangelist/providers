---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://wdk-api.tether.io
  baseurl_source: declared
  description: The API Keys API from Tether — 2 operation(s) for api keys.
  name: Tether API Keys API
  phrasing_intents:
  - id: getApiV1Keys
    intent: List my API keys
    question: Which API keys have I created?
  - id: postApiV1Keys
    intent: Create an API key
    question: How do I generate a new API key?
  - id: deleteApiV1KeysByHashedKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: tether-api-keys-api
- baseURL: https://wdk-api.tether.io
  baseurl_source: declared
  description: Supported blockchains and token discovery
  name: Tether Chains API
  phrasing_intents:
  - id: getApiV1Chains
    intent: List supported blockchains and tokens
    question: Which blockchains and tokens does the indexer support?
  phrasing_ops: 1
  slug: tether-chains-api
- baseURL: https://wdk-api.tether.io
  baseurl_source: declared
  description: Server health and status checks
  name: Tether Health API
  phrasing_intents:
  - id: getApiV1Health
    intent: Check indexer health
    question: Is the blockchain indexer up and synced?
  phrasing_ops: 1
  slug: tether-health-api
- baseURL: https://wdk-api.tether.io
  baseurl_source: declared
  description: Query current token balances for addresses
  name: Tether Token Balances API
  phrasing_intents:
  - id: getApiV1ByBlockchainByTokenByAddressTokenBalances
    intent: Get one address's balance of a token
    question: How many tokens does a wallet hold on a given chain?
  - id: postApiV1BatchTokenBalances
    intent: Get balances for many addresses at once
    question: Can I check balances for a whole list of addresses in one request?
  phrasing_ops: 2
  slug: tether-token-balances-api
- baseURL: https://wdk-api.tether.io
  baseurl_source: declared
  description: Query token transfer history for addresses
  name: Tether Token Transfers API
  phrasing_intents:
  - id: getApiV1ByBlockchainByTokenByAddressTokenTransfers
    intent: Get token transfers for a wallet
    question: How do I see incoming and outgoing token transfers for a wallet on a blockchain?
  - id: postApiV1BatchTokenTransfers
    intent: Get token transfers for many wallets
    question: Can I fetch token transfers for several addresses in one request?
  phrasing_ops: 2
  slug: tether-token-transfers-api
artifact_total: 19
collections:
- collection_type: open
  name: WDK Indexer API Keys API
  slug: open-tether-api-keys-api
- collection_type: open
  name: WDK Indexer Chains API
  slug: open-tether-chains-api
- collection_type: open
  name: WDK Indexer Health API
  slug: open-tether-health-api
- collection_type: open
  name: WDK Indexer Token Balances API
  slug: open-tether-token-balances-api
- collection_type: open
  name: WDK Indexer Token Transfers API
  slug: open-tether-token-transfers-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tether.io/feed/
- group: company
  title: ''
  type: Website
  url: https://tether.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wdk.tether.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wdk.tether.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wdk.tether.io/sdk/all-modules
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wdk.tether.io/sdk/get-started
- group: operate
  title: ''
  type: Support
  url: https://docs.wdk.tether.io/overview/support
- group: company
  title: ''
  type: Blog
  url: https://tether.io/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tetherto
- group: start
  title: ''
  type: SignUp
  url: https://wdk-api.tether.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tether.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tether.io/privacy/
- group: auth
  title: ''
  type: Security
  url: https://tether.io/bug-bounty/
- group: docs
  href: https://artifacts.apis.io/tether/openapi/_original/tether-wdk-indexer-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tether-wdk-indexer-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/tether/overlays/tether-wdk-indexer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tether-wdk-indexer-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tether/llms/tether-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tether-llms.txt
- group: build
  href: https://artifacts.apis.io/tether/packages/tether-packages.yml
  title: ''
  type: Packages
  url: packages/tether-packages.yml
- group: build
  href: https://artifacts.apis.io/tether/packages/tether-packages.yml
  title: ''
  type: SDKs
  url: packages/tether-packages.yml
- group: build
  href: https://artifacts.apis.io/tether/cli/tether-cli.yml
  title: ''
  type: CLI
  url: cli/tether-cli.yml
- group: design
  href: https://artifacts.apis.io/tether/components/tether-components.yml
  title: ''
  type: Components
  url: components/tether-components.yml
- group: agent
  href: https://artifacts.apis.io/tether/mcp/tether-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tether-mcp.yml
- group: build
  href: https://artifacts.apis.io/tether/mcp/tether-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tether-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tether/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tether/authentication/tether-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tether-authentication.yml
- group: design
  href: https://artifacts.apis.io/tether/conventions/tether-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tether-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tether/rate-limits/tether-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tether-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tether/errors/tether-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tether-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tether/data-model/tether-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tether-data-model.yml
- group: design
  href: https://artifacts.apis.io/tether/lifecycle/tether-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tether-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tether/changelog/tether-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tether-changelog.yml
- group: design
  href: https://artifacts.apis.io/tether/conformance/tether-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tether-conformance.yml
- group: start
  href: https://artifacts.apis.io/tether/sandbox/tether-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tether-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/tether/well-known/tether-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tether-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tether/security/tether-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tether-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tether/security/tether-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tether-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/tether/terms/tether-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tether-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tether/privacy/tether-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tether-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tether/eligibility/tether-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tether-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tether/ai-preferences/tether-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tether-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tether/data-license/tether-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tether-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tetherto/wdk-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tetherto/qvac
created: '2026-08-05'
description: Tether Operations Limited is the issuer of USD₮ (USDT), the largest stablecoin by circulating supply, along with XAU₮ (gold-backed), USA₮ and EUR₮ tokens issued across Ethereum, Tron, TON, Solana, Bitcoin/Liquid, Avalanche, Polygon, Arbitrum, Plasma and other chains. Beyond token issuance, Tether ships a developer surface centred on the open-source Wallet Development Kit (WDK) — a modular, self-custodial multi-chain wallet framework distributed as @tetherto/* npm packages, a WDK CLI, a React Native UI kit, an MCP Toolkit that exposes 35 wallet, pricing, indexer, swap, bridge, lending and fiat tools to AI agents, a published Agent Skill, and the hosted WDK Indexer REST API (wdk-api.tether.io) for token balances and transfer history. Tether also operates the QVAC local-AI SDK, the Tether Wallet app, and a public bug-bounty program.
image: https://tether.io/wp-content/themes/tether-io-theme/assets/images/logo.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 35 tools listed.
  name: Tether MCP Server
  slug: wdk
modified: '2026-10-06'
name: Tether
nav: Providers
network: true
overview: 'Tether publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API Keys API, Chains API, Health API, and 2 more. Tagged areas include Company, Stablecoins, Cryptocurrency, Blockchain, and Wallets.


  The Tether catalog on APIs.io includes 1 Spectral governance ruleset.


  Tether''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 35 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 6
  name: Tether Rate Limits
  slug: tether-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Tether API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: tether-rules
score:
  band: strong
  composite: 54.4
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
    base: 53.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.44
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 45.3
    developer_ergonomics: 86.0
    discoverability: 71.7
    operational_transparency: 57.1
  previous_composite: 54.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tether/tether-2026-08-17T082328.png
security:
- kind: authentication
  name: Tether Authentication
  slug: tether-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tether Domain Security
  slug: tether-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tether Vulnerability Disclosure
  slug: tether-vulnerability-disclosure
  summary_line: Hackerone · security.txt
skill_count: 3
skills:
- name: tether-indexer-api-keys
  slug: tether-indexer-api-keys
  url: https://artifacts.apis.io/tether/skills/tether-indexer-api-keys.md
- name: tether-indexer-balances-and-history
  slug: tether-indexer-balances-and-history
  url: https://artifacts.apis.io/tether/skills/tether-indexer-balances-and-history.md
- name: wdk
  slug: tether-wdk-SKILL
  url: https://artifacts.apis.io/tether/skills/tether-wdk-SKILL.md
slug: tether
tags:
- Company
- Stablecoins
- Cryptocurrency
- Blockchain
- Wallets
- Digital Assets
- Payments
- Self-Custody
- Multi-Chain
- Agents
- MCP
- Open Source
- Stablecoin Issuance
website: https://tether.io/
---
