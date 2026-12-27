---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Farcaster Agentic Access
  operation_count: 27
  slug: farcaster-agentic-access
  summary_line: 27 operations · 2 acting
api_count: 1
apis:
- description: Query interface for Farcaster's Snapchain network - read casts, reactions, follows, user data, and verifications by FID; submit signed messages; and run a Snapchain node for full replication. Public r
  name: Snapchain / Hub API
  slug: snapchain
- description: JavaScript SDK for building Mini Apps (the evolution of Frames) that run inside Farcaster feeds and clients. Provides host bridge, context, wallet actions, notifications, and analytics for permissionl
  name: Farcaster Mini Apps SDK
  slug: mini-apps-sdk
- description: Authentication flow that lets users sign in to third-party apps with their Farcaster identity, returning a verified FID and optional profile data. Backed by EIP-4361-style signed messages.
  name: Sign In with Farcaster (SIWF)
  slug: siwf
- description: React toolkit wrapping Sign In with Farcaster - provides hooks and components for the QR-code / deep-link handoff to a Farcaster client and returns the verified user context to the host app.
  name: Farcaster AuthKit (React)
  slug: auth-kit
- description: 'Third-party indexer providing hosted Hub access, indexed read APIs (users, casts, channels, feeds), write APIs (publish casts, reactions, follows), webhooks for real-time events, a Node.js SDK, and a '
  name: Neynar Hosted Farcaster API
  slug: neynar
- description: Client-side API exposed by the Warpcast / Farcaster app for client-specific surfaces (channels, mentions, direct casts, mini-app contexts) layered above the Snapchain protocol APIs.
  name: Warpcast / Farcaster Client API
  slug: warpcast-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The Casts API from Farcaster — 4 operation(s) for casts.
  name: Farcaster Casts API
  phrasing_intents:
  - id: getV1CastById
    intent: Get a cast by hash
    question: How do I fetch a single cast from a hash?
  - id: getV1CastsByFid
    intent: List a user's casts
    question: What casts has a Farcaster user posted?
  - id: getV1CastsByParent
    intent: List casts replying to a parent
    question: Which casts reply to a given parent cast?
  - id: getV1CastsByMention
    intent: List casts mentioning a user
    question: Which casts mention a particular Farcaster user?
  phrasing_ops: 4
  slug: farcaster-casts-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The Events API from Farcaster — 2 operation(s) for events.
  name: Farcaster Events API
  phrasing_intents:
  - id: getV1Events
    intent: Stream Snapchain hub events
    question: How do I stream Snapchain events from a shard?
  - id: getV1EventById
    intent: Get a hub event by id
    question: How do I look up a single Snapchain event by its id?
  phrasing_ops: 2
  slug: farcaster-events-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The Info API from Farcaster — 2 operation(s) for info.
  name: Farcaster Info API
  phrasing_intents:
  - id: getV1Info
    intent: Get Snapchain hub info
    question: What version and uptime does my Snapchain hub report?
  - id: getV1Fids
    intent: List FIDs known to the hub
    question: Which user FIDs does my Snapchain hub know about?
  phrasing_ops: 2
  slug: farcaster-info-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The Links API from Farcaster — 3 operation(s) for links.
  name: Farcaster Links API
  phrasing_intents:
  - id: getV1LinkById
    intent: Get a follow between two users
    question: How do I check whether FID 1000 follows FID 2000?
  - id: getV1LinksByFid
    intent: List a user's links
    question: Which casts and reactions has a Farcaster user authored?
  - id: getV1LinksByTargetFid
    intent: List links targeting a user
    question: Who follows a given Farcaster user?
  phrasing_ops: 3
  slug: farcaster-links-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The Reactions API from Farcaster — 4 operation(s) for reactions.
  name: Farcaster Reactions API
  phrasing_intents:
  - id: getV1ReactionById
    intent: Get one reaction by target
    question: How do I look up a single reaction a user cast on a target?
  - id: getV1ReactionsByFid
    intent: List reactions a user authored
    question: What reactions has a given Farcaster user posted?
  - id: getV1ReactionsByCast
    intent: List reactions on a cast
    question: Which reactions has a cast received?
  - id: getV1ReactionsByTarget
    intent: List reactions on a URL
    question: What reactions has a URL received across the network?
  phrasing_ops: 4
  slug: farcaster-reactions-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The Submit API from Farcaster — 3 operation(s) for submit.
  name: Farcaster Submit API
  phrasing_intents:
  - id: postV1SubmitMessage
    intent: Submit a signed message to the Snapchain hub
    question: How do I push a signed cast or reaction onto the Snapchain?
  - id: postV1SubmitBulkMessages
    intent: Submit a batch of signed messages
    question: Can I submit many signed messages in one request?
  - id: postV1ValidateMessage
    intent: Validate a signed message without writing
    question: Can I check a signed message is valid before submitting it?
  phrasing_ops: 3
  slug: farcaster-submit-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The Verifications API from Farcaster — 1 operation(s) for verifications.
  name: Farcaster Verifications API
  phrasing_intents:
  - id: getV1VerificationsByFid
    intent: List a user's verifications
    question: Which wallet addresses are verified for a Farcaster user?
  phrasing_ops: 1
  slug: farcaster-verifications-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The On Chain API from Farcaster — 4 operation(s) for on chain.
  name: Farcaster On Chain API
  phrasing_intents:
  - id: getV1OnChainSignersByFid
    intent: List a FID's on-chain signers
    question: Which wallet addresses are signed to a Farcaster ID?
  - id: getV1OnChainEventsByFid
    intent: List a FID's on-chain events
    question: What on-chain events has a FID been involved in?
  - id: getV1OnChainIdRegistryEventByAddress
    intent: Find the IdRegistry event for a wallet
    question: When did a wallet first register on Farcaster?
  - id: getV1FidAddressType
    intent: Check an address type for a FID
    question: Is a given address the primary or a secondary address for a FID?
  phrasing_ops: 4
  slug: farcaster-on-chain-api
- baseURL: https://snapchain.farcaster.xyz
  baseurl_source: declared
  description: The User Data API from Farcaster — 4 operation(s) for user data.
  name: Farcaster User Data API
  phrasing_intents:
  - id: getV1UserDataByFid
    intent: List a user's data records
    question: What user data records exist for a Farcaster ID?
  - id: getV1StorageLimitsByFid
    intent: Get a user's storage limits
    question: How much storage does a Farcaster user have?
  - id: getV1UserNameProofByName
    intent: Resolve a username proof by name
    question: How do I find the FID behind a username?
  - id: getV1UserNameProofsByFid
    intent: List a user's username proofs
    question: Which usernames has a user claimed?
  phrasing_ops: 4
  slug: farcaster-user-data-api
artifact_total: 36
asyncapis:
- description: ''
  name: Farcaster Webhooks
  slug: farcaster-webhooks
collections:
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts API
  slug: open-farcaster-casts-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts Events API
  slug: open-farcaster-events-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts Info API
  slug: open-farcaster-info-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts Links API
  slug: open-farcaster-links-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts OnChain API
  slug: open-farcaster-onchain-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts Reactions API
  slug: open-farcaster-reactions-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts Submit API
  slug: open-farcaster-submit-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts UserData API
  slug: open-farcaster-userdata-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP Casts Verifications API
  slug: open-farcaster-verifications-api
- collection_type: open
  name: Farcaster Snapchain Hub HTTP API
  slug: open-farcaster
common:
- group: design
  href: https://artifacts.apis.io/farcaster/rules/farcaster-rules.yml
  title: ''
  type: Spectral
  url: rules/farcaster-rules.yml
- group: design
  href: https://artifacts.apis.io/farcaster/vocabulary/farcaster-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farcaster-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/farcaster/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/farcaster/asyncapi/farcaster-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/farcaster-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/farcaster/changelog/farcaster-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/farcaster-changelog.yml
- group: design
  href: https://artifacts.apis.io/farcaster/conventions/farcaster-conventions.yml
  title: ''
  type: Conventions
  url: conventions/farcaster-conventions.yml
- group: auth
  href: https://artifacts.apis.io/farcaster/authentication/farcaster-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farcaster-authentication.yml
- group: design
  href: https://artifacts.apis.io/farcaster/conformance/farcaster-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farcaster-conformance.yml
- group: other
  href: https://artifacts.apis.io/farcaster/overlays/farcaster-casts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/farcaster-casts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/farcaster/llms/farcaster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farcaster-llms.txt
- group: other
  href: https://artifacts.apis.io/farcaster/a2a/farcaster-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/farcaster-a2a.yml
- group: other
  href: https://artifacts.apis.io/farcaster/hosts/farcaster-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farcaster-hosts.yml
- group: build
  href: https://artifacts.apis.io/farcaster/integrations/farcaster-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/farcaster-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/farcaster/vendors/farcaster-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farcaster-vendors.yml
- group: build
  href: https://artifacts.apis.io/farcaster/packages/farcaster-packages.yml
  title: ''
  type: SDKs
  url: packages/farcaster-packages.yml
- group: build
  href: https://artifacts.apis.io/farcaster/packages/farcaster-packages.yml
  title: ''
  type: Packages
  url: packages/farcaster-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farcaster.xyz/~/terms
- group: operate
  title: ''
  type: Support
  url: https://farcaster.xyz/~/support
- group: start
  title: ''
  type: SignUp
  url: https://farcaster.xyz/~/signup
- group: auth
  title: ''
  type: Security
  url: https://farcaster.xyz/~/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farcaster.xyz/~/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://docs.farcaster.xyz/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://miniapps.farcaster.xyz/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/farcaster/security/farcaster-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/farcaster-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/farcaster/capabilities/farcaster-capability-edges.yml
  title: Farcaster Business Capability Map
  type: CapabilityMap
  url: capabilities/farcaster-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/farcaster/plans/farcaster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farcaster-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/farcaster/rate-limits/farcaster-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farcaster-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/farcaster/finops/farcaster-finops.yml
  title: ''
  type: FinOps
  url: finops/farcaster-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://farcaster.xyz/blog/
- group: agent
  href: https://artifacts.apis.io/farcaster/agentic-access/farcaster-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/farcaster-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/farcaster/security/farcaster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farcaster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.farcaster.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.farcaster.xyz/
- group: other
  title: ''
  type: Mini Apps
  url: https://miniapps.farcaster.xyz/
- group: other
  title: ''
  type: Snapchain
  url: https://snapchain.farcaster.xyz/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/farcasterxyz
- group: other
  title: ''
  type: Neynar
  url: https://neynar.com/
created: '2026-05-23'
description: Farcaster is a decentralised social protocol built on Snapchain, an append-only state machine that stores casts, reactions, follows, and user profile data. The protocol publishes a Hub / Snapchain reference implementation, the Mini Apps SDK (formerly Frames) for distributing interactive apps inside Farcaster feeds, Sign In with Farcaster (SIWF) for authentication, and AuthKit for React-based sign-in. The Warpcast client (now rebranded Farcaster app at farcaster.xyz) is the primary consumer surface. Indexer providers such as Neynar host scaled Hub APIs and value-added read / write / webhook APIs at api.neynar.com.
finops:
- has_sources: false
  method: generated
  name: Farcaster Finops
  primary_unit: ''
  service_category: API
  slug: farcaster-finops
  template: true
graphqls:
- description: 'title: Farcaster GraphQL Schema'
  name: Farcaster GraphQL Schema
  slug: farcaster-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/farcaster.png
layout: provider
modified: '2026-10-06'
name: Farcaster
nav: Providers
network: true
overview: 'Farcaster publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Casts API, Events API, Info API, and 12 more. Tagged areas include Farcaster, Social, Decentralized, Protocol, and Mini Apps.


  The Farcaster catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Farcaster''s developer surface includes changelog, authentication, support, signup flow, API reference, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: Farcaster Plans Pricing
  plan_count: 1
  slug: farcaster-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Farcaster Rate Limits
  slug: farcaster-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Farcaster API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: farcaster-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.54
  coverage:
    artifact_dirs: 33
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 58.9
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/farcaster/farcaster-2026-06-20T181039.png
security:
- kind: authentication
  name: Farcaster Authentication
  slug: farcaster-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Farcaster Domain Security
  slug: farcaster-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Farcaster Vulnerability Disclosure
  slug: farcaster-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: farcaster-submit-signed-message
  slug: farcaster-submit-signed-message
  url: https://artifacts.apis.io/farcaster/skills/farcaster-submit-signed-message.md
slug: farcaster
tags:
- Farcaster
- Social
- Decentralized
- Protocol
- Mini Apps
- Frames
- Authentication
- Web3
- SDK
website: https://www.farcaster.xyz/
---
