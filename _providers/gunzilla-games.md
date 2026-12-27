---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The public Ethereum-compatible JSON-RPC endpoint for the GUNZ L1 chain, an Avalanche subnet running Subnet-EVM. It inherits the full EVM API surface of an Ethereum node (eth_*, net_*, web3_*), plus th
  name: GUNZ Chain JSON-RPC API
  slug: gunz-chain-json-rpc-api
- description: 'GUNZScan is the GUNZ chain block explorer, referenced from Gunzilla''s own chain documentation as the official explorer. It runs Blockscout and exposes three anonymous, machine-readable read surfaces: '
  name: GUNZScan Explorer API
  slug: gunzscan-explorer-api
artifact_total: 10
asyncapis:
- description: ''
  name: Gunzilla Games Gunzscan Events
  slug: gunzilla-games-gunzscan-events
common:
- group: company
  title: ''
  type: Website
  url: https://gunzillagames.com/en/
- group: other
  title: Hiive secondary-market listing
  type: Profile
  url: https://www.hiive.com/securities/gunzilla-games-stock
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gunbygunz.com/develop/
- group: docs
  title: ''
  type: Documentation
  url: https://gunbygunz.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://gunzscan.io/api-docs
- group: company
  title: ''
  type: Blog
  url: https://gameoffthegrid.com/blog/
- group: operate
  title: GUNZ Discord
  type: Support
  url: https://discord.com/invite/gunbygunz
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gunbygunz.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gunbygunz.com/gunz-terms/
- group: agent
  href: https://artifacts.apis.io/gunzilla-games/well-known/gunzilla-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gunzilla-games-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gunzilla-games/well-known/gunzilla-games-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gunzilla-games-security.txt
- group: auth
  href: https://artifacts.apis.io/gunzilla-games/security/gunzilla-games-vulnerability-disclosure.yml
  title: Security contact (RFC 9116 security.txt)
  type: Security
  url: security/gunzilla-games-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gunzilla-games/security/gunzilla-games-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gunzilla-games-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gunzilla-games/security/gunzilla-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gunzilla-games-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gunzilla-games/authentication/gunzilla-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gunzilla-games-authentication.yml
- group: design
  href: https://artifacts.apis.io/gunzilla-games/conventions/gunzilla-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gunzilla-games-conventions.yml
- group: design
  href: https://artifacts.apis.io/gunzilla-games/conventions/gunzilla-games-conventions.yml
  title: Transaction idempotency (EVM nonce replay protection)
  type: Idempotency
  url: conventions/gunzilla-games-conventions.yml
- group: design
  href: https://artifacts.apis.io/gunzilla-games/errors/gunzilla-games-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gunzilla-games-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gunzilla-games/lifecycle/gunzilla-games-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gunzilla-games-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gunzilla-games/conformance/gunzilla-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gunzilla-games-conformance.yml
- group: design
  href: https://artifacts.apis.io/gunzilla-games/data-model/gunzilla-games-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gunzilla-games-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gunzilla-games/rate-limits/gunzilla-games-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gunzilla-games-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/gunzilla-games/sandbox/gunzilla-games-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gunzilla-games-sandbox.yml
- group: build
  href: https://artifacts.apis.io/gunzilla-games/packages/gunzilla-games-packages.yml
  title: ''
  type: Packages
  url: packages/gunzilla-games-packages.yml
- group: docs
  href: https://artifacts.apis.io/gunzilla-games/graphql/gunzilla-games-gunzscan.graphql
  title: ''
  type: GraphQL
  url: graphql/gunzilla-games-gunzscan.graphql
- group: design
  href: https://artifacts.apis.io/gunzilla-games/asyncapi/gunzilla-games-gunzscan-events.yml
  title: GUNZScan event subscriptions (GraphQL over WebSocket)
  type: Webhooks
  url: asyncapi/gunzilla-games-gunzscan-events.yml
- group: agent
  href: https://artifacts.apis.io/gunzilla-games/mcp/gunzilla-games-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gunzilla-games-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gunzilla-games/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gunzilla-games/llms/gunzilla-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gunzilla-games-llms.txt
- group: other
  href: https://artifacts.apis.io/gunzilla-games/privacy/gunzilla-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gunzilla-games-privacy-policy.yml
created: '2026-08-04'
description: 'Gunzilla Games is a AAA game developer founded in 2020 with studios in Frankfurt, Kyiv and London, best known for the cyberpunk battle-royale shooter Off The Grid. Alongside the game the studio operates GUNZ, a permissioned Avalanche L1 (subnet) blockchain purpose-built for game developers, with GUN as its native gas coin. The public technical surface is EVM-shaped: a public Ethereum/Subnet-EVM JSON-RPC node at rpc.gunzchain.io (chain ID 43419), a mirrored Avalanche-hosted RPC, and the GUNZScan block explorer at gunzscan.io, which exposes a Blockscout REST v2 API, an Etherscan-compatible module/action API, an open GraphQL endpoint and a WebSocket subscription surface. A gated marketplace/minting API sits behind api.gunztoken.io.'
image: https://storage.gunbygunz.com/gunz_symbol_320x320.png
layout: provider
modified: '2026-08-04'
name: Gunzilla Games
nav: Providers
network: true
overview: 'Gunzilla Games is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Blockchain, Web3, and EVM.


  The Gunzilla Games catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Gunzilla Games'' developer surface includes documentation, API reference, engineering blog, support, authentication, sandbox, and 24 more developer resources.'
random_paper: 0
rate_limits:
- limit_count: 2
  name: Gunzilla Games Rate Limits
  slug: gunzilla-games-rate-limits
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 42.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 51.0
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 45.2
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gunzilla-games/gunzilla-games-2026-08-07T165902.png
security:
- kind: authentication
  name: Gunzilla Games Authentication
  slug: gunzilla-games-authentication
  summary_line: none/network-allowlist/wallet-signature · 5 schemes
- kind: domain-security
  name: Gunzilla Games Domain Security
  slug: gunzilla-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gunzilla Games Vulnerability Disclosure
  slug: gunzilla-games-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Query and stream the GUNZScan explorer
  slug: gunzilla-games-query-gunzscan-explorer
  url: https://artifacts.apis.io/gunzilla-games/skills/gunzilla-games-query-gunzscan-explorer.md
- name: Read GUNZ chain state
  slug: gunzilla-games-read-gunz-chain-state
  url: https://artifacts.apis.io/gunzilla-games/skills/gunzilla-games-read-gunz-chain-state.md
- name: Submit a GUNZ transaction safely
  slug: gunzilla-games-submit-gunz-transaction
  url: https://artifacts.apis.io/gunzilla-games/skills/gunzilla-games-submit-gunz-transaction.md
slug: gunzilla-games
tags:
- Company
- Gaming
- Blockchain
- Web3
- EVM
- Avalanche
- JSON-RPC
- GraphQL
- Block Explorer
- NFT
- Video Games
website: https://gunzillagames.com/en/
---
