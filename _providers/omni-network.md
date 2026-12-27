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
- group: company
  title: ''
  type: Website
  url: https://nomina.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.omni.network/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.omni.network/sdk/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.omni.network/sdk/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omni-network
- group: company
  title: ''
  type: Blog
  url: https://nomina.io/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.omni.network/resources
- group: start
  title: ''
  type: SignUp
  url: https://www.nomina.io/waitlist
- group: other
  title: ''
  type: Whitepaper
  url: https://cdn.prod.website-files.com/68641eb30b133c67fe4dd8b8/69a6e35f93904f1afae123a4_nomina.pdf
- group: build
  href: https://artifacts.apis.io/omni-network/packages/omni-network-packages.yml
  title: ''
  type: Packages
  url: packages/omni-network-packages.yml
- group: build
  href: https://artifacts.apis.io/omni-network/packages/omni-network-packages.yml
  title: ''
  type: SDKs
  url: packages/omni-network-packages.yml
- group: agent
  href: https://artifacts.apis.io/omni-network/llms/omni-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omni-network-llms.txt
- group: auth
  href: https://artifacts.apis.io/omni-network/security/omni-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/omni-network-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://nomina.io/bug-bounty
- group: auth
  href: https://artifacts.apis.io/omni-network/security/omni-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omni-network-domain-security.yml
created: '2026-07-17'
description: Omni Network is a crypto interoperability protocol that makes the entire multi-chain ecosystem feel like a single chain for users and developers. Its core product, SolverNet, is a network of solvers that fulfill cross-chain intents on a user's behalf, letting a dApp deployed on one chain be used by people whose funds live on another. Developers integrate SolverNet through the Omni SDK (the @omni-network/core and @omni-network/react TypeScript packages) to bridge, swap, deposit, and bundle arbitrary contract calls across any supported chain from a single frontend. The project is built on a Go/Cosmos-SDK monorepo with Solidity contracts and ships the OMNI ERC-20 token on Ethereum L1. In 2026 the company rebranded from Omni to Nomina, consolidated on Ethereum, and now also operates Nomina, a unified trading terminal for power users trading perpetual futures across decentralized exchanges. It is backed by Pantera Capital, Coinbase Ventures, Jump Crypto, Two Sigma, Spartan Group,
  and Vessel.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omni-network.png
layout: provider
modified: '2026-07-20'
name: Omni Network
nav: Providers
network: true
overview: 'Omni Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Interoperability, and Cross-Chain.


  Omni Network''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omni-network/omni-network-2026-08-07T190147.png
security:
- kind: domain-security
  name: Omni Network Domain Security
  slug: omni-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Omni Network Vulnerability Disclosure
  slug: omni-network-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: omni-network
tags:
- Company
- Cryptocurrency
- Blockchain
- Interoperability
- Cross-Chain
- Intents
- DeFi
- SDK
website: https://nomina.io/
---
