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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://developer.bitpanda.com
  baseurl_source: declared
  description: Asset metadata lookup
  name: Bitpanda Assets API
  phrasing_intents:
  - id: getAsset
    intent: Get an asset's name and symbol
    question: What is the full name of a given asset ID?
  phrasing_ops: 1
  slug: bitpanda-assets-api
- baseURL: https://developer.bitpanda.com
  baseurl_source: declared
  description: Live ticker prices
  name: Bitpanda Market Data API
  phrasing_intents:
  - id: getTicker
    intent: Get current prices for all assets
    question: What is the current price of every asset on Bitpanda?
  phrasing_ops: 1
  slug: bitpanda-market-data-api
- baseURL: https://developer.bitpanda.com
  baseurl_source: declared
  description: Transaction history across all asset types
  name: Bitpanda Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List account transactions
    question: How do I see all my deposits and withdrawals across every asset?
  phrasing_ops: 1
  slug: bitpanda-transactions-api
- baseURL: https://developer.bitpanda.com
  baseurl_source: declared
  description: Wallet balances across all asset types
  name: Bitpanda Wallets API
  phrasing_intents:
  - id: listWallets
    intent: List wallet balances across assets
    question: How much of each asset do I hold across all wallets?
  phrasing_ops: 1
  slug: bitpanda-wallets-api
artifact_total: 14
collections:
- collection_type: open
  name: Bitpanda Platform assets API
  slug: open-bitpanda-assets-api
- collection_type: open
  name: Bitpanda Platform assets market-data API
  slug: open-bitpanda-market-data-api
- collection_type: open
  name: Bitpanda Platform assets transactions API
  slug: open-bitpanda-transactions-api
- collection_type: open
  name: Bitpanda Platform assets wallets API
  slug: open-bitpanda-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/bitpanda/capabilities/bitpanda-capability-edges.yml
  title: Bitpanda Business Capability Map
  type: CapabilityMap
  url: capabilities/bitpanda-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bitpanda/overview
- group: other
  href: https://artifacts.apis.io/bitpanda/overlays/bitpanda-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitpanda-platform-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bitpanda/security/bitpanda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bitpanda-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bitpanda.com/en/security
- group: company
  title: ''
  type: Website
  url: https://bitpanda.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bitpanda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bitpanda.com/platform/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bitpanda.com/platform/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bitpanda.com/platform/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitpanda-labs
- group: company
  title: ''
  type: Blog
  url: https://blog.bitpanda.com/en
- group: operate
  title: ''
  type: Support
  url: https://support.bitpanda.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://support.bitpanda.com/hc/en-us/articles/16259273206044-Bitpanda-s-fees-and-premiums-explained
- group: start
  title: ''
  type: SignUp
  url: https://web.bitpanda.com/
- group: start
  title: ''
  type: Login
  url: https://web.bitpanda.com/my-account/apikey
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitpanda.com/en/legal/bitpanda-group-general-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitpanda.com/en/legal/bitpanda-group-privacy-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitpanda.com
- group: operate
  href: https://artifacts.apis.io/bitpanda/lifecycle/bitpanda-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bitpanda-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bitpanda/lifecycle/bitpanda-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitpanda-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/bitpanda/mcp/bitpanda-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitpanda-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitpanda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/bitpanda/cli/bitpanda-cli.yml
  title: ''
  type: CLI
  url: cli/bitpanda-cli.yml
- group: build
  href: https://artifacts.apis.io/bitpanda/packages/bitpanda-packages.yml
  title: ''
  type: Packages
  url: packages/bitpanda-packages.yml
- group: auth
  href: https://artifacts.apis.io/bitpanda/authentication/bitpanda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitpanda-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitpanda/conventions/bitpanda-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitpanda-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitpanda/errors/bitpanda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitpanda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitpanda/data-model/bitpanda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitpanda-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitpanda/conformance/bitpanda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitpanda-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bitpanda/security/bitpanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitpanda-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bitpanda/well-known/bitpanda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitpanda-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bitpanda/llms/bitpanda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitpanda-llms.txt
- group: other
  href: https://artifacts.apis.io/bitpanda/privacy/bitpanda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitpanda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitpanda/compliance/bitpanda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bitpanda-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitpanda-labs/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bitpanda.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Bitpanda is a European retail investment platform, founded in Vienna in 2014, that lets users buy, sell, and hold cryptocurrencies, stocks, ETFs, precious metals, commodities, and crypto indices from a single account. Its developer surface centres on the read-only Bitpanda Platform API (developer.bitpanda.com) for portfolio, wallet balances, transactions, asset metadata, and live ticker prices, authenticated with an X-Api-Key header and cursor-based pagination, and on Bitpanda Fusion, the automated-trading product offering programmatic order execution across aggregated liquidity. Bitpanda Labs maintains an official MCP server, an Agent Skill, and a Go CLI (bp) as first-party ways for developers and AI agents to reach the API. This profile was surfaced as a portfolio company of Speedinvest and enriched by the API Evangelist pipeline from Bitpanda's public developer surface.
image: https://logo.clearbit.com/bitpanda.com
layout: provider
mcp_servers:
- description: Official Bitpanda MCP server maintained by Bitpanda Labs. Connects MCP-compatible AI clients (Claude, Cursor, VS Code Copilot, Windsurf) to the Bitpanda Platform API for secure, read-only access to po
  name: Bitpanda MCP Server
  slug: bitpanda
modified: '2026-07-18'
name: Bitpanda
nav: Providers
network: true
overview: 'Bitpanda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assets API, Market Data API, Transactions API, and 1 more. Tagged areas include Company, Cryptocurrency, Fintech, Trading, and Investing.


  The Bitpanda catalog on APIs.io includes 1 Spectral governance ruleset.


  Bitpanda''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 30 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Bitpanda API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: bitpanda-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 20.6
      score: 24.2
      weight: 0.15
    base: 48.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.94
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 36.0
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 48.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bitpanda/bitpanda-2026-07-25T203204.png
security:
- kind: authentication
  name: Bitpanda Authentication
  slug: bitpanda-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bitpanda Domain Security
  slug: bitpanda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bitpanda Trust Center
  slug: bitpanda-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 1
skills:
- name: bitpanda
  slug: bitpanda-account
  url: https://artifacts.apis.io/bitpanda/skills/bitpanda-account.md
slug: bitpanda
tags:
- Company
- Cryptocurrency
- Fintech
- Trading
- Investing
- Stocks
- ETFs
- Precious Metals
- Portfolio
- Market Data
- MCP
- Agent Skills
website: https://bitpanda.com
---
