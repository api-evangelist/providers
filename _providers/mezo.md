---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: EVM-compatible Ethereum JSON-RPC interface to the Mezo chain (eth_* methods) for reading chain state and submitting transactions. Mainnet EVM chain ID 31612, testnet 31611; BTC is the native gas token
  name: Mezo Chain EVM JSON-RPC
  slug: mezo-chain-evm-json-rpc
- description: Blockscout REST + JSON-RPC API for the Mezo chain explorer — blocks, transactions, addresses, tokens, and verified smart-contract data.
  name: Mezo Block Explorer API
  slug: mezo-block-explorer-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://mezo.org/blog/rss/
- group: company
  title: ''
  type: Website
  url: https://mezo.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mezo.org/docs
- group: docs
  title: ''
  type: Documentation
  url: https://mezo.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mezo.org/docs/developers/getting-started/configure-environment/
- group: start
  title: ''
  type: GettingStarted
  url: https://mezo.org/docs/developers/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/mezo
- group: company
  title: ''
  type: Blog
  url: https://mezo.org/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mezo-org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mezo.org/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mezo.org/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://mezo.org/explore
- group: operate
  title: ''
  type: StatusPage
  url: https://monitoring.mezo.org/grafana/public-dashboards/ce8d1e04916244b0908cb967b8530f5f
- group: other
  title: ''
  type: Explorer
  url: https://explorer.mezo.org
- group: agent
  href: https://artifacts.apis.io/mezo/well-known/mezo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mezo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mezo/well-known/mezo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mezo-security.txt
- group: auth
  href: https://artifacts.apis.io/mezo/security/mezo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mezo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mezo/security/mezo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mezo-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://mezo.org/SECURITY.md
- group: build
  href: https://artifacts.apis.io/mezo/packages/mezo-packages.yml
  title: ''
  type: Packages
  url: packages/mezo-packages.yml
- group: build
  href: https://artifacts.apis.io/mezo/packages/mezo-packages.yml
  title: ''
  type: SDKs
  url: packages/mezo-packages.yml
- group: build
  href: https://artifacts.apis.io/mezo/cli/mezo-cli.yml
  title: ''
  type: CLI
  url: cli/mezo-cli.yml
- group: agent
  href: https://artifacts.apis.io/mezo/llms/mezo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mezo-llms.txt
- group: design
  href: https://artifacts.apis.io/mezo/lifecycle/mezo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mezo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mezo/conventions/mezo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mezo-conventions.yml
- group: design
  href: https://artifacts.apis.io/mezo/conformance/mezo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mezo-conformance.yml
- group: operate
  href: https://artifacts.apis.io/mezo/changelog/mezo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mezo-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/mezo/terms/mezo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mezo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mezo/privacy/mezo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mezo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mezo/eligibility/mezo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mezo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mezo/ai-preferences/mezo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mezo-ai-preferences.yml
created: '2026-07-17'
description: 'Mezo is Bitcoin''s economic layer — a Cosmos SDK-based appchain with full EVM compatibility, built by Thesis (creators of tBTC, Fold, and Taho). It lets Bitcoiners borrow, lend, spend, save, and earn yield without selling their BTC: BTC is used natively for gas, tBTC provides reliable bridging, and MUSD is a Bitcoin-backed stablecoin pegged 1:1 to the U.S. dollar. The chain runs the mezod reference client (forked from Evmos) on CometBFT consensus with a dual-staking model, and exposes Ethereum JSON-RPC, Cosmos REST/gRPC + CometBFT RPC, and a Blockscout explorer API. Developers deploy Solidity contracts with Hardhat or Foundry against mainnet EVM chain ID 31612 and testnet 31611, and can accept MUSD payments over the x402 (HTTP 402) protocol.'
image: https://avatars.githubusercontent.com/u/175807022?v=4
layout: provider
modified: '2026-10-06'
name: Mezo
nav: Providers
network: true
overview: 'Mezo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Bitcoin, and DeFi.


  Mezo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, CLI, and 24 more developer resources.'
random_paper: 3
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 33.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 35.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mezo/mezo-2026-08-07T172807.png
security:
- kind: domain-security
  name: Mezo Domain Security
  slug: mezo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mezo Vulnerability Disclosure
  slug: mezo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mezo
tags:
- Company
- Web3
- Blockchain
- Bitcoin
- DeFi
- EVM
- Cosmos SDK
- Stablecoins
- JSON-RPC
- Layer 2
- Cryptocurrency
website: https://mezo.org
---
