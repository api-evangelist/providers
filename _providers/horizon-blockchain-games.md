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
  - '{''url'': ''https://horizongames.net/'', ''status'': 301, ''note'': ''declared website redirects to https://sequence.xyz/ — a different registrable domain (horizongames.net -> sequence.xyz), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 272
  human_in_the_loop: 0
  name: Horizon Blockchain Games Agentic Access
  operation_count: 302
  slug: horizon-blockchain-games-agentic-access
  summary_line: 302 operations · 272 acting
api_count: 7
apis:
- baseURL: https://mainnet-indexer.sequence.app
  baseurl_source: declared
  description: The Analytics API from Horizon Blockchain Games — 177 operation(s) for analytics.
  name: Horizon Blockchain Games Analytics API
  slug: horizon-blockchain-games-analytics-api
- baseURL: https://mainnet-indexer.sequence.app
  baseurl_source: declared
  description: The Marketplace API from Horizon Blockchain Games — 34 operation(s) for marketplace.
  name: Horizon Blockchain Games Marketplace API
  slug: horizon-blockchain-games-marketplace-api
- baseURL: https://mainnet-indexer.sequence.app
  baseurl_source: declared
  description: Endpoints accessible by passing your project-access-key in the header. This is injected whenever you login automatically.
  name: Horizon Blockchain Games Public API
  slug: horizon-blockchain-games-public-api
- baseURL: https://mainnet-indexer.sequence.app
  baseurl_source: declared
  description: The Rpc API from Horizon Blockchain Games — 32 operation(s) for rpc.
  name: Horizon Blockchain Games Rpc API
  slug: horizon-blockchain-games-rpc-api
- baseURL: https://mainnet-indexer.sequence.app
  baseurl_source: declared
  description: Endpoints that require a Sequence service token intended to be secret. You can manually generate one on Sequence Builder and pass it as a Bearer Token.
  name: Horizon Blockchain Games Secret API
  slug: horizon-blockchain-games-secret-api
artifact_total: 18
asyncapis:
- description: ''
  name: Horizon Blockchain Games Webhooks
  slug: horizon-blockchain-games-webhooks
collections:
- collection_type: open
  name: Api Analytics API
  slug: open-horizon-blockchain-games-analytics-api
- collection_type: open
  name: Api Analytics Marketplace API
  slug: open-horizon-blockchain-games-marketplace-api
- collection_type: open
  name: Api Analytics public API
  slug: open-horizon-blockchain-games-public-api
- collection_type: open
  name: Api Analytics Rpc API
  slug: open-horizon-blockchain-games-rpc-api
- collection_type: open
  name: Api Analytics secret API
  slug: open-horizon-blockchain-games-secret-api
common:
- group: other
  href: https://artifacts.apis.io/horizon-blockchain-games/overlays/horizon-blockchain-games-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/horizon-blockchain-games-analytics-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://horizongames.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sequence.build
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sequence.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sequence.xyz/api-references/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sequence.xyz/solutions/builder/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.sequence.xyz/en/
- group: company
  title: ''
  type: Blog
  url: https://sequence.xyz/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0xsequence
- group: commercial
  title: ''
  type: Pricing
  url: https://sequence.xyz/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sequence.build
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sequence.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sequence.xyz/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sequence.info
- group: auth
  href: https://artifacts.apis.io/horizon-blockchain-games/authentication/horizon-blockchain-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/horizon-blockchain-games-authentication.yml
- group: auth
  href: https://artifacts.apis.io/horizon-blockchain-games/security/horizon-blockchain-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horizon-blockchain-games-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/horizon-blockchain-games/agentic-access/horizon-blockchain-games-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/horizon-blockchain-games-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/horizon-blockchain-games/packages/horizon-blockchain-games-packages.yml
  title: ''
  type: Packages
  url: packages/horizon-blockchain-games-packages.yml
- group: build
  href: https://artifacts.apis.io/horizon-blockchain-games/packages/horizon-blockchain-games-packages.yml
  title: ''
  type: SDKs
  url: packages/horizon-blockchain-games-packages.yml
- group: agent
  href: https://artifacts.apis.io/horizon-blockchain-games/llms/horizon-blockchain-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horizon-blockchain-games-llms.txt
- group: design
  href: https://artifacts.apis.io/horizon-blockchain-games/conformance/horizon-blockchain-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/horizon-blockchain-games-conformance.yml
- group: design
  href: https://artifacts.apis.io/horizon-blockchain-games/errors/horizon-blockchain-games-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/horizon-blockchain-games-error-codes.yml
- group: design
  href: https://artifacts.apis.io/horizon-blockchain-games/lifecycle/horizon-blockchain-games-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/horizon-blockchain-games-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/horizon-blockchain-games/lifecycle/horizon-blockchain-games-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/horizon-blockchain-games-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/horizon-blockchain-games/conventions/horizon-blockchain-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/horizon-blockchain-games-conventions.yml
- group: operate
  href: https://artifacts.apis.io/horizon-blockchain-games/changelog/horizon-blockchain-games-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/horizon-blockchain-games-changelog.yml
- group: start
  href: https://artifacts.apis.io/horizon-blockchain-games/sandbox/horizon-blockchain-games-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/horizon-blockchain-games-sandbox.yml
- group: design
  href: https://artifacts.apis.io/horizon-blockchain-games/components/horizon-blockchain-games-components.yml
  title: ''
  type: Components
  url: components/horizon-blockchain-games-components.yml
- group: design
  href: https://artifacts.apis.io/horizon-blockchain-games/data-model/horizon-blockchain-games-data-model.yml
  title: ''
  type: DataModel
  url: data-model/horizon-blockchain-games-data-model.yml
- group: agent
  href: https://artifacts.apis.io/horizon-blockchain-games/mcp/horizon-blockchain-games-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/horizon-blockchain-games-mcp.yml
- group: design
  href: https://artifacts.apis.io/horizon-blockchain-games/asyncapi/horizon-blockchain-games-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/horizon-blockchain-games-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/horizon-blockchain-games/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Horizon Blockchain Games is the web3 gaming studio and infrastructure company behind Skyweaver and the Sequence platform (sequence.xyz / 0xsequence) — a modular, open-source web3 development stack for onchain apps, DeFi, stablecoins, and games. Sequence unifies smart-contract wallets, embedded Wallet-as-a-Service, 1-click cross-chain payments, an NFT marketplace, a multi-chain indexer, token metadata, a transaction relayer with gas sponsorship, a node gateway, analytics, and SDKs for Web, Unity, Unreal, React Native, and Go. Its APIs are webrpc JSON-RPC-over-HTTP services spanning 40+ EVM chains, authenticated with project access keys. Sequence was acquired by Polygon Labs. This profile was enriched by the API Evangelist pipeline from Sequence's public developer surface.
image: https://sequence.xyz/favicon.ico
layout: provider
modified: '2026-07-19'
name: Horizon Blockchain Games
nav: Providers
network: true
overview: 'Horizon Blockchain Games publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Marketplace API, Public API, and 2 more. Tagged areas include Company, Consumer, Blockchain, Web3, and Gaming.


  The Horizon Blockchain Games catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Horizon Blockchain Games'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Horizon Blockchain Games API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: horizon-blockchain-games-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.92
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 40.5
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/horizon-blockchain-games/horizon-blockchain-games-2026-07-25T221424.png
security:
- kind: authentication
  name: Horizon Blockchain Games Authentication
  slug: horizon-blockchain-games-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Horizon Blockchain Games Domain Security
  slug: horizon-blockchain-games-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Browse marketplace listings and offers (Sequence Marketplace)
  slug: horizon-blockchain-games-browse-marketplace
- name: Fetch token and contract metadata (Sequence Metadata)
  slug: horizon-blockchain-games-fetch-nft-metadata
- name: Query wallet token balances and history (Sequence Indexer)
  slug: horizon-blockchain-games-query-token-balances
slug: horizon-blockchain-games
tags:
- Company
- Consumer
- Blockchain
- Web3
- Gaming
- NFT
- Wallets
- Cryptocurrency
- Smart Contracts
- Marketplace
- Developer Tools
- Ethereum
website: https://horizongames.net/
---
