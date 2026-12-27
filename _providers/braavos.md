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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/braavos/security/braavos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braavos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://braavos.app/
- group: company
  title: ''
  type: Blog
  url: https://braavos.app/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://braavos.app/faq/
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/9Ks7V5DN9z
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myBraavos
- group: build
  href: https://artifacts.apis.io/braavos/packages/braavos-packages.yml
  title: ''
  type: Packages
  url: packages/braavos-packages.yml
- group: build
  href: https://artifacts.apis.io/braavos/packages/braavos-packages.yml
  title: ''
  type: SDKs
  url: packages/braavos-packages.yml
- group: auth
  href: https://artifacts.apis.io/braavos/security/braavos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/braavos-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://braavos.app/braavos-wallet-bug-bounty-program/
- group: agent
  href: https://artifacts.apis.io/braavos/llms/braavos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braavos-llms.txt
created: '2026-07-17'
description: 'Braavos is a self-custody smart-contract wallet for Bitcoin and Starknet, available as a browser extension and mobile app. Built on Starknet account abstraction, it adds hardware-backed two-factor signing (mobile secure element and passkeys), session keys for dApps, gas abstraction, in-wallet swaps, staking, and fiat on-ramp. Its developer surface is the injected Starknet wallet API (get-starknet), the Braavos Cairo account contracts, and first-party JavaScript libraries (session keys, deeplinks, StarkNet URLs, dApp metadata) published under the myBraavos GitHub organization. Braavos does not publish a hosted REST API or OpenAPI. Sector: crypto. Backed by Pantera Capital.'
image: https://braavos.app/wp-content/uploads/2023/01/braavos-logo.png
layout: provider
modified: '2026-07-18'
name: Braavos
nav: Providers
network: true
overview: 'Braavos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Wallets, Blockchain, and Starknet.


  Braavos'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.4
      facet: regulatory
      mean: 19.5
      score: 10.2
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/braavos/braavos-2026-07-25T203656.png
security:
- kind: domain-security
  name: Braavos Domain Security
  slug: braavos-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Braavos Vulnerability Disclosure
  slug: braavos-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: braavos
tags:
- Company
- Cryptocurrency
- Wallets
- Blockchain
- Starknet
- Bitcoin
- Self-Custody
- Account Abstraction
- Web3
website: https://braavos.app/
---
