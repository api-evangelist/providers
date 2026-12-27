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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The public REST and WebSocket API served by Espresso query services and nodes (Tide Disco framework). Comprises independent modules — availability (Tiramisu DA blocks/headers/payloads/VID), node, stat
  name: Espresso Network Query Service API
  slug: espresso-network-query-service-api
artifact_total: 4
asyncapis:
- description: ''
  name: Espresso Events Webhooks
  slug: espresso-events-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.espressosys.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.espressosys.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.espressosys.com/network/developer/espresso-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.espressosys.com/network/developer/espresso-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.espressosys.com/network/learn/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EspressoSystems
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@espressosys
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.espressosys.com/network/network/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.espressosys.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/DRfcHRnnBz
- group: agent
  href: https://artifacts.apis.io/espresso/llms/espresso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/espresso-llms.txt
- group: auth
  href: https://artifacts.apis.io/espresso/authentication/espresso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/espresso-authentication.yml
- group: design
  href: https://artifacts.apis.io/espresso/conventions/espresso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/espresso-conventions.yml
- group: operate
  href: https://artifacts.apis.io/espresso/changelog/espresso-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/espresso-changelog.yml
- group: design
  href: https://artifacts.apis.io/espresso/lifecycle/espresso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/espresso-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/espresso/conformance/espresso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/espresso-conformance.yml
- group: auth
  href: https://artifacts.apis.io/espresso/security/espresso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/espresso-domain-security.yml
- group: design
  href: https://artifacts.apis.io/espresso/asyncapi/espresso-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/espresso-events-webhooks.yml
- group: other
  href: https://artifacts.apis.io/espresso/privacy/espresso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/espresso-privacy-policy.yml
created: '2026-07-17'
description: Espresso Systems builds the Espresso Network, a high-performance consensus and sequencing layer that gives rollups and institution-grade financial applications real-time settlement (~3 second finality) without sacrificing control, privacy, or connectivity to global onchain liquidity. The network is a permissionless delegated-proof-of-stake system (Mainnet 1.0, live) built on the HotShot BFT consensus protocol and the Tiramisu data-availability layer, confirming transactions for integrated Arbitrum Nitro/Orbit and OP Stack chains. Espresso nodes and query services expose a public, no-auth REST + WebSocket API (built on the Tide Disco framework) across modules for availability, node state, consensus status, catchup, explorer, events streaming, and transaction submission. The API is served on both the Ethereum-mainnet-anchored Mainnet and the Sepolia-anchored Decaf testnet, with content negotiation between JSON and binary and URL-path major versioning (v0 → v1).
image: https://www.espressosys.com/
layout: provider
modified: '2026-07-19'
name: Espresso
nav: Providers
network: true
overview: 'Espresso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Web3, Infrastructure, and Consensus.


  The Espresso catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Espresso''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, support, authentication, and 12 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.97
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 34.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/espresso/espresso-2026-07-25T213631.png
security:
- kind: authentication
  name: Espresso Authentication
  slug: espresso-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Espresso Domain Security
  slug: espresso-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: espresso
tags:
- Company
- Blockchain
- Web3
- Infrastructure
- Consensus
- Sequencer
- Rollup
- Data Availability
- Ethereum
- DeFi
- REST API
- Cryptography
website: https://www.espressosys.com/
---
