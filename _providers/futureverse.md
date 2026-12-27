---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Relay-compliant GraphQL API for the Asset Register — a metadata ledger that defines what an asset is, what it can do, and which environments it works in, across chains and for off-chain assets. 29 que
  name: Futureverse Asset Register API
  slug: futureverse-asset-register-api
- description: FuturePass is Futureverse's smart-wallet identity system, exposed to developers as a standards compliant OpenID Connect provider. The discovery document at login.futureverse.app advertises authorizati
  name: FuturePass Identity (OpenID Connect)
  slug: futurepass-identity-openid-connect
- description: Public archive-node RPC for The Root Network mainnet, exposing both the Substrate JSON-RPC surface (author, babe, chain, state, system and custom nft/dex/fee-proxy methods over HTTP and WebSocket) and
  name: The Root Network Node RPC
  slug: the-root-network-node-rpc
- description: Remote, unauthenticated Model Context Protocol server on the documentation host exposing three tools — documentation search, a read-only virtual filesystem over the docs corpus, and a feedback submitt
  name: The Root Network Documentation MCP Server
  slug: the-root-network-documentation-mcp-server
- baseURL: https://ar-api.futureverse.app/graphql
  baseurl_source: declared
  description: Public campaign detail. Campaigns group quests but hold no balances.
  name: Futureverse Campaigns API
  slug: futureverse-campaigns-api
- baseURL: https://ar-api.futureverse.app/graphql
  baseurl_source: declared
  description: Quest detail, public quest discovery, and point allocation.
  name: Futureverse Quests API
  slug: futureverse-quests-api
artifact_total: 17
asyncapis:
- description: ''
  name: Futureverse Asset Register Events
  slug: futureverse-asset-register-events
common:
- group: company
  title: ''
  type: Website
  url: https://www.futureverse.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.therootnetwork.com/intro
- group: docs
  title: ''
  type: Documentation
  url: https://docs.therootnetwork.com/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.therootnetwork.com/build/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.therootnetwork.com/build/substrate/api-reference/json-rpc
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.therootnetwork.com/changelog
- group: operate
  href: https://artifacts.apis.io/futureverse/changelog/futureverse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/futureverse-changelog.yml
- group: agent
  href: https://artifacts.apis.io/futureverse/llms/futureverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futureverse-llms.txt
- group: other
  href: https://artifacts.apis.io/futureverse/a2a/futureverse-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/futureverse-a2a.yml
- group: agent
  href: https://artifacts.apis.io/futureverse/well-known/futureverse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/futureverse-well-known.yml
- group: build
  href: https://artifacts.apis.io/futureverse/packages/futureverse-packages.yml
  title: ''
  type: Packages
  url: packages/futureverse-packages.yml
- group: build
  href: https://artifacts.apis.io/futureverse/packages/futureverse-packages.yml
  title: ''
  type: SDKs
  url: packages/futureverse-packages.yml
- group: design
  href: https://artifacts.apis.io/futureverse/components/futureverse-components.yml
  title: ''
  type: Components
  url: components/futureverse-components.yml
- group: auth
  href: https://artifacts.apis.io/futureverse/authentication/futureverse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/futureverse-authentication.yml
- group: auth
  href: https://artifacts.apis.io/futureverse/scopes/futureverse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/futureverse-scopes.yml
- group: design
  href: https://artifacts.apis.io/futureverse/conventions/futureverse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/futureverse-conventions.yml
- group: design
  href: https://artifacts.apis.io/futureverse/conformance/futureverse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/futureverse-conformance.yml
- group: design
  href: https://artifacts.apis.io/futureverse/errors/futureverse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/futureverse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/futureverse/lifecycle/futureverse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/futureverse-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/futureverse/data-model/futureverse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/futureverse-data-model.yml
- group: design
  href: https://artifacts.apis.io/futureverse/asyncapi/futureverse-asset-register-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/futureverse-asset-register-events.yml
- group: start
  href: https://artifacts.apis.io/futureverse/sandbox/futureverse-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/futureverse-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/futureverse/plans/futureverse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/futureverse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/futureverse/rate-limits/futureverse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/futureverse-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/futureverse/security/futureverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futureverse-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/futureverse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/TheRootNetwork
- group: other
  title: ''
  type: Listing
  url: https://www.hiive.com/securities/futureverse-stock
created: '2026-08-16'
description: 'Futureverse is a New Zealand-founded "open metaverse" technology company that rolled up eleven startups after a US$54M raise in 2023 and built The Root Network (TRN), a Substrate-based layer-1 blockchain with an EVM layer, any-token gas, and native NFT/SFT, DEX and bridge protocols. Its developer surface is three products: the Asset Register, a Relay-compliant GraphQL API for cross-chain asset metadata, schemas and asset-to-asset links; FuturePass, an OpenID Connect identity and smart-wallet provider; and RootRewards, a points/quest REST API for partner applications. Futureverse Corporation was placed in receivership on 2025-09-30 and in liquidation on 2025-12-16. Its corporate website and its original developer documentation host are both offline, but the TRN documentation, the Asset Register GraphQL endpoint, the FuturePass OIDC provider, the mainnet RPC nodes and 35 npm packages remain live and publicly reachable.'
image: https://mintlify.s3.us-west-1.amazonaws.com/therootnetwork/images/trn-hero.png
layout: provider
mcp_servers:
- description: ''
  name: Futureverse MCP Server
  slug: mcp
modified: '2026-08-16'
name: Futureverse
nav: Providers
network: true
overview: 'Futureverse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Campaigns API, Quests API, and 4 more. Tagged areas include Blockchain, Web3, Metaverse, Digital Assets, and NFT.


  The Futureverse catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Futureverse''s developer surface includes documentation, getting-started guide, API reference, changelog, authentication, sandbox, support, and 21 more developer resources.'
plans:
- name: Futureverse Plans Pricing
  plan_count: 0
  slug: futureverse-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Futureverse Rate Limits
  slug: futureverse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Futureverse API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: futureverse-rules
scopes:
- name: Futureverse Scopes
  scope_count: 2
  slug: futureverse-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.38
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 30.9
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 33.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/futureverse/futureverse-2026-08-17T080945.png
security:
- kind: authentication
  name: Futureverse Authentication
  slug: futureverse-authentication
  summary_line: openIdConnect/oauth2/apiKey/http · 6 schemes
- kind: domain-security
  name: Futureverse Domain Security
  slug: futureverse-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: futureverse-read-asset-tree
  slug: futureverse-read-asset-tree
  url: https://artifacts.apis.io/futureverse/skills/futureverse-read-asset-tree.md
- name: futureverse-submit-asset-transaction
  slug: futureverse-submit-asset-transaction
  url: https://artifacts.apis.io/futureverse/skills/futureverse-submit-asset-transaction.md
- name: futureverse-subscribe-to-asset-events
  slug: futureverse-subscribe-to-asset-events
  url: https://artifacts.apis.io/futureverse/skills/futureverse-subscribe-to-asset-events.md
slug: futureverse
tags:
- Blockchain
- Web3
- Metaverse
- Digital Assets
- NFT
- GraphQL
- Identity
- OpenID Connect
- Asset Registry
- Layer 1
- EVM
- Gaming
- Agent-Native
- MCP
- A2A
website: https://www.futureverse.com/
---
