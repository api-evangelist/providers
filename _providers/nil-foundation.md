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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Ethereum-style JSON-RPC 2.0 API exposing the =nil; cluster — blocks, transactions (messages), accounts, contract calls, gas pricing, shard enumeration, tokens, and event filters. Read methods require '
  name: =nil; JSON-RPC API
  slug: nil-json-rpc-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/nil-foundation/security/nil-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nil-foundation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nil.foundation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nil.foundation/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nil.foundation/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nil.foundation/nil/references/json-rpc-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nil.foundation/nil/getting-started/prerequisites/
- group: company
  title: ''
  type: Blog
  url: https://nil.foundation/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NilFoundation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nil.foundation/pages/privacy-policy
- group: build
  href: https://artifacts.apis.io/nil-foundation/packages/nil-foundation-packages.yml
  title: ''
  type: SDKs
  url: packages/nil-foundation-packages.yml
- group: build
  href: https://artifacts.apis.io/nil-foundation/packages/nil-foundation-packages.yml
  title: ''
  type: Packages
  url: packages/nil-foundation-packages.yml
- group: build
  href: https://artifacts.apis.io/nil-foundation/cli/nil-foundation-cli.yml
  title: ''
  type: CLI
  url: cli/nil-foundation-cli.yml
- group: agent
  href: https://artifacts.apis.io/nil-foundation/mcp/nil-foundation-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nil-foundation-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nil-foundation/llms/nil-foundation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nil-foundation-llms.txt
- group: auth
  href: https://artifacts.apis.io/nil-foundation/authentication/nil-foundation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nil-foundation-authentication.yml
- group: design
  href: https://artifacts.apis.io/nil-foundation/conventions/nil-foundation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nil-foundation-conventions.yml
- group: design
  href: https://artifacts.apis.io/nil-foundation/conventions/nil-foundation-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nil-foundation-conventions.yml
- group: design
  href: https://artifacts.apis.io/nil-foundation/errors/nil-foundation-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nil-foundation-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nil-foundation/conformance/nil-foundation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nil-foundation-conformance.yml
- group: design
  href: https://artifacts.apis.io/nil-foundation/lifecycle/nil-foundation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nil-foundation-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.nil.foundation/nil/migration-guides/
- group: operate
  href: https://artifacts.apis.io/nil-foundation/changelog/nil-foundation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nil-foundation-changelog.yml
- group: other
  href: https://artifacts.apis.io/nil-foundation/privacy/nil-foundation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nil-foundation-privacy-policy.yml
created: '2026-07-17'
description: =nil; Foundation is the developer of =nil;, an Ethereum Layer 2 blockchain powered by zkSharding that delivers horizontal scalability with built-in cross-shard communication and zero-knowledge proofs. On =nil; all accounts are smart contracts (no EOAs), state is partitioned across execution shards, and correctness is verified with zk proofs while Ethereum provides data availability and consensus. Developers build with Solidity smart contracts and interact with the cluster through an Ethereum-style JSON-RPC 2.0 API, the @nilfoundation/niljs TypeScript client library, the =nil; CLI, and a Hardhat plugin. =nil; Foundation also develops zkLLVM (a zero-knowledge proof circuit compiler) and the Placeholder proof system with an in-EVM verifier. The company is a portfolio company of Polychain Capital.
image: https://nil.foundation/favicon.ico
layout: provider
modified: '2026-07-20'
name: =nil; Foundation
nav: Providers
network: true
overview: '=nil; Foundation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Zk Infrastructure, Blockchain, Layer 2, and Ethereum.


  =nil; Foundation''s developer surface includes documentation, API reference, getting-started guide, engineering blog, CLI, authentication, changelog, and 16 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 26.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 26.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nil-foundation/nil-foundation-2026-08-07T185257.png
security:
- kind: authentication
  name: =nil; Foundation Authentication
  slug: nil-foundation-authentication
  summary_line: none/signature · 2 schemes
- kind: domain-security
  name: =nil; Foundation Domain Security
  slug: nil-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nil-foundation
tags:
- Company
- Zk Infrastructure
- Blockchain
- Layer 2
- Ethereum
- Zero-Knowledge Proofs
- ZK Sharding
- JSON-RPC
- Smart Contracts
- Developer Tools
website: https://nil.foundation
---
