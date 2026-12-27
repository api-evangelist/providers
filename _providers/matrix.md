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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Matrix Agentic Access
  operation_count: 20
  slug: matrix-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- description: REST API used by Matrix clients to communicate with a homeserver, covering login, room creation and management, message sending, sync, device management, end-to-end encryption, and push notifications.
  name: Matrix Client-Server API
  slug: client-server-api
- description: Federation API that lets Matrix homeservers exchange events, presence, and key information with one another over signed JSON requests.
  name: Matrix Server-Server (Federation) API
  slug: server-server-api
- description: API used by application services (bridges, bots) to integrate with a homeserver, claim namespaces, and exchange events.
  name: Matrix Application Service API
  slug: application-service-api
- description: API for looking up Matrix user IDs from third-party identifiers such as email addresses and phone numbers via federated identity servers.
  name: Matrix Identity Service API
  slug: identity-service-api
- description: Push Gateway API homeservers use to deliver notifications to mobile push services on behalf of Matrix clients.
  name: Matrix Push Gateway API
  slug: push-gateway-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Account API from Matrix — 1 operation(s) for account.
  name: Matrix Account API
  phrasing_intents:
  - id: whoami
    intent: Get the user ID of the logged-in account
    question: Which Matrix user ID am I logged in as?
  phrasing_ops: 1
  slug: matrix-account-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Capabilities API from Matrix — 1 operation(s) for capabilities.
  name: Matrix Capabilities API
  phrasing_intents:
  - id: getCapabilities
    intent: Query the server's capabilities
    question: What features does my homeserver support?
  phrasing_ops: 1
  slug: matrix-capabilities-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The CreateRoom API from Matrix — 1 operation(s) for createroom.
  name: Matrix CreateRoom API
  phrasing_intents:
  - id: createRoom
    intent: Create a new room
    question: How do I create a new Matrix room?
  phrasing_ops: 1
  slug: matrix-createroom-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Devices API from Matrix — 1 operation(s) for devices.
  name: Matrix Devices API
  phrasing_intents:
  - id: listDevices
    intent: List my own devices
    question: Which devices have I registered on this account?
  phrasing_ops: 1
  slug: matrix-devices-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Directory API from Matrix — 1 operation(s) for directory.
  name: Matrix Directory API
  phrasing_intents:
  - id: getRoomIdByAlias
    intent: Look up a room ID by alias
    question: How do I find the room ID behind a room alias?
  phrasing_ops: 1
  slug: matrix-directory-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Join API from Matrix — 1 operation(s) for join.
  name: Matrix Join API
  phrasing_intents:
  - id: joinRoom
    intent: Join a room by ID or alias
    question: How do I join a room by its alias?
  phrasing_ops: 1
  slug: matrix-join-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Keys API from Matrix — 1 operation(s) for keys.
  name: Matrix Keys API
  phrasing_intents:
  - id: uploadKeys
    intent: Upload end-to-end encryption keys
    question: How do I upload my device's end-to-end encryption keys to the homeserver?
  phrasing_ops: 1
  slug: matrix-keys-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  conformant_ops: 0
  description: The Login API from Matrix — 1 operation(s) for login.
  name: Matrix Login API
  phrasing_intents:
  - id: getLoginFlows
    intent: List login flows a homeserver supports
    question: Which login flows does my homeserver support?
  - id: login
    intent: Log in and get an access token
    question: How do I log in to a Matrix homeserver and get an access token?
  phrasing_ops: 2
  slug: matrix-login-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Logout API from Matrix — 1 operation(s) for logout.
  name: Matrix Logout API
  phrasing_intents:
  - id: logout
    intent: Invalidate the current access token
    question: How do I log out of a Matrix client and invalidate my access token?
  phrasing_ops: 1
  slug: matrix-logout-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Profile API from Matrix — 2 operation(s) for profile.
  name: Matrix Profile API
  phrasing_intents:
  - id: getProfile
    intent: Get a user's profile
    question: How do I see a user's display name and avatar?
  - id: setProfileField
    intent: Set a user's display name or avatar
    question: How do I change my display name?
  phrasing_ops: 2
  slug: matrix-profile-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  conformant_ops: 0
  description: The PublicRooms API from Matrix — 1 operation(s) for publicrooms.
  name: Matrix PublicRooms API
  phrasing_intents:
  - id: getPublicRooms
    intent: List public rooms on the homeserver
    question: Which public rooms are listed in my homeserver's directory?
  phrasing_ops: 1
  slug: matrix-publicrooms-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Refresh API from Matrix — 1 operation(s) for refresh.
  name: Matrix Refresh API
  phrasing_intents:
  - id: refresh
    intent: Refresh an access token
    question: How do I get a new access token when the old one expired?
  phrasing_ops: 1
  slug: matrix-refresh-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Register API from Matrix — 1 operation(s) for register.
  name: Matrix Register API
  phrasing_intents:
  - id: register
    intent: Register a new user account
    question: How do I sign up a new user on a Matrix homeserver?
  phrasing_ops: 1
  slug: matrix-register-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Rooms API from Matrix — 4 operation(s) for rooms.
  name: Matrix Rooms API
  phrasing_intents:
  - id: leaveRoom
    intent: Leave a room
    question: How do I leave a room I no longer want to be in?
  - id: inviteToRoom
    intent: Invite a user to a room
    question: How do I invite someone to a room?
  - id: sendRoomEvent
    intent: Send a message to a room
    question: How do I send a message to a room?
  - id: getRoomMessages
    intent: Get a room's message history
    question: How do I read the message history of a room?
  phrasing_ops: 4
  slug: matrix-rooms-api
- baseURL: https://matrix.org/_matrix/client
  baseurl_source: declared
  description: The Sync API from Matrix — 1 operation(s) for sync.
  name: Matrix Sync API
  phrasing_intents:
  - id: sync
    intent: Synchronize client state with the server
    question: How does a Matrix client pull new messages and events from the server?
  phrasing_ops: 1
  slug: matrix-sync-api
artifact_total: 45
asyncapis:
- description: AsyncAPI description of the Matrix Client-Server sync mechanism. Matrix delivers real-time events to clients through the `/_matrix/client/v3/sync` endpoint, which is a long-lived HTTPS GET request (HT
  name: Matrix Client-Server Sync API
  slug: matrix-sync-asyncapi
collections:
- collection_type: open
  name: Matrix Client-Server Account API
  slug: open-matrix-account-api
- collection_type: open
  name: Matrix Client-Server Account Capabilities API
  slug: open-matrix-capabilities-api
- collection_type: open
  name: Matrix Client-Server Account CreateRoom API
  slug: open-matrix-createroom-api
- collection_type: open
  name: Matrix Client-Server Account Devices API
  slug: open-matrix-devices-api
- collection_type: open
  name: Matrix Client-Server Account Directory API
  slug: open-matrix-directory-api
- collection_type: open
  name: Matrix Client-Server Account Join API
  slug: open-matrix-join-api
- collection_type: open
  name: Matrix Client-Server Account Keys API
  slug: open-matrix-keys-api
- collection_type: open
  name: Matrix Client-Server Account Login API
  slug: open-matrix-login-api
- collection_type: open
  name: Matrix Client-Server Account Logout API
  slug: open-matrix-logout-api
- collection_type: open
  name: Matrix Client-Server Account Profile API
  slug: open-matrix-profile-api
- collection_type: open
  name: Matrix Client-Server Account PublicRooms API
  slug: open-matrix-publicrooms-api
- collection_type: open
  name: Matrix Client-Server Account Refresh API
  slug: open-matrix-refresh-api
- collection_type: open
  name: Matrix Client-Server Account Register API
  slug: open-matrix-register-api
- collection_type: open
  name: Matrix Client-Server Account Rooms API
  slug: open-matrix-rooms-api
- collection_type: open
  name: Matrix Client-Server Account Sync API
  slug: open-matrix-sync-api
- collection_type: open
  name: Matrix Client-Server API
  slug: open-matrix
common:
- group: agent
  href: https://artifacts.apis.io/matrix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/matrix/packages/matrix-packages.yml
  title: ''
  type: Packages
  url: packages/matrix-packages.yml
- group: design
  href: https://artifacts.apis.io/matrix/rules/matrix-rules.yml
  title: ''
  type: Spectral
  url: rules/matrix-rules.yml
- group: design
  href: https://artifacts.apis.io/matrix/rules/matrix-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/matrix-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/matrix/vocabulary/matrix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/matrix-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/matrix/asyncapi/matrix-sync-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/matrix-sync-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/matrix/changelog/matrix-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/matrix-changelog.yml
- group: design
  href: https://artifacts.apis.io/matrix/conformance/matrix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matrix-conformance.yml
- group: other
  href: https://artifacts.apis.io/matrix/overlays/matrix-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/matrix-account-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/matrix/well-known/matrix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/matrix-security.txt
- group: agent
  href: https://artifacts.apis.io/matrix/well-known/matrix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matrix-well-known.yml
- group: other
  href: https://artifacts.apis.io/matrix/hosts/matrix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matrix-hosts.yml
- group: build
  href: https://artifacts.apis.io/matrix/integrations/matrix-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/matrix-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/matrix/vendors/matrix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matrix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matrix.org/blog/2025/07/terms-update/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.matrix.org/
- group: auth
  title: ''
  type: Security
  url: https://matrix.org/category/security/
- group: build
  title: ''
  type: SDKs
  url: https://matrix.org/ecosystem/sdks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matrix.org/legal/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://matrix.org/homeserver/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://matrix.org/category/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://matrix.org/category/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://matrix.org/blog/2016/02/10/advanced-synapse-setup-with-let-s-encrypt/
- group: other
  href: https://artifacts.apis.io/matrix/capabilities/matrix-capability-edges.yml
  title: Matrix Business Capability Map
  type: CapabilityMap
  url: capabilities/matrix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/matrix/agentic-access/matrix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matrix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/matrix/security/matrix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/matrix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/matrix/security/matrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matrix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/matrix/authentication/matrix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matrix-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/matrix-org
- group: company
  title: ''
  type: Website
  url: https://matrix.org
- group: docs
  title: ''
  type: Documentation
  url: https://spec.matrix.org/latest/
- group: docs
  title: ''
  type: Specification Repository
  url: https://github.com/matrix-org/matrix-spec
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matrix-org
- group: start
  title: ''
  type: Signup
  url: https://matrix.org/try-matrix/
- group: operate
  title: ''
  type: Support
  url: https://matrix.org/support/
- group: company
  title: ''
  type: Blog
  url: https://matrix.org/blog/feed/
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are HTML rendered without machine‑readable OpenAPI files.
  evidence:
  - status: 200
    url: https://spec.matrix.org/latest/
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-11'
description: Matrix is an open standard and decentralized protocol for real-time communication, providing federated messaging, voice, video, and IoT signalling across independently operated homeservers. The Matrix specification defines several REST APIs (Client-Server, Server-Server, Application Service, Identity Service, and Push Gateway) that interoperate across the federation. Authentication is typically performed via Bearer access tokens, with newer flows using OAuth 2.0.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/matrix.png
layout: provider
modified: '2026-05-11'
name: Matrix
nav: Providers
network: true
overview: 'Matrix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Capabilities API, CreateRoom API, and 17 more. Tagged areas include Messaging, Decentralized, Federated, Open Standard, and Real-Time Communication.


  The Matrix catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Matrix''s developer surface includes changelog, pricing, getting-started guide, authentication, documentation, signup flow, support, and 29 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Matrix — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: matrix-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Matrix API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: matrix-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 28.0
    contract_quality: 54.6
    developer_ergonomics: 48.3
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/matrix/matrix-2026-06-20T185038.png
security:
- kind: authentication
  name: Matrix Authentication
  slug: matrix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Matrix Domain Security
  slug: matrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Matrix Vulnerability Disclosure
  slug: matrix-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: matrix-login
  slug: matrix-login
  url: https://artifacts.apis.io/matrix/skills/matrix-login.md
- name: matrix-room-interaction
  slug: matrix-room-interaction
  url: https://artifacts.apis.io/matrix/skills/matrix-room-interaction.md
slug: matrix
tags:
- Messaging
- Decentralized
- Federated
- Open Standard
- Real-Time Communication
- VoIP
- Matrix
website: https://matrix.org
---
