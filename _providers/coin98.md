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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://coin98.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://coin98.com/blog/rss/
- group: company
  title: ''
  type: Website
  url: https://coin98.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coin98.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coin98.com/developer-guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coin98.com/developer-guide/coin98-adapter
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coin98.com/developer-guide/coin98-adapter/setup-coin98-adapter-for-react
- group: company
  title: ''
  type: Blog
  url: https://coin98.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coin98
- group: build
  href: https://artifacts.apis.io/coin98/packages/coin98-packages.yml
  title: ''
  type: Packages
  url: packages/coin98-packages.yml
- group: build
  href: https://artifacts.apis.io/coin98/packages/coin98-packages.yml
  title: ''
  type: SDKs
  url: packages/coin98-packages.yml
- group: design
  href: https://artifacts.apis.io/coin98/components/coin98-components.yml
  title: ''
  type: Components
  url: components/coin98-components.yml
- group: agent
  href: https://artifacts.apis.io/coin98/llms/coin98-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coin98-llms.txt
- group: auth
  href: https://artifacts.apis.io/coin98/security/coin98-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coin98-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coin98/well-known/coin98-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coin98-well-known.yml
created: '2026-07-17'
description: Coin98 is a crypto super-app built around a non-custodial, multi-chain wallet spanning 80+ blockchains across iOS, Android, a Chrome browser extension, Telegram, and web. Its product surface includes the Coin98 Super Wallet, an AI wallet with autonomous agents (Cypheus), the SwapX DEX aggregator routing across 50+ DEXs, on-chain perpetual futures (Coin98 Perps), the Fusion Visa debit card, PowerPool C98 staking, the Zen hardware card, Coin98 Markets data, and a token distribution Vault. For developers, Coin98 publishes a Developer Guide and the Coin98 Adapter — a React/Next.js wallet-connection SDK with useWallet and useWalletModal hooks and prebuilt connect UI — plus a Connect SDK and Telegram Mini App SDK, integrating dApps with the wallet across 40+ chains. Surfaced originally as a multicoin-capital portfolio company and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coin98.png
layout: provider
modified: '2026-10-06'
name: Coin98
nav: Providers
network: true
overview: 'Coin98 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Cryptocurrency Wallet, DeFi, and Blockchain.


  Coin98''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coin98/coin98-2026-07-25T210027.png
security:
- kind: domain-security
  name: Coin98 Domain Security
  slug: coin98-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coin98
tags:
- Company
- Web3
- Cryptocurrency Wallet
- DeFi
- Blockchain
- Wallet SDK
- Developer Tools
- Cryptocurrency
website: https://coin98.com
---
