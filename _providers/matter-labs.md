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
    cli: quarter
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
- description: Ethereum-compatible JSON-RPC 2.0 API for the ZKsync Era ZK rollup. Standard eth_* methods plus the ZKsync-specific zks_* namespace (batches, bridging, fee estimation, proofs) over HTTPS POST, with a W
  name: ZKsync Era JSON-RPC API
  slug: zksync-era-json-rpc-api
artifact_total: 4
asyncapis:
- description: Generated from the ZKsync Era pub-sub JSON-RPC documentation. ZKsync Era supports the Ethereum-style eth_subscribe / eth_unsubscribe subscription model over WebSocket. This is a faithful description o
  name: ZKsync Era Pub/Sub (WebSocket) API
  slug: matter-labs-pubsub-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/matter-labs/security/matter-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matter-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matterlabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zksync.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zksync.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zksync.io/zksync-protocol/api
- group: start
  title: ''
  type: Quickstart
  url: https://docs.zksync.io/zksync-network/quick-start/build-a-frontend
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matter-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zksync.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zksync.io/privacy
- group: build
  href: https://artifacts.apis.io/matter-labs/packages/matter-labs-packages.yml
  title: ''
  type: Packages
  url: packages/matter-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/matter-labs/packages/matter-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/matter-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/matter-labs/cli/matter-labs-cli.yml
  title: ''
  type: CLI
  url: cli/matter-labs-cli.yml
- group: auth
  href: https://artifacts.apis.io/matter-labs/authentication/matter-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matter-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/matter-labs/conventions/matter-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matter-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/matter-labs/conformance/matter-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matter-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/matter-labs/errors/matter-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/matter-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/matter-labs/lifecycle/matter-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matter-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/matter-labs/well-known/matter-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matter-labs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/matter-labs/mcp/matter-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/matter-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/matter-labs/llms/matter-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matter-labs-llms.txt
- group: docs
  href: https://artifacts.apis.io/matter-labs/asyncapi/matter-labs-pubsub-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/matter-labs-pubsub-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/matter-labs/terms/matter-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matter-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matter-labs/privacy/matter-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matter-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matter-labs/eligibility/matter-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matter-labs-eligibility.yml
created: '2026-07-17'
description: Matter Labs is the company behind ZKsync, a family of zero-knowledge (ZK) rollup Layer 2 scaling solutions for Ethereum. Its flagship network, ZKsync Era, is an EVM-compatible ZK rollup that inherits Ethereum security while offering low fees and high throughput. For developers ZKsync Era exposes a public, Ethereum-compatible JSON-RPC API (the standard eth_* namespace) extended with a ZKsync-specific zks_* namespace covering L1 batches, L1<->L2 bridging, fee and gas-per-pubdata estimation, token discovery, and Merkle proofs, plus a WebSocket pub/sub surface. First-party SDKs ship for JavaScript/TypeScript (zksync-ethers), Python (zksync2), and Go (zksync2-go), alongside a zksync-cli developer tool and native account-abstraction support. Matter Labs also builds the ZK Stack for launching sovereign ZK chains. The company is backed by a16z.
image: https://avatars.githubusercontent.com/matter-labs
layout: provider
modified: '2026-07-20'
name: Matter Labs
nav: Providers
network: true
overview: 'Matter Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Ethereum, Layer 2, and Zero-Knowledge Proofs.


  The Matter Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Matter Labs'' developer surface includes documentation, API reference, quickstart, CLI, authentication, and 19 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 36.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 65.1
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 37.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matter-labs/matter-labs-2026-07-25T230425.png
security:
- kind: authentication
  name: Matter Labs Authentication
  slug: matter-labs-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Matter Labs Domain Security
  slug: matter-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: matter-labs
tags:
- Company
- Blockchain
- Ethereum
- Layer 2
- Zero-Knowledge Proofs
- Rollup
- JSON-RPC
- Web3
- Cryptography
- Scaling
- Real-Time
website: https://matterlabs.com/
---
