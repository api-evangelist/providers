---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: 'The public Substrate JSON-RPC 2.0 interface to the Kusama relay chain. Probed live on 2026-07-19: 130 methods are advertised by rpc_methods, spanning chain (blocks/headers), state (storage, metadata, '
  name: Kusama JSON-RPC API
  slug: json-rpc
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The accounts API from Kusama — 11 operation(s) for accounts.
  name: Kusama Accounts API
  slug: kusama-accounts-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 0
  description: Asset Hub Migration information
  name: Kusama Ahm API
  slug: kusama-ahm-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 1
  description: The blocks API from Kusama — 8 operation(s) for blocks.
  name: Kusama Blocks API
  slug: kusama-blocks-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The contracts API from Kusama — 1 operation(s) for contracts.
  name: Kusama Contracts API
  slug: kusama-contracts-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The coretime API from Kusama — 6 operation(s) for coretime.
  name: Kusama Coretime API
  slug: kusama-coretime-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 2
  description: node connected to sidecar
  name: Kusama Node API
  slug: kusama-node-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 1
  description: pallets employed in the runtime
  name: Kusama Pallets API
  slug: kusama-pallets-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 4
  description: The paras API from Kusama — 9 operation(s) for paras.
  name: Kusama Paras API
  slug: kusama-paras-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc accounts API from Kusama — 5 operation(s) for rc accounts.
  name: Kusama rc accounts API
  slug: kusama-rc-accounts-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: relay chain specific endpoints for asset hub
  name: Kusama Rc API
  slug: kusama-rc-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc blocks API from Kusama — 8 operation(s) for rc blocks.
  name: Kusama rc blocks API
  slug: kusama-rc-blocks-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc node API from Kusama — 3 operation(s) for rc node.
  name: Kusama rc node API
  slug: kusama-rc-node-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc pallets API from Kusama — 13 operation(s) for rc pallets.
  name: Kusama rc pallets API
  slug: kusama-rc-pallets-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc runtime API from Kusama — 5 operation(s) for rc runtime.
  name: Kusama rc runtime API
  slug: kusama-rc-runtime-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc staking API from Kusama — 4 operation(s) for rc staking.
  name: Kusama rc staking API
  slug: kusama-rc-staking-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The rc transaction API from Kusama — 5 operation(s) for rc transaction.
  name: Kusama rc transaction API
  slug: kusama-rc-transaction-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 3
  description: The runtime API from Kusama — 5 operation(s) for runtime.
  name: Kusama Runtime API
  slug: kusama-runtime-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The staking API from Kusama — 4 operation(s) for staking.
  name: Kusama Staking API
  slug: kusama-staking-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  description: The trace API from Kusama — 4 operation(s) for trace.
  name: Kusama Trace API
  slug: kusama-trace-api
- baseURL: https://kusama-rpc.polkadot.io/
  baseurl_source: declared
  conformant_ops: 1
  description: The transaction API from Kusama — 6 operation(s) for transaction.
  name: Kusama Transaction API
  slug: kusama-transaction-api
artifact_total: 52
asyncapis:
- description: The event/streaming surface of the Kusama relay chain, served over WebSocket at wss://kusama-rpc.polkadot.io. Kusama publishes no webhooks — there is no vendor to register a callback URL with. Push de
  name: Kusama JSON-RPC Subscription API
  slug: kusama-jsonrpc-asyncapi
collections:
- collection_type: open
  name: Substrate API Sidecar accounts API
  slug: open-kusama-accounts-api
- collection_type: open
  name: Substrate API Sidecar accounts ahm API
  slug: open-kusama-ahm-api
- collection_type: open
  name: Substrate API Sidecar accounts blocks API
  slug: open-kusama-blocks-api
- collection_type: open
  name: Substrate API Sidecar accounts contracts API
  slug: open-kusama-contracts-api
- collection_type: open
  name: Substrate API Sidecar accounts coretime API
  slug: open-kusama-coretime-api
- collection_type: open
  name: Substrate API Sidecar accounts node API
  slug: open-kusama-node-api
- collection_type: open
  name: Substrate API Sidecar accounts pallets API
  slug: open-kusama-pallets-api
- collection_type: open
  name: Substrate API Sidecar accounts paras API
  slug: open-kusama-paras-api
- collection_type: open
  name: Substrate API Sidecar accounts rc accounts API
  slug: open-kusama-rc-accounts-api
- collection_type: open
  name: Substrate API Sidecar accounts rc API
  slug: open-kusama-rc-api
- collection_type: open
  name: Substrate API Sidecar accounts rc blocks API
  slug: open-kusama-rc-blocks-api
- collection_type: open
  name: Substrate API Sidecar accounts rc node API
  slug: open-kusama-rc-node-api
- collection_type: open
  name: Substrate API Sidecar accounts rc pallets API
  slug: open-kusama-rc-pallets-api
- collection_type: open
  name: Substrate API Sidecar accounts rc runtime API
  slug: open-kusama-rc-runtime-api
- collection_type: open
  name: Substrate API Sidecar accounts rc staking API
  slug: open-kusama-rc-staking-api
- collection_type: open
  name: Substrate API Sidecar accounts rc transaction API
  slug: open-kusama-rc-transaction-api
- collection_type: open
  name: Substrate API Sidecar accounts runtime API
  slug: open-kusama-runtime-api
- collection_type: open
  name: Substrate API Sidecar accounts staking API
  slug: open-kusama-staking-api
- collection_type: open
  name: Substrate API Sidecar accounts trace API
  slug: open-kusama-trace-api
- collection_type: open
  name: Substrate API Sidecar accounts transaction API
  slug: open-kusama-transaction-api
common:
- group: other
  href: https://artifacts.apis.io/kusama/overlays/kusama-sidecar-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kusama-sidecar-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://kusama.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.polkadot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.polkadot.com/chain-interactions/
- group: docs
  title: ''
  type: APIReference
  url: https://paritytech.github.io/json-rpc-interface-spec/
- group: start
  title: ''
  type: GettingStarted
  url: https://wiki.polkadot.com/kusama/kusama-getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.polkadot.com/get-support/
- group: operate
  title: ''
  type: Community
  url: https://forum.polkadot.network/tag/kusama
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paritytech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kusama.network/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kusama.network/privacy
- group: build
  href: https://artifacts.apis.io/kusama/packages/kusama-packages.yml
  title: ''
  type: Packages
  url: packages/kusama-packages.yml
- group: build
  href: https://artifacts.apis.io/kusama/packages/kusama-packages.yml
  title: ''
  type: SDKs
  url: packages/kusama-packages.yml
- group: build
  href: https://artifacts.apis.io/kusama/cli/kusama-cli.yml
  title: ''
  type: CLI
  url: cli/kusama-cli.yml
- group: agent
  href: https://artifacts.apis.io/kusama/mcp/kusama-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kusama-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kusama/llms/kusama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kusama-llms.txt
- group: agent
  href: https://artifacts.apis.io/kusama/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kusama/well-known/kusama-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kusama-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kusama/authentication/kusama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kusama-authentication.yml
- group: design
  href: https://artifacts.apis.io/kusama/conventions/kusama-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kusama-conventions.yml
- group: design
  href: https://artifacts.apis.io/kusama/conventions/kusama-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kusama-conventions.yml
- group: design
  href: https://artifacts.apis.io/kusama/conformance/kusama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kusama-conformance.yml
- group: design
  href: https://artifacts.apis.io/kusama/lifecycle/kusama-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kusama-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kusama/lifecycle/kusama-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kusama-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kusama/changelog/kusama-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kusama-changelog.yml
- group: start
  href: https://artifacts.apis.io/kusama/sandbox/kusama-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kusama-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/kusama/security/kusama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kusama-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kusama/security/kusama-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kusama-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kusama/security/kusama-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kusama-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/kusama/asyncapi/kusama-jsonrpc-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/kusama-jsonrpc-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/kusama/terms/kusama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kusama-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/kusama/data-license/kusama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kusama-data-license.yml
created: '2026-07-17'
description: 'Kusama is the permissionless, unaudited canary network of the Polkadot ecosystem, running the same Polkadot SDK (Substrate/FRAME) runtime as Polkadot but with faster governance, lower barriers to entry, and real economic conditions — it is where runtime upgrades, parachain/coretime mechanics, and governance changes ship first before reaching Polkadot. Its developer surface is a chain interface rather than a hosted SaaS API: a public Substrate JSON-RPC 2.0 endpoint at kusama-rpc.polkadot.io exposing 130 live methods (chain, state, author, system, payment, plus the newer chainHead/archive/transaction v1 families) over HTTP and WebSocket, and a REST projection of the same chain state via Substrate API Sidecar at kusama-public-sidecar.parity-chains.parity.io, documented by a 119-operation OpenAPI 3.0 specification. Access is unauthenticated and public-read; write access happens by submitting SCALE-encoded, key-signed extrinsics. The native token is KSM (12 decimals, SS58 prefix
  2).'
examples:
- key_count: 6
  name: Kusama Jsonrpc Examples
  slug: kusama-jsonrpc-examples
- key_count: 3
  name: Kusama Rpc Methods
  slug: kusama-rpc-methods
image: https://kusama.network/images/kusama-logo-canary-white.png
layout: provider
modified: '2026-07-19'
name: Kusama
nav: Providers
network: true
overview: 'Kusama publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including JSON-RPC API, Accounts API, Ahm API, and 18 more. Tagged areas include Company, Cryptocurrency, Blockchain, Web3, and Polkadot.


  The Kusama catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kusama''s developer surface includes documentation, API reference, getting-started guide, support, CLI, authentication, changelog, and 25 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Kusama API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 11
  slug: kusama-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.54
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 78.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 51.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kusama/kusama-2026-07-25T224336.png
security:
- kind: authentication
  name: Kusama Authentication
  slug: kusama-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Kusama Domain Security
  slug: kusama-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kusama Vulnerability Disclosure
  slug: kusama-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: kusama-explore-chain-state
  slug: kusama-explore-chain-state
- name: kusama-follow-finalized-blocks
  slug: kusama-follow-finalized-blocks
- name: kusama-read-account-state
  slug: kusama-read-account-state
- name: kusama-submit-transaction
  slug: kusama-submit-transaction
slug: kusama
tags:
- Company
- Cryptocurrency
- Blockchain
- Web3
- Polkadot
- Substrate
- JSON-RPC
- Blockchain Data
- Staking
- Governance
- Real-Time
website: https://kusama.network/
---
