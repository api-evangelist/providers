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
    auth_clarity: open
    cli: half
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
  score: 9.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted public REST API (the block-explorer and faucet backend) exposing blocks, transactions, and network data with a list/object JSON envelope and cursor-style pagination. No authentication required '
  name: Iron Fish Public REST API
  slug: iron-fish-public-rest-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://ironfish.network/learn/blog/feed.rss
- group: company
  title: ''
  type: Website
  url: https://ironfish.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ironfish.network/developers/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://ironfish.network/developers/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://ironfish.network/developers/documentation/integration_rpc
- group: start
  title: ''
  type: GettingStarted
  url: https://ironfish.network/developers/documentation/install-npm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iron-fish
- group: company
  title: ''
  type: Blog
  url: https://ironfish.network/learn/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.ironfish.network/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ironfish.network/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ironfish.network/privacy-policy
- group: other
  title: ''
  type: Whitepaper
  url: https://ironfish.network/learn/whitepaper
- group: build
  href: https://artifacts.apis.io/iron-fish/packages/iron-fish-packages.yml
  title: ''
  type: Packages
  url: packages/iron-fish-packages.yml
- group: build
  href: https://artifacts.apis.io/iron-fish/packages/iron-fish-packages.yml
  title: ''
  type: SDKs
  url: packages/iron-fish-packages.yml
- group: build
  href: https://artifacts.apis.io/iron-fish/cli/iron-fish-cli.yml
  title: ''
  type: CLI
  url: cli/iron-fish-cli.yml
- group: auth
  href: https://artifacts.apis.io/iron-fish/authentication/iron-fish-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iron-fish-authentication.yml
- group: design
  href: https://artifacts.apis.io/iron-fish/conventions/iron-fish-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iron-fish-conventions.yml
- group: operate
  href: https://artifacts.apis.io/iron-fish/changelog/iron-fish-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/iron-fish-changelog.yml
- group: agent
  href: https://artifacts.apis.io/iron-fish/llms/iron-fish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iron-fish-llms.txt
- group: auth
  href: https://artifacts.apis.io/iron-fish/security/iron-fish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iron-fish-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/iron-fish/terms/iron-fish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iron-fish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iron-fish/privacy/iron-fish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iron-fish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iron-fish/eligibility/iron-fish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iron-fish-eligibility.yml
created: '2026-07-17'
description: Iron Fish is a zero-knowledge Layer 1 blockchain that brings optional, best-in-class privacy to cryptocurrency. Built on zk-SNARK cryptography, it lets anyone send, receive, and bridge assets privately across 20+ EVM-compatible chains while running their own node. For developers, Iron Fish exposes a self-hosted node RPC server (over TCP, IPC, and HTTP with JSON and streaming responses) organized into chain, wallet, node, peer, miner, config, event, mempool, and worker namespaces, plus a hosted public REST API at api.ironfish.network powering the block explorer and faucet. Integration is supported by a first-party JavaScript SDK (@ironfish/sdk), Rust/Node bindings, and the ironfish CLI for node operation, wallet management, mining, and multisig. Backed by a16z and Electric Capital.
image: https://avatars.githubusercontent.com/u/43299557?v=4
layout: provider
modified: '2026-10-06'
name: Iron Fish
nav: Providers
network: true
overview: 'Iron Fish is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Cryptocurrency, Privacy, Zero Knowledge, and Layer 1.


  Iron Fish''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, authentication, and 16 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 19.5
      score: 11.5
      weight: 0.15
    base: 23.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 47.7
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iron-fish/iron-fish-2026-07-25T222911.png
security:
- kind: authentication
  name: Iron Fish Authentication
  slug: iron-fish-authentication
  summary_line: none · 2 schemes
- kind: domain-security
  name: Iron Fish Domain Security
  slug: iron-fish-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: iron-fish
tags:
- Blockchain
- Cryptocurrency
- Privacy
- Zero Knowledge
- Layer 1
- Web3
- RPC
- Wallets
website: https://ironfish.network/
---
