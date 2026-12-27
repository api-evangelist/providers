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
api_count: 1
apis:
- description: Open-source web3 mobile toolkit exposed as first-party SDKs (React Native/Expo, Flutter, Unity) plus TypeScript libraries. Provides natively embedded self-custodial wallets and gasless transactions vi
  name: RLY Protocol Mobile Toolkit
  slug: rly-protocol-mobile-toolkit
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rally-network/security/rally-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rally-network-domain-security.yml
- group: build
  href: https://artifacts.apis.io/rally-network/packages/rally-network-packages.yml
  title: ''
  type: SDKs
  url: packages/rally-network-packages.yml
- group: build
  href: https://artifacts.apis.io/rally-network/packages/rally-network-packages.yml
  title: ''
  type: Packages
  url: packages/rally-network-packages.yml
- group: agent
  href: https://artifacts.apis.io/rally-network/llms/rally-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rally-network-llms.txt
created: '2026-07-17'
description: Rally Network (RLY Protocol, stewarded by the RLY Network Association) is a permissionless, open-source, multi-chain web3 mobile toolkit for developers. It provides natively embedded, self-custodial wallets and gasless (gas station / ERC-2771 relayer) transactions so mobile apps can let users create wallets, transfer tokens, claim NFTs, and deploy or call smart contracts without handling gas or seed phrases. The toolkit ships as first-party SDKs for React Native/Expo, Flutter, and Unity plus TypeScript libraries and a hosted dashboard for API keys and configuration. Rally Network is the successor to the original rally.io social-token platform (creator coins), which decentralized in 2021 and wound down its consumer sidechain in early 2023; the RLY Network Association now maintains the open protocol and developer tooling.
image: https://www.rallyprotocol.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Rally Network
nav: Providers
network: true
overview: Rally Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, SDK, and Mobile.
random_paper: 11
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 8.6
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
screenshot: https://apis.io/screenshots/rally-network/rally-network-2026-09-02T152832.png
security:
- kind: domain-security
  name: Rally Network Domain Security
  slug: rally-network-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rally-network
tags:
- Company
- Web3
- Blockchain
- SDK
- Mobile
- Wallets
- Gasless Transactions
- Cryptocurrency
- Developer Tools
---
