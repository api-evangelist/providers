---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: AT Protocol Agentic Access
  operation_count: 37
  slug: atproto-agentic-access
  summary_line: 37 operations · 11 acting
api_count: 2
apis:
- description: Public WebSocket event stream providing real-time access to all public activity on the AT Protocol network, including posts, likes, follows, and other repository events. No API key is required to subs
  name: AT Protocol Firehose (Event Stream)
  slug: firehose
- baseURL: https://public.api.bsky.app/xrpc
  baseurl_source: contract
  conformant_ops: 0
  description: Actor (user) profile, search, and preference operations
  name: AT Protocol Actor API
  slug: atproto-actor-api
- baseURL: https://public.api.bsky.app/xrpc
  baseurl_source: contract
  description: Feed, post, timeline, and content operations
  name: AT Protocol Feed API
  slug: atproto-feed-api
- baseURL: https://public.api.bsky.app/xrpc
  baseurl_source: contract
  description: Graph operations — follows, blocks, lists, and mutes
  name: AT Protocol Graph API
  slug: atproto-graph-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: declared
  description: DID and handle resolution, identity management
  name: AT Protocol Identity API
  slug: atproto-identity-api
- baseURL: https://public.api.bsky.app/xrpc
  baseurl_source: contract
  description: Notification management
  name: AT Protocol Notification API
  slug: atproto-notification-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: declared
  description: Repository management, record CRUD operations
  name: AT Protocol Repo API
  slug: atproto-repo-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: declared
  conformant_ops: 1
  description: Server management, session creation, account administration
  name: AT Protocol Server API
  slug: atproto-server-api
- baseURL: https://bsky.social/xrpc
  baseurl_source: declared
  description: Data synchronization, firehose, blob access
  name: AT Protocol Sync API
  slug: atproto-sync-api
- description: XRPC is the AT Protocol's HTTP-based remote procedure call layer. All protocol interactions — querying records, writing records, subscribing to streams, resolving identity, moderating content — are ex
  name: AT Protocol XRPC API
  slug: atproto-xrpc
- description: Lexicon is the schema definition language for AT Protocol. Every record type, XRPC method, and event subscription on the network is described by a Lexicon document, which acts as both contract and cod
  name: AT Protocol Lexicon Schemas
  slug: lexicon
- description: The PDS hosts a user's repository of signed records and exposes the com.atproto.* XRPC methods for account creation, authentication, record CRUD, blob upload, and repository sync. A PDS is the home se
  name: Personal Data Server (PDS) API
  slug: pds-api
- description: The Relay aggregates the com.atproto.sync.subscribeRepos firehose across PDS hosts and re-broadcasts the combined event stream over WebSocket. AppViews and indexers subscribe to a Relay to get a near-
  name: AT Protocol Relay & Firehose
  slug: relay-firehose
- description: The Bluesky AppView indexes the firehose and exposes the app.bsky.* XRPC methods that the Bluesky client (and any compatible client) uses to render timelines, threads, profiles, notifications, search,
  name: Bluesky AppView API
  slug: bsky-appview
- description: 'Identity in AT Protocol is anchored in DIDs (did:plc or did:web), with human-readable handles resolved through DNS TXT records or well-known HTTP endpoints. The protocol specifies how DIDs map to PDS '
  name: AT Protocol Identity (DID & Handles)
  slug: identity-did
artifact_total: 58
collections:
- collection_type: open
  name: Bluesky Application API (app.bsky) actor API
  slug: open-atproto-actor-api
- collection_type: open
  name: Bluesky Application API (app.bsky) actor feed API
  slug: open-atproto-feed-api
- collection_type: open
  name: Bluesky Application API (app.bsky) actor graph API
  slug: open-atproto-graph-api
- collection_type: open
  name: Bluesky Application API (app.bsky) actor identity API
  slug: open-atproto-identity-api
- collection_type: open
  name: Bluesky Application API (app.bsky) actor notification API
  slug: open-atproto-notification-api
- collection_type: open
  name: Bluesky Application API (app.bsky) actor repo API
  slug: open-atproto-repo-api
- collection_type: open
  name: Bluesky Application API (app.bsky) actor server API
  slug: open-atproto-server-api
- collection_type: open
  name: Bluesky Application API (app.bsky) actor sync API
  slug: open-atproto-sync-api
common:
- group: agent
  href: https://artifacts.apis.io/atproto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/atproto/rules/atproto-rules.yml
  title: ''
  type: Spectral
  url: rules/atproto-rules.yml
- group: design
  href: https://artifacts.apis.io/atproto/rules/atproto-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/atproto-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/atproto/json-ld/atproto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atproto-context.jsonld
- group: design
  href: https://artifacts.apis.io/atproto/vocabulary/atproto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atproto-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/atproto/data-model/atproto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atproto-data-model.yml
- group: design
  href: https://artifacts.apis.io/atproto/errors/atproto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atproto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atproto/conformance/atproto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atproto-conformance.yml
- group: other
  href: https://artifacts.apis.io/atproto/overlays/atproto-feed-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atproto-feed-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/atproto/well-known/atproto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atproto-well-known.yml
- group: other
  href: https://artifacts.apis.io/atproto/hosts/atproto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atproto-hosts.yml
- group: other
  href: https://artifacts.apis.io/atproto/vendors/atproto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atproto-vendors.yml
- group: build
  href: https://artifacts.apis.io/atproto/packages/atproto-packages.yml
  title: ''
  type: Packages
  url: packages/atproto-packages.yml
- group: agent
  href: https://artifacts.apis.io/atproto/agentic-access/atproto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atproto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/atproto/security/atproto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atproto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atproto/authentication/atproto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atproto-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://atproto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://atproto.com/guides/overview
- group: company
  title: ''
  type: Blog
  url: https://atproto.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bluesky-social
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bluesky-pbc
- group: other
  title: ''
  type: X
  url: https://twitter.com/at_protocol
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bsky.app/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/bluesky-social/atproto/tree/main/packages
- group: build
  title: ''
  type: SDKs
  url: https://github.com/bluesky-social/indigo
- group: commercial
  href: https://artifacts.apis.io/atproto/plans/atproto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atproto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atproto/rate-limits/atproto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atproto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atproto/finops/atproto-finops.yml
  title: ''
  type: FinOps
  url: finops/atproto-finops.yml
created: '2026-06-12'
description: AT Protocol (Authenticated Transfer Protocol) is an open, federated social networking protocol developed by Bluesky Social PBC that powers the Bluesky social network and its 40M+ users. The protocol defines a public HTTP API surface via XRPC (cross-resolver protocol calls) organized under Lexicon schemas that cover identity (DIDs and handles), repository management, feed generation, labeling, and moderation. Developers can tap into a public firehose WebSocket event stream without API keys, and write operations use OAuth 2.0 or JWT bearer tokens for authentication. All data is stored in user-owned signed repositories and is 100% publicly accessible, making the protocol suitable for building social apps, feed generators, labelers, and bots.
examples:
- key_count: 4
  name: AT Protocol Createrecord Example
  slug: atproto-createRecord-example
- key_count: 4
  name: AT Protocol Createsession Example
  slug: atproto-createSession-example
- key_count: 4
  name: AT Protocol Getprofile Example
  slug: atproto-getProfile-example
- key_count: 4
  name: AT Protocol Gettimeline Example
  slug: atproto-getTimeline-example
finops:
- has_sources: true
  method: generated
  name: AT Protocol Finops
  primary_unit: ''
  service_category: Social Networking
  slug: atproto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atproto.png
json_schemas:
- name: AccountStatus
  property_count: 9
  slug: atproto-account-status
- name: BlobRef
  property_count: 4
  slug: atproto-blob-ref
- name: CreateAccountInput
  property_count: 8
  slug: atproto-create-account-input
- name: CreateRecordInput
  property_count: 6
  slug: atproto-create-record-input
- name: CreateSessionInput
  property_count: 4
  slug: atproto-create-session-input
- name: FeedViewPost
  property_count: 4
  slug: atproto-feed-view-post
- name: Like
  property_count: 3
  slug: atproto-like
- name: Notification
  property_count: 9
  slug: atproto-notification
- name: Bluesky Post (app.bsky.feed.post)
  property_count: 9
  slug: atproto-post
- name: PostView
  property_count: 13
  slug: atproto-post-view
- name: Bluesky Profile View Detailed (app.bsky.actor.defs#profileViewDetailed)
  property_count: 14
  slug: atproto-profile
- name: ProfileViewDetailed
  property_count: 14
  slug: atproto-profile-view-detailed
- name: ProfileView
  property_count: 10
  slug: atproto-profile-view
- name: PutRecordInput
  property_count: 7
  slug: atproto-put-record-input
- name: RecordRef
  property_count: 4
  slug: atproto-record-ref
- name: RepoDescription
  property_count: 5
  slug: atproto-repo-description
- name: RepoRecord
  property_count: 3
  slug: atproto-repo-record
- name: RepoRef
  property_count: 5
  slug: atproto-repo-ref
- name: ServerDescription
  property_count: 6
  slug: atproto-server-description
- name: SessionInfo
  property_count: 8
  slug: atproto-session-info
- name: AT Protocol Session
  property_count: 10
  slug: atproto-session
jsonld:
- class_count: 17
  name: Atproto Context
  property_count: 43
  slug: atproto-context
layout: provider
modified: '2026-06-12'
name: AT Protocol
nav: Providers
network: true
overview: 'AT Protocol publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Actor API, Feed API, Graph API, and 12 more. Tagged areas include Social Network, Decentralized, Federated, Open Source, and Bluesky.


  The AT Protocol catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AT Protocol''s developer surface includes authentication, documentation, engineering blog, and 25 more developer resources.'
plans:
- name: AT Protocol Plans Pricing
  plan_count: 3
  slug: atproto-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 17
  name: AT Protocol Rate Limits
  slug: atproto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AT Protocol — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: atproto-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: AT Protocol API Rules
  rule_count: 69
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 7
  slug: atproto-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.19
  coverage:
    artifact_dirs: 31
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 70.8
    developer_ergonomics: 39.0
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atproto/atproto-2026-08-17T122416.png
security:
- kind: authentication
  name: AT Protocol Authentication
  slug: atproto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AT Protocol Domain Security
  slug: atproto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: atproto-server-manage-session
  slug: atproto-server-manage-session
  url: https://artifacts.apis.io/atproto/skills/atproto-server-manage-session.md
slug: atproto
tags:
- Social Network
- Decentralized
- Federated
- Open Source
- Bluesky
- Fediverse
- Identity
- XRPC
- Lexicon
website: https://atproto.com/
---
