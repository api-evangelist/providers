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
  type: Website
  url: https://instadapp.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.instadapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.instadapp.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://guides.instadapp.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Instadapp
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/instadapp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instadapp.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instadapp.io/privacy
- group: build
  href: https://artifacts.apis.io/instadapp/packages/instadapp-packages.yml
  title: ''
  type: Packages
  url: packages/instadapp-packages.yml
- group: build
  href: https://artifacts.apis.io/instadapp/packages/instadapp-packages.yml
  title: ''
  type: SDKs
  url: packages/instadapp-packages.yml
- group: agent
  href: https://artifacts.apis.io/instadapp/llms/instadapp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instadapp-llms.txt
- group: agent
  href: https://artifacts.apis.io/instadapp/well-known/instadapp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instadapp-well-known.yml
- group: auth
  href: https://artifacts.apis.io/instadapp/security/instadapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instadapp-domain-security.yml
created: '2026-07-17'
description: Instadapp is a decentralized finance (DeFi) middleware company that scales DeFi for users and developers through non-custodial Smart Accounts. Its core DSA (DeFi Smart Accounts / DeFi Smart Layer) protocol aggregates lending, DEX, and yield protocols behind a single upgradable smart-contract layer, driven by a composable cast() function, with connectors and resolvers for protocols such as Aave, Compound, MakerDAO, and Uniswap. Instadapp also builds Fluid (a capital-efficient lending and DEX protocol), Avocado (a smart-contract wallet with account, gas, and smart-contract execution), and Instadapp Lite (simplified DeFi vaults). It supports Ethereum, Polygon, Optimism, Arbitrum, Base, Avalanche, BNB Chain, Fantom, Gnosis, Scroll, and Polygon zkEVM. The developer surface is on-chain smart contracts plus first-party JavaScript and TypeScript SDKs published to npm; there is no first-party REST API. Instadapp is backed by Pantera Capital.
image: https://avatars.githubusercontent.com/u/43632640?v=4
layout: provider
modified: '2026-07-19'
name: Instadapp
nav: Providers
network: true
overview: 'Instadapp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Blockchain, and Smart Contracts.


  Instadapp''s developer surface includes documentation, getting-started guide, support, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 19.5
      score: 11.9
      weight: 0.15
    base: 17.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instadapp/instadapp-2026-07-25T222603.png
security:
- kind: domain-security
  name: Instadapp Domain Security
  slug: instadapp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: instadapp
tags:
- Company
- Cryptocurrency
- DeFi
- Blockchain
- Smart Contracts
- Ethereum
- Web3
- Wallets
- Decentralized Finance
website: https://instadapp.io/
---
