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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API exposed by the Linera node service (run via the linera CLI) that lets web frontends read and mutate the state of the microchains held by a wallet, including GraphQL subscriptions for chain
  name: Linera Node Service (GraphQL)
  slug: linera-node-service-graphql
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/linera-io/linera-protocol/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/linera-io/linera-protocol/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/linera-io/linera-protocol/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/linera-io/linera-protocol/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/zefchain/security/zefchain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zefchain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linera.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://linera.dev
- group: docs
  title: ''
  type: Documentation
  url: https://linera.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://linera.dev/developers/getting_started.html
- group: docs
  title: ''
  type: APIReference
  url: https://linera.dev/developers/core_concepts/node_service.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linera-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/linera-io/linera-protocol
- group: build
  href: https://artifacts.apis.io/zefchain/packages/zefchain-packages.yml
  title: ''
  type: SDKs
  url: packages/zefchain-packages.yml
- group: build
  href: https://artifacts.apis.io/zefchain/packages/zefchain-packages.yml
  title: ''
  type: Packages
  url: packages/zefchain-packages.yml
- group: build
  href: https://artifacts.apis.io/zefchain/cli/zefchain-cli.yml
  title: ''
  type: CLI
  url: cli/zefchain-cli.yml
- group: operate
  href: https://artifacts.apis.io/zefchain/changelog/zefchain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zefchain-changelog.yml
- group: design
  href: https://artifacts.apis.io/zefchain/conformance/zefchain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zefchain-conformance.yml
- group: design
  href: https://artifacts.apis.io/zefchain/lifecycle/zefchain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zefchain-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/zefchain/llms/zefchain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zefchain-llms.txt
created: '2026-07-17'
description: Zefchain Labs is the company behind Linera, a decentralized Web3 protocol designed for highly scalable, low-latency applications using a "microchain" architecture in which each user or application runs its own lightweight chain. Developers build applications in Rust with the open-source Linera SDK, deploy them to a public Testnet, and expose chain state to web frontends through a GraphQL node service. Zefchain also operates Linera Markets, a 24/7 on-chain trading platform. The project (formerly branded Zefchain) is developed in the open at github.com/linera-io under Apache-2.0 and is backed by a16z. This profile was enriched by the API Evangelist pipeline from public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zefchain.png
layout: provider
modified: '2026-07-21'
name: Zefchain
nav: Providers
network: true
overview: 'Zefchain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Web3, Developer Tools, and GraphQL.


  Zefchain''s developer surface includes documentation, getting-started guide, API reference, CLI, changelog, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 2.9
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 21.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 22.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zefchain/zefchain-2026-09-02T171521.png
security:
- kind: domain-security
  name: Zefchain Domain Security
  slug: zefchain-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: zefchain
tags:
- Company
- Blockchain
- Web3
- Developer Tools
- GraphQL
- Rust
- SDK
- Decentralized Infrastructure
website: https://linera.io
---
