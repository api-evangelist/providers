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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://chainflip.io/blog
- group: company
  title: ''
  type: Website
  url: https://chainflip.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.chainflip.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chainflip.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chainflip.io/brokers/broker-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chainflip.io/swapping/integrations/javascript-sdk/quick-start
- group: company
  title: ''
  type: Blog
  url: https://blog.chainflip.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chainflip-io
- group: operate
  title: ''
  type: Roadmap
  url: https://chainflip.io/roadmap-v2
- group: operate
  title: ''
  type: ChangeLog
  url: https://chainflip.io/changelog
- group: operate
  href: https://artifacts.apis.io/chainflip/changelog/chainflip-changelog.yml
  title: Chainflip Changelog (structured)
  type: ChangeLog
  url: changelog/chainflip-changelog.yml
- group: other
  title: ''
  type: Whitepaper
  url: https://assets.chainflip.io/whitepaper.pdf
- group: agent
  href: https://artifacts.apis.io/chainflip/llms/chainflip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainflip-llms.txt
- group: build
  href: https://artifacts.apis.io/chainflip/packages/chainflip-packages.yml
  title: ''
  type: Packages
  url: packages/chainflip-packages.yml
- group: build
  href: https://artifacts.apis.io/chainflip/packages/chainflip-packages.yml
  title: Chainflip JavaScript SDK
  type: SDKs
  url: packages/chainflip-packages.yml
- group: build
  href: https://artifacts.apis.io/chainflip/cli/chainflip-cli.yml
  title: ''
  type: CLI
  url: cli/chainflip-cli.yml
- group: start
  href: https://artifacts.apis.io/chainflip/sandbox/chainflip-sandbox.yml
  title: Chainflip test networks (Perseverance / Sisyphos)
  type: Sandbox
  url: sandbox/chainflip-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/chainflip/authentication/chainflip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chainflip-authentication.yml
- group: design
  href: https://artifacts.apis.io/chainflip/conventions/chainflip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chainflip-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chainflip/security/chainflip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainflip-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chainflip/security/chainflip-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chainflip-vulnerability-disclosure.yml
- group: auth
  title: Chainflip Bug Bounty & Responsible Disclosure
  type: Security
  url: https://github.com/chainflip-io/security
created: '2026-07-17'
description: Chainflip is a decentralised, permissionless cross-chain protocol for native asset swaps and cross-chain lending. It lets users and integrators swap and borrow against native assets such as BTC, ETH, SOL, USDC, USDT, TRX, and DOT across chains without wrapped assets, traditional bridges, or centralised custody. The protocol runs as a Proof-of-Stake MPC network of roughly 150 validators securing a fully on-chain trading system built on an application-specific State Chain and a just-in-time (JIT) AMM liquidity design. Developers integrate via the typed @chainflip/sdk JavaScript SDK and the Broker / State Chain JSON-RPC interfaces to fetch quotes, request deposit addresses, encode vault swaps, and route swaps for broker commission.
image: https://framerusercontent.com/assets/hsh8gyx07K6ClX1WDNl5EG8C9s.png
layout: provider
modified: '2026-10-06'
name: Chainflip
nav: Providers
network: true
overview: 'Chainflip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, DeFi, and Cross-Chain.


  Chainflip''s developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, CLI, sandbox, and 15 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 22.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.33
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 62.8
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 23.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chainflip/chainflip-2026-07-25T205022.png
security:
- kind: authentication
  name: Chainflip Authentication
  slug: chainflip-authentication
  summary_line: none/node-operated · 4 schemes
- kind: domain-security
  name: Chainflip Domain Security
  slug: chainflip-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Chainflip Vulnerability Disclosure
  slug: chainflip-vulnerability-disclosure
  summary_line: contact published
slug: chainflip
tags:
- Company
- Cryptocurrency
- Blockchain
- DeFi
- Cross-Chain
- Swap
- Bridge
- Lending
- Liquidity
- Web3
website: https://chainflip.io/
---
