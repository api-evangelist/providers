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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The HTTP surface an Exonum node serves. The explorer service exposes REST endpoints under /api/explorer (blocks, block, transactions, call_status) plus a WebSocket interface for submitting signed tran
  name: Exonum Node HTTP API
  slug: exonum-node-http-api
artifact_total: 4
asyncapis:
- description: ''
  name: Bitfury Group Exonum Events
  slug: bitfury-group-exonum-events
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/exonum/exonum/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/exonum/exonum/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/exonum/exonum/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/exonum/exonum/blob/master/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://bitfury.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://exonum.com/developers.html
- group: docs
  title: ''
  type: Documentation
  url: https://exonum.com/doc/version/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rs/exonum-explorer-service/latest/exonum_explorer_service/api/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://exonum.com/doc/version/latest/get-started/design-overview/
- group: operate
  title: ''
  type: Support
  url: https://gitter.im/exonum/exonum
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exonum
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/exonum/exonum
- group: operate
  title: ''
  type: Roadmap
  url: https://exonum.com/doc/version/latest/roadmap/
- group: operate
  title: ''
  type: FAQ
  url: https://exonum.com/faq.html
- group: commercial
  title: ''
  type: License
  url: https://github.com/exonum/exonum/blob/master/LICENSE
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitfury.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitfury.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://bitfury.com/news
- group: operate
  title: ''
  type: Contact
  url: https://bitfury.com/contacts
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/bitfury-group_stock/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/exonum/exonum/blob/master/CHANGELOG.md
- group: operate
  href: https://artifacts.apis.io/bitfury-group/changelog/bitfury-group-changelog.yml
  title: Exonum changelog (captured)
  type: ChangeLog
  url: changelog/bitfury-group-changelog.yml
- group: build
  href: https://artifacts.apis.io/bitfury-group/packages/bitfury-group-packages.yml
  title: ''
  type: Packages
  url: packages/bitfury-group-packages.yml
- group: build
  href: https://artifacts.apis.io/bitfury-group/packages/bitfury-group-packages.yml
  title: Exonum light clients and framework packages (Rust, JavaScript, Python, Java)
  type: SDKs
  url: packages/bitfury-group-packages.yml
- group: build
  href: https://artifacts.apis.io/bitfury-group/cli/bitfury-group-cli.yml
  title: exonum-cli node management tool
  type: CLI
  url: cli/bitfury-group-cli.yml
- group: start
  href: https://artifacts.apis.io/bitfury-group/sandbox/bitfury-group-sandbox.yml
  title: Exonum testkit and run-dev local node
  type: Sandbox
  url: sandbox/bitfury-group-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/bitfury-group/authentication/bitfury-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitfury-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitfury-group/conventions/bitfury-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bitfury-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/bitfury-group/errors/bitfury-group-problem-types.yml
  title: Exonum execution error catalog
  type: ErrorCatalog
  url: errors/bitfury-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitfury-group/lifecycle/bitfury-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitfury-group-lifecycle.yml
- group: operate
  title: Exonum artifact versioning and method-removal policy
  type: Deprecation
  url: https://exonum.com/doc/version/latest/advanced/versioning/
- group: design
  href: https://artifacts.apis.io/bitfury-group/conformance/bitfury-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitfury-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitfury-group/data-model/bitfury-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitfury-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitfury-group/asyncapi/bitfury-group-exonum-events.yml
  title: Exonum explorer WebSocket event subscriptions (pub/sub; no HTTP webhooks)
  type: Webhooks
  url: asyncapi/bitfury-group-exonum-events.yml
- group: auth
  href: https://artifacts.apis.io/bitfury-group/security/bitfury-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitfury-group-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bitfury-group/llms/bitfury-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitfury-group-llms.txt
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-blockchain.proto
  title: exonum.Block, TxLocation, CallInBlock, consensus Config
  type: Protobuf
  url: grpc/bitfury-group-exonum-blockchain.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-messages.proto
  title: exonum consensus messages (SignedMessage, CoreMessage, Precommit)
  type: Protobuf
  url: grpc/bitfury-group-exonum-messages.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-crypto-types.proto
  title: exonum.crypto types (Hash, PublicKey, Signature)
  type: Protobuf
  url: grpc/bitfury-group-exonum-crypto-types.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-runtime-base.proto
  title: exonum.runtime base (CallInfo, AnyTx, ArtifactId, InstanceSpec)
  type: Protobuf
  url: grpc/bitfury-group-exonum-runtime-base.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-runtime-auth.proto
  title: exonum.runtime auth (Caller)
  type: Protobuf
  url: grpc/bitfury-group-exonum-runtime-auth.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-runtime-errors.proto
  title: exonum.runtime errors (ErrorKind, ExecutionError, CallSite)
  type: Protobuf
  url: grpc/bitfury-group-exonum-runtime-errors.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-runtime-lifecycle.proto
  title: exonum.runtime service lifecycle (ArtifactState, InstanceStatus, migrations)
  type: Protobuf
  url: grpc/bitfury-group-exonum-runtime-lifecycle.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-proofs.proto
  title: exonum proofs (BlockProof, IndexProof, CallProof)
  type: Protobuf
  url: grpc/bitfury-group-exonum-proofs.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-proof-list_proof.proto
  title: exonum merkelized list proof
  type: Protobuf
  url: grpc/bitfury-group-exonum-proof-list_proof.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-proof-map_proof.proto
  title: exonum merkelized map proof
  type: Protobuf
  url: grpc/bitfury-group-exonum-proof-map_proof.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-key_value_sequence.proto
  title: exonum key-value sequence
  type: Protobuf
  url: grpc/bitfury-group-exonum-key_value_sequence.proto
- group: other
  href: https://artifacts.apis.io/bitfury-group/grpc/bitfury-group-exonum-common-bit_vec.proto
  title: exonum common BitVec
  type: Protobuf
  url: grpc/bitfury-group-exonum-common-bit_vec.proto
- group: commercial
  href: https://artifacts.apis.io/bitfury-group/terms/bitfury-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitfury-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitfury-group/privacy/bitfury-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitfury-group-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bitfury-group/data-license/bitfury-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitfury-group-data-license.yml
created: '2026-07-31'
description: 'Bitfury Group is a blockchain technology company founded in 2011 as one of the earliest Bitcoin mining hardware makers and full-cycle infrastructure providers, and now operating as a technology incubator headquartered in London with data-center and hardware operations behind Bitcoin transaction processing. Its developer-facing surface is Exonum, the open-source (Apache-2.0) framework Bitfury Group Limited built for private and permissioned blockchain applications: an Exonum node exposes REST and WebSocket endpoints through its explorer service, system API plugin, supervisor and time-oracle services, and ships light clients for JavaScript, Python and Java plus a Rust crate family, a node CLI and published Protobuf message definitions. Bitfury also anchors permissioned chains into the Bitcoin blockchain and incubates Cipher Mining, Crystal, LiquidStack and Axelera AI.'
image: https://bitfury.com/assets/img/logo.svg
layout: provider
modified: '2026-07-31'
name: BitFury
nav: Providers
network: true
overview: 'BitFury is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Bitcoin, Cryptocurrency, and Distributed Ledger.


  The BitFury catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  BitFury''s developer surface includes documentation, API reference, getting-started guide, support, FAQ, engineering blog, changelog, and 44 more developer resources.'
random_paper: 15
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 41.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.24
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 74.4
    discoverability: 57.1
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 42.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitfury-group/bitfury-group-2026-08-07T162553.png
security:
- kind: authentication
  name: BitFury Authentication
  slug: bitfury-group-authentication
  summary_line: signature/network-partition/transport-encryption · 4 schemes
- kind: domain-security
  name: BitFury Domain Security
  slug: bitfury-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bitfury-group
tags:
- Company
- Blockchain
- Bitcoin
- Cryptocurrency
- Distributed Ledger
- Permissioned Blockchain
- Open Source
- Data Center
- Mining Hardware
- Enterprise Blockchain
website: https://bitfury.com/
---
