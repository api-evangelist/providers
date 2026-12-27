---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Core gRPC-based API for the XMTP decentralized messaging network. Provides operations for sending and retrieving encrypted group messages, managing MLS key packages, publishing identity updates, and s
  name: XMTP Network gRPC API
  slug: xmtp-network-grpc-api
- description: Client SDK for browsers and Node.js enabling applications to send and receive end-to-end encrypted messages via the XMTP network. Supports wallet-based authentication (EVM-compatible wallets using ECD
  name: XMTP JavaScript/TypeScript SDK
  slug: xmtp-javascripttypescript-sdk
- description: Node.js SDK tailored for building AI agents and bots on the XMTP network. Enables agents to participate in XMTP conversations, respond to messages, and interact with users through encrypted decentrali
  name: XMTP Agent SDK
  slug: xmtp-agent-sdk
- description: 'Native Kotlin SDK for integrating XMTP encrypted messaging into Android applications. Supports wallet-based identity, group conversations, message streaming, and the full XMTP content type system for '
  name: XMTP Android SDK
  slug: xmtp-android-sdk
- description: 'Native Swift SDK for integrating XMTP encrypted messaging into iOS applications. Provides wallet-based authentication, group conversations, real-time message streaming, and comprehensive content type '
  name: XMTP iOS SDK
  slug: xmtp-ios-sdk
- description: Cross-platform SDK for building XMTP encrypted messaging into React Native and Expo applications. Bridges the libxmtp core library to JavaScript, enabling wallet-based messaging, group chats, streamin
  name: XMTP React Native SDK
  slug: xmtp-react-native-sdk
- description: JSON-RPC API for the XMTP Layer-3 appchain built on Arbitrum and settling to Base. Used for smart contract interactions including group management, identity updates, node registration, and fee payment
  name: XMTP App Chain RPC API
  slug: xmtp-app-chain-rpc-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/xmtp/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/xmtp/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xmtp/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.xmtp.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/xmtp/xmtp-js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/xmtp/xmtp-js/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/xmtp/xmtp-js/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/xmtp/xmtp-js/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/xmtp/security/xmtp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xmtp-domain-security.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/xmtp
- group: company
  title: ''
  type: Blog
  url: https://blog.xmtp.org
- group: operate
  title: ''
  type: Community
  url: https://community.xmtp.org
- group: operate
  title: ''
  type: Status
  url: https://status.xmtp.org
- group: other
  title: ''
  type: ImprovementProposals
  url: https://github.com/xmtp/XIPs
- group: operate
  title: ''
  type: DecentralizationRoadmap
  url: https://xmtp.org/decentralization
- group: other
  title: ''
  type: FeeCalculator
  url: https://docs.xmtp.org/fund-agents-apps/calculate-fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xmtp.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xmtp.org/privacy
- group: operate
  title: ''
  type: Contact
  url: https://community.xmtp.org
- group: commercial
  href: https://artifacts.apis.io/xmtp/terms/xmtp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xmtp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xmtp/privacy/xmtp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xmtp-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/xmtp/data-license/xmtp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xmtp-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xmtp/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xmtp/claude-plugins
created: '2026-06-13'
description: XMTP (Extensible Message Transport Protocol) is a decentralized, open messaging protocol that enables end-to-end encrypted communication between Ethereum wallet addresses and other decentralized identifiers. Built on MLS (Messaging Layer Security), XMTP provides developer SDKs and a gRPC-based network API for sending encrypted messages in decentralized applications, AI agents, and Web3 wallets without relying on centralized servers.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://xmtp.org/img/xmtp-icon.png
layout: provider
modified: '2026-06-13'
name: XMTP
nav: Providers
network: true
overview: 'XMTP is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Network gRPC API, and 6 more. Tagged areas include Web3, Messaging, Encryption, Decentralized, and Ethereum.


  XMTP''s developer surface includes GitHub presence, engineering blog, status page, and 21 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 34.2
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 30.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xmtp/xmtp-2026-06-20T201710.png
security:
- kind: domain-security
  name: XMTP Domain Security
  slug: xmtp-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: xmtp
tags:
- Web3
- Messaging
- Encryption
- Decentralized
- Ethereum
- MLS
- Wallets
- Agents
website: https://www.xmtp.org/
---
