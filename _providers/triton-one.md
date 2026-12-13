---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Triton One Agentic Access
  operation_count: 23
  slug: triton-one-agentic-access
  summary_line: 23 operations · 16 acting
api_count: 3
apis:
- description: Dragon's Mouth — Triton's high-performance Solana streaming gRPC service. Subscribe to slots, blocks, transactions, accounts, and blockmeta updates over a single bidirectional gRPC stream. Open-source
  name: Triton One Yellowstone gRPC (Dragon's Mouth)
  slug: triton-one-yellowstone-grpc
- description: Fumarole — persistent Yellowstone streams with gap-free reconnect and 4-day server-side cache. Built for consumers that must not miss events across client restarts or network blips.
  name: Triton One Fumarole Persistent Streams
  slug: triton-one-fumarole
- description: Whirligig — Triton's enhanced WebSocket layer over Solana RPC. Adds the missing transactionSubscribe stream and hardened account/slot subscribe behaviour with stable backpressure.
  name: Triton One Whirligig WebSockets
  slug: triton-one-whirligig-websockets
- description: Old Faithful — content-addressable, queryable archive of all Solana history from genesis. Complete-ledger queries in milliseconds, flat-rate pricing across all epochs and methods. Open-source server a
  name: Triton One Old Faithful Historical Archive
  slug: triton-one-old-faithful
- description: Cascade — high-performance transaction delivery network leveraging Solana's Stake-Weighted Quality of Service (SWQoS). Routes transactions through reserved, private connection pools of staked validato
  name: Triton One Cascade Transaction Delivery
  slug: triton-one-cascade
- description: Hosted trading APIs available on the Triton platform — Pyth Hermes price feeds, Jito bundle simulation, Metis Swap, and Titan Swap. Metered separately under the unified PAYG pricing model.
  name: Triton One Trading APIs
  slug: triton-one-trading-apis
- baseURL: https://customers.triton.one/api/v1
  baseurl_source: declared
  description: Manage customer accounts.
  name: Triton One Accounts API
  slug: triton-one-accounts-api
- baseURL: https://customers.triton.one/api/v1
  baseurl_source: declared
  description: Manage on-chain address watch lists for collections and Merkle trees.
  name: Triton One AddressWatchLists API
  slug: triton-one-addresswatchlists-api
- baseURL: https://customers.triton.one/api/v1
  baseurl_source: declared
  description: Read methods for compressed and standard digital assets.
  name: Triton One Assets API
  slug: triton-one-assets-api
- baseURL: https://customers.triton.one/api/v1
  baseurl_source: declared
  description: Manage RPC endpoints attached to subscriptions.
  name: Triton One Endpoints API
  slug: triton-one-endpoints-api
- baseURL: https://customers.triton.one/api/v1
  baseurl_source: declared
  description: Manage subscriptions (Developer, Mainnet-Shared, Mainnet-Dedicated).
  name: Triton One Subscriptions API
  slug: triton-one-subscriptions-api
- baseURL: https://customers.triton.one/api/v1
  baseurl_source: declared
  description: Manage RPC consumption tokens.
  name: Triton One Tokens API
  slug: triton-one-tokens-api
artifact_total: 68
collections:
- collection_type: postman
  name: Triton One Customers Accounts API
  slug: postman-triton-one-accounts-api
- collection_type: postman
  name: Triton One Customers Accounts AddressWatchLists API
  slug: postman-triton-one-addresswatchlists-api
- collection_type: postman
  name: Triton One Customers Accounts Assets API
  slug: postman-triton-one-assets-api
- collection_type: postman
  name: Triton One Customers Accounts Endpoints API
  slug: postman-triton-one-endpoints-api
- collection_type: postman
  name: Triton One Customers Accounts Standard API
  slug: postman-triton-one-standard-api
- collection_type: postman
  name: Triton One Customers Accounts Subscriptions API
  slug: postman-triton-one-subscriptions-api
- collection_type: postman
  name: Triton One Customers Accounts Tokens API
  slug: postman-triton-one-tokens-api
- collection_type: open
  name: Triton One Customers Accounts API
  slug: open-triton-one-accounts-api
- collection_type: open
  name: Triton One Customers Accounts AddressWatchLists API
  slug: open-triton-one-addresswatchlists-api
- collection_type: open
  name: Triton One Customers Accounts Assets API
  slug: open-triton-one-assets-api
- collection_type: open
  name: Triton One Customers API
  slug: open-triton-one-customers-api
- collection_type: open
  name: Triton One Digital Assets API
  slug: open-triton-one-digital-assets-api
- collection_type: open
  name: Triton One Customers Accounts Endpoints API
  slug: open-triton-one-endpoints-api
- collection_type: open
  name: Triton One Solana RPC API
  slug: open-triton-one-solana-rpc-api
- collection_type: open
  name: Triton One Customers Accounts Standard API
  slug: open-triton-one-standard-api
- collection_type: open
  name: Triton One Customers Accounts Subscriptions API
  slug: open-triton-one-subscriptions-api
- collection_type: open
  name: Triton One Customers Accounts Tokens API
  slug: open-triton-one-tokens-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.triton.one/rss/
- group: other
  href: https://artifacts.apis.io/triton-one/capabilities/triton-one-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/triton-one-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.triton.one/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/triton-one/overview
- group: agent
  href: https://artifacts.apis.io/triton-one/agentic-access/triton-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/triton-one-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/triton-one/security/triton-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triton-one-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/triton-one/authentication/triton-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triton-one-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://triton.one
- group: docs
  title: ''
  type: Documentation
  url: https://docs.triton.one
- group: commercial
  title: ''
  type: Pricing
  url: https://triton.one/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.triton.one
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rpcpool
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triton-one
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/triton_one
- group: operate
  title: ''
  type: Support
  url: mailto:support@triton.one
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.triton.one/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triton.one/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.triton.one/core-features/privacy-and-security
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.triton.one/core-features/ratelimits
- group: auth
  title: ''
  type: Authentication
  url: https://docs.triton.one/account-management/api-access/auth-and-headers
- group: other
  title: ''
  type: Tiers
  url: https://docs.triton.one/account-management/api-access/rate-tiers
- group: build
  title: ''
  type: SDKs
  url: https://github.com/rpcpool/yellowstone-grpc
- group: build
  title: ''
  type: SDKs
  url: https://github.com/rpcpool/yellowstone-vixen
- group: build
  title: ''
  type: SDKs
  url: https://github.com/rpcpool/yellowstone-jet
- group: build
  title: ''
  type: SDKs
  url: https://github.com/rpcpool/yellowstone-fumarole
- group: build
  title: ''
  type: SDKs
  url: https://github.com/rpcpool/yellowstone-faithful
- group: build
  title: ''
  type: Tools
  url: https://github.com/rpcpool/solana-rpc-ansible
- group: commercial
  title: ''
  type: Plans
  url: https://plans/triton-one-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://rate-limits/triton-one-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://finops/triton-one-finops.yml
created: '2026-05-25'
description: Triton One is a high-performance Solana RPC and blockchain infrastructure provider operating globally distributed bare-metal node networks for Solana, Pythnet, Sui, and Monad. Beyond standard Solana JSON-RPC, Triton ships the Yellowstone ecosystem — Dragon's Mouth gRPC streaming, Whirligig WebSockets, Fumarole persistent streams, Old Faithful historical archive, Steamboat custom indexes, Vixen program parsing, Jet QUIC transaction sending, and Shield transaction policies — plus the hosted Metaplex Digital Assets API, Cascade SWQoS transaction delivery, and trading APIs (Pyth Hermes, Jito bundles, Metis, Titan). The Customers REST API at customers.triton.one programmatically manages accounts, subscriptions, endpoints, tokens, address watch lists, and rate tiers. Pricing is a single unified pay-as-you-go model with a $125 prepaid deposit and no tier gating.
features:
- Global bare-metal node network across 10+ tier-one data centers with GeoDNS routing and auto-failover
- Multi-chain coverage Solana, Pythnet (1,700+ price feeds), Sui, and Monad
- Three subscription types Developer (devnet/testnet), Mainnet-Shared, and Mainnet-Dedicated
- Five rate tiers free, tier1, tier2, tier3, and dedi (dedicated)
- Yellowstone Dragon's Mouth gRPC streaming for slots/blocks/transactions/accounts/blockmeta
- Whirligig WebSocket with transactionSubscribe — the missing Solana subscription
- Fumarole persistent streams with gap-free reconnect and 4-day cache
- Old Faithful complete-ledger archive queryable in milliseconds from genesis
- Submillisecond reads from head cache for recent history
- Steamboat custom indexes built automatically from query patterns
- Vixen Solana program parsing toolkit with Codama parser generation
- getTransactionsForAddress — single-call consolidated address history with slot/blockTime/status/tokenAccounts filters
- Improved getRecentPrioritizationFees with percentile parameter (1-10000)
- Cascade transaction delivery with Stake-Weighted Quality of Service routing
- Shield on-chain transaction policy enforcement
- Metaplex Digital Assets API hosted via the Photon indexer
- Trading APIs Pyth Hermes, Jito bundle simulation, Metis Swap, Titan Swap, Titan Prime
- Validator services vote account setup, node identity protection, NGINX proxy guidance
- Customers REST API at customers.triton.one for accounts, subscriptions, endpoints, tokens, watch lists
- Token-scoped role model reseller, operator, read-only
- Address watch lists for collections and Merkle trees
- Unified PAYG pricing — no tiers, no feature gating, no overage premiums
- $125 USD minimum prepaid deposit valid for 12 months
- $0.08/GB bandwidth across all services
- 1-1 senior engineer support included on every account
- Open-source Yellowstone components on github.com/rpcpool under AGPL-3.0 / Apache-2.0 / MIT
finops:
- has_sources: true
  method: derived
  name: Triton One Finops
  primary_unit: gb + million calls
  service_category: ''
  slug: triton-one-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/triton-one.png
json_schemas:
- name: Triton One Account
  property_count: 13
  slug: triton-one-account
- name: Triton One RPC Endpoint
  property_count: 7
  slug: triton-one-endpoint
- name: Triton One Subscription
  property_count: 8
  slug: triton-one-subscription
- name: Triton One RPC Token
  property_count: 7
  slug: triton-one-token
jsonld:
- class_count: 30
  name: Triton One Context
  property_count: 0
  slug: triton-one-context
layout: provider
modified: '2026-10-06'
name: Triton One
nav: Providers
network: true
overview: 'Triton One publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, AddressWatchLists API, Assets API, and 9 more. Tagged areas include Solana, RPC, Blockchain, Web3, and Streaming.


  The Triton One catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Triton One''s developer surface includes authentication, developer portal, documentation, pricing, support, getting-started guide, tooling, and 23 more developer resources.'
plans:
- name: Triton One Plans Pricing
  plan_count: 8
  slug: triton-one-plans-pricing
- name: Triton One Price Estimates
  plan_count: 0
  slug: triton-one-price-estimates
random_paper: 3
rate_limits:
- limit_count: 0
  name: Triton One Rate Limits
  slug: triton-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Triton One — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: triton-one-jsonschema-spectral-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.3
    catalog_earned_first_party: 12.0
    catalog_gap: 44.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 48.9
    contract_governance: 9.8
    contract_quality: 67.0
    developer_ergonomics: 64.0
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/triton-one/triton-one-2026-06-20T195737.png
security:
- kind: authentication
  name: Triton One Authentication
  slug: triton-one-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Triton One Domain Security
  slug: triton-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triton-one
tags:
- Solana
- RPC
- Blockchain
- Web3
- Streaming
- Yellowstone
- Validator
- gRPC
- Pythnet
- Sui
- Monad
website: https://www.triton.one/
---
