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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Oracle market-data REST API returning the latest price for a trading pair and historical OHLC candles for up to one month, on the DORA data feeds Supra publishes on-chain. Two documented endpoints, GE
  name: Supra Price Feeds REST API
  slug: supra-price-feeds-rest-api
- description: Streaming oracle market-data API. Clients open a WebSocket to wss://prod-kline-ws.supra.com with an x-api-key header and send a subscribe action naming the ohlc_datafeed channel, a resolution in minut
  name: Supra Price Feeds WebSocket API
  slug: supra-price-feeds-websocket-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Accounts Api
  name: Supra Accounts API
  slug: supra-accounts-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Block Api
  name: Supra Block API
  slug: supra-block-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: The Consensus API from Supra — 7 operation(s) for consensus.
  name: Supra Consensus API
  slug: supra-consensus-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Events Api
  name: Supra Events API
  slug: supra-events-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Faucet Api
  name: Supra Faucet API
  slug: supra-faucet-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Endpoints for retrieving Merkle proofs for consensus-certified data.
  name: Supra Proofs API
  slug: supra-proofs-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Tables Api
  name: Supra Tables API
  slug: supra-tables-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Transactions Api
  name: Supra Transactions API
  slug: supra-transactions-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: The Version API from Supra — 1 operation(s) for version.
  name: Supra Version API
  slug: supra-version-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: View Api
  name: Supra View API
  slug: supra-view-api
- baseURL: https://rpc-mainnet.supra.com
  baseurl_source: declared
  description: Block-streaming WebSocket subscription Api
  name: Supra Web Socket API
  slug: supra-websocket-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/supra/overlays/supra-rpc-node-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/supra-rpc-node-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://supra.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://supra.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.supra.com/
- group: docs
  title: ''
  type: APIReference
  url: https://rpc-mainnet.supra.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.supra.com/network/move/getting-started
- group: operate
  title: ''
  type: Support
  url: https://forum.supra.com/
- group: company
  title: ''
  type: Blog
  url: https://supra.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Entropy-Foundation
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supra.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supra.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/supra/llms/supra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supra-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.supra.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/supra/authentication/supra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supra-authentication.yml
- group: design
  href: https://artifacts.apis.io/supra/conventions/supra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supra-conventions.yml
- group: design
  href: https://artifacts.apis.io/supra/conventions/supra-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/supra-conventions.yml
- group: design
  href: https://artifacts.apis.io/supra/lifecycle/supra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/supra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/supra/errors/supra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supra/data-model/supra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supra-data-model.yml
- group: design
  href: https://artifacts.apis.io/supra/conformance/supra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supra-conformance.yml
- group: build
  href: https://artifacts.apis.io/supra/packages/supra-packages.yml
  title: ''
  type: Packages
  url: packages/supra-packages.yml
- group: build
  href: https://artifacts.apis.io/supra/packages/supra-packages.yml
  title: ''
  type: SDKs
  url: packages/supra-packages.yml
- group: build
  href: https://artifacts.apis.io/supra/cli/supra-cli.yml
  title: ''
  type: CLI
  url: cli/supra-cli.yml
- group: design
  href: https://artifacts.apis.io/supra/components/supra-components.yml
  title: ''
  type: Components
  url: components/supra-components.yml
- group: agent
  href: https://artifacts.apis.io/supra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/supra/rate-limits/supra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/supra/plans/supra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supra-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/supra/sandbox/supra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/supra-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/supra/security/supra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/supra/security/supra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supra/security/supra-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/supra-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/supra/terms/supra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supra/privacy/supra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/supra/eligibility/supra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/supra/ai-preferences/supra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/supra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/supra/data-license/supra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supra-data-license.yml
created: '2026-08-29'
description: 'Supra is a vertically integrated Layer 1 blockchain developed by the Swiss-based Entropy Foundation, combining a MultiVM execution layer (MoveVM plus an EVM) with services that most chains outsource: DORA native oracle price feeds (push and pull), decentralized verifiable randomness (dVRF), protocol-level automation (AutoFi), on-chain technical indicators and indices, and the SupraNova / HyperNova cross-chain bridge. Developers reach the network through a public, keyless REST + JSON node API at rpc-mainnet.supra.com that publishes a live OpenAPI 3.1 description covering 56 operations across accounts, transactions, blocks, events, view functions, tables and inclusion proofs, plus a JSON-RPC WebSocket subscription stream for newly committed blocks. Market data is served separately by an API-key-gated Price Feeds REST and WebSocket API for real-time and historical OHLC data. Supra is headquartered in Miami, Florida and was founded in 2019.'
finops:
- has_sources: true
  method: derived
  name: Supra Finops
  primary_unit: ''
  service_category: ''
  slug: supra-finops
  template: true
image: https://prod-assets.cerberus.supra.com/spa-assets/og-images/og-homepage.png
layout: provider
modified: '2026-08-29'
name: Supra
nav: Providers
network: true
overview: 'Supra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Block API, Consensus API, and 10 more. Tagged areas include Blockchain, Layer 1, Oracle, Web3, and Market Data.


  The Supra catalog on APIs.io includes 1 Spectral governance ruleset.


  Supra''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, CLI, and 29 more developer resources.'
plans:
- name: Supra Plans Pricing
  plan_count: 0
  slug: supra-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Supra Rate Limits
  slug: supra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Supra API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 12
  slug: supra-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.42
  coverage:
    artifact_dirs: 39
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 49.9
    developer_ergonomics: 85.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 51.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/supra/supra-2026-09-02T161308.png
security:
- kind: authentication
  name: Supra Authentication
  slug: supra-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Supra Domain Security
  slug: supra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supra Vulnerability Disclosure
  slug: supra-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 5
skills:
- name: supra-fund-and-deploy-on-testnet
  slug: supra-fund-and-deploy-on-testnet
  url: https://artifacts.apis.io/supra/skills/supra-fund-and-deploy-on-testnet.md
- name: Supra Move Development
  slug: supra-move-development-SKILL
  url: https://artifacts.apis.io/supra/skills/supra-move-development-SKILL.md
- name: supra-read-account-state
  slug: supra-read-account-state
  url: https://artifacts.apis.io/supra/skills/supra-read-account-state.md
- name: supra-submit-transaction-safely
  slug: supra-submit-transaction-safely
  url: https://artifacts.apis.io/supra/skills/supra-submit-transaction-safely.md
- name: supra-verify-onchain-proof
  slug: supra-verify-onchain-proof
  url: https://artifacts.apis.io/supra/skills/supra-verify-onchain-proof.md
slug: supra
tags:
- Blockchain
- Layer 1
- Oracle
- Web3
- Market Data
- Smart Contracts
- Verifiable Randomness
- Cross-Chain Bridge
- Automation
- Move
- Cryptocurrency
- DeFi
website: https://supra.com/
---
