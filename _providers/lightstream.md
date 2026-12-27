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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 2
  name: Lightstream Agentic Access
  operation_count: 45
  slug: lightstream-agentic-access
  summary_line: 45 operations · 30 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://live.api.stream/live/v2
  baseurl_source: declared
  description: The Backend Authentication Service provides token services for partner backend systems
  name: Lightstream BackendAuthenticationService API
  phrasing_intents:
  - id: BackendAuthenticationService_CreateAccessToken
    intent: Create an access token for a session host
    question: How do I issue an access token for a host in a video session?
  phrasing_ops: 1
  slug: lightstream-backendauthenticationservice-api
- baseURL: https://live.api.stream/live/v2
  baseurl_source: declared
  description: The Collection Service operates on collections, which contain projects and collection live sources used in projects.
  name: Lightstream CollectionService API
  phrasing_intents:
  - id: CollectionService_GetCollections
    intent: List my collections
    question: Which collections of projects and live sources do I own?
  - id: CollectionService_CreateCollection
    intent: Create a collection
    question: How do I group related projects and live sources into a collection?
  - id: CollectionService_GetCollection
    intent: Get a collection
    question: What projects and live sources are in a specific collection?
  - id: CollectionService_DeleteCollection
    intent: Delete a collection
    question: How do I delete a collection I no longer need?
  - id: CollectionService_UpdateCollection
    intent: Update a collection's metadata
    question: Can I change the metadata on an existing collection?
  phrasing_ops: 5
  slug: lightstream-collectionservice-api
- baseURL: https://live.api.stream/live/v2
  baseurl_source: declared
  description: The Destination Service operates on Project Destinations. Destinations designate where a Broadcast associated with a Project is distributed downstream.
  name: Lightstream DestinationService API
  phrasing_intents:
  - id: DestinationService_CreateDestination
    intent: Create a live destination
    question: How do I add a new live destination to a project?
  - id: DestinationService_GetDestination
    intent: Get a live destination
    question: What address and timeout does a destination have?
  - id: DestinationService_DeleteDestination
    intent: Delete a live destination
    question: How do I remove a destination from a project?
  - id: DestinationService_UpdateDestination
    intent: Update a live destination
    question: How do I change the address of an existing destination?
  phrasing_ops: 4
  slug: lightstream-destinationservice-api
- baseURL: https://live.api.stream/layout/v2
  baseurl_source: contract
  description: Layers
  name: Lightstream LayerService API
  phrasing_intents:
  - id: LayerService_ListLayers
    intent: List the layers of a layout
    question: What layers exist in a given layout?
  - id: LayerService_CreateLayer
    intent: Create a layer on a layout
    question: How do I add a new layer to a layout?
  - id: LayerService_Batch
    intent: Batch update several layers at once
    question: Can I move, resize or hide many layout layers in one request?
  - id: LayerService_GetLayer
    intent: Get one layer from a layout
    question: How do I read the position and size of a single layer?
  - id: LayerService_DeleteLayer
    intent: Delete a layer from a layout
    question: How do I remove a layer from a layout?
  - id: LayerService_UpdateLayer
    intent: Update a layer on a layout
    question: How do I move or resize an existing layer?
  phrasing_ops: 6
  slug: lightstream-layerservice-api
- baseURL: https://live.api.stream/layout/v2
  baseurl_source: contract
  description: Layouts
  name: Lightstream LayoutService API
  phrasing_intents:
  - id: LayoutService_ListLayouts
    intent: List layouts
    question: Which layouts do I own?
  - id: LayoutService_CreateLayout
    intent: Create a layout
    question: How do I create a new layout?
  - id: LayoutService_GetLayout
    intent: Get a layout
    question: What are the dimensions of a layout?
  - id: LayoutService_DeleteLayout
    intent: Delete a layout
    question: How do I delete a layout?
  - id: LayoutService_UpdateLayout
    intent: Update a layout
    question: Can I resize an existing layout?
  phrasing_ops: 5
  slug: lightstream-layoutservice-api
- baseURL: https://live.api.stream/live/v2
  baseurl_source: declared
  description: The Project Service operates on a Project.
  name: Lightstream ProjectService API
  phrasing_intents:
  - id: ProjectService_CreateProject
    intent: Create a live project
    question: How do I create a live project in a collection?
  - id: ProjectService_GetProject
    intent: Get a live project
    question: What are the settings of a live project?
  - id: ProjectService_DeleteProject
    intent: Delete a live project
    question: How do I delete a live project?
  - id: ProjectService_UpdateProject
    intent: Update a live project
    question: Can I change a project's encoding or composition after it's created?
  - id: ProjectService_GetProjectBroadcastSnapshot
    intent: Get a broadcast snapshot
    question: Can I grab a still frame of the live broadcast?
  - id: ProjectService_StartProjectBroadcast
    intent: Start broadcasting a project
    question: How do I start broadcasting a live project?
  - id: ProjectService_GetProjectBroadcastStatus
    intent: Get a project's broadcast status
    question: Is my live project currently broadcasting?
  - id: ProjectService_StopProjectBroadcast
    intent: Stop broadcasting a project
    question: How do I stop broadcasting a live project?
  phrasing_ops: 10
  slug: lightstream-projectservice-api
- baseURL: https://live.api.stream/live/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Public Authentication Service provides token verification services
  name: Lightstream PublicAuthenticationService API
  phrasing_intents:
  - id: PublicAuthenticationService_GetJsonWebKeySet
    intent: Get public keys for token verification
    question: Where do I get the public keys to verify access tokens?
  - id: PublicAuthenticationService_GuestCodeRedirect
    intent: Exchange a guest access token
    question: How do I exchange a guest access token for a user session?
  phrasing_ops: 2
  slug: lightstream-publicauthenticationservice-api
- baseURL: https://live.api.stream/live/v2
  baseurl_source: declared
  description: The Source Service operates on Collection Live Sources and Project Sources.
  name: Lightstream SourceService API
  phrasing_intents:
  - id: SourceService_RemoveSourceFromProject
    intent: Remove a live source from a project
    question: How do I detach a live source from a project?
  - id: SourceService_AddSourceToProject
    intent: Add a live source to a project
    question: How do I attach a live source to a project?
  - id: SourceService_UpdateSourceInProject
    intent: Update a live source in a project
    question: How do I change a live source's attributes within a project?
  - id: SourceService_GetSources
    intent: List live sources in a collection
    question: Which live sources exist in a collection?
  - id: SourceService_CreateSource
    intent: Create a live source in a collection
    question: How do I add a new live source to a collection?
  - id: SourceService_GetSource
    intent: Get a live source in a collection
    question: What are the details of one live source in a collection?
  - id: SourceService_DeleteSource
    intent: Delete a live source from a collection
    question: How do I remove a live source from a collection?
  - id: SourceService_UpdateSource
    intent: Update a live source in a collection
    question: How do I change a live source's attributes in a collection?
  phrasing_ops: 8
  slug: lightstream-sourceservice-api
- baseURL: https://live.api.stream/live/v2
  baseurl_source: declared
  description: The Authentication Service provides token services for clients
  name: Lightstream Authentication Service API
  phrasing_intents:
  - id: AuthenticationService_RefreshAccessToken
    intent: Force an access token to refresh early
    question: Can I get a new access token before mine expires?
  - id: AuthenticationService_CreateGuestAccessToken
    intent: Create a guest access token
    question: How do I create a temporary token for a guest user?
  phrasing_ops: 2
  slug: lightstream-authentication-service-api
- baseURL: https://live.api.stream/event/v2
  baseurl_source: contract
  description: The event API provides a mechanism for you to subscribe and publish events between your backend services and the composition, as well as receive events from the live and layout api.
  name: Lightstream Event Service API
  phrasing_intents:
  - id: EventService_Publish
    intent: Publish a custom event
    question: How do I publish an event from my backend service?
  - id: EventService_Stream
    intent: Stream custom events
    question: How do I stream custom events for a layout?
  phrasing_ops: 2
  slug: lightstream-event-service-api
artifact_total: 30
asyncapis:
- description: Event-driven view of the API.stream Event API. The Event API provides a bidirectional publish/subscribe channel between a partner's backend services, the compositor and connected clients, and also car
  name: API.stream Event API
  slug: lightstream-event-asyncapi
collections:
- collection_type: open
  name: Event AuthenticationService API
  slug: open-lightstream-authenticationservice-api
- collection_type: open
  name: Event AuthenticationService BackendAuthenticationService API
  slug: open-lightstream-backendauthenticationservice-api
- collection_type: open
  name: Event AuthenticationService CollectionService API
  slug: open-lightstream-collectionservice-api
- collection_type: open
  name: Event AuthenticationService DestinationService API
  slug: open-lightstream-destinationservice-api
- collection_type: open
  name: Event AuthenticationService EventService API
  slug: open-lightstream-eventservice-api
- collection_type: open
  name: Event AuthenticationService LayerService API
  slug: open-lightstream-layerservice-api
- collection_type: open
  name: Event AuthenticationService LayoutService API
  slug: open-lightstream-layoutservice-api
- collection_type: open
  name: Event AuthenticationService ProjectService API
  slug: open-lightstream-projectservice-api
- collection_type: open
  name: Event AuthenticationService PublicAuthenticationService API
  slug: open-lightstream-publicauthenticationservice-api
- collection_type: open
  name: Event AuthenticationService SourceService API
  slug: open-lightstream-sourceservice-api
common:
- group: other
  href: https://artifacts.apis.io/lightstream/capabilities/lightstream-capability-edges.yml
  title: Lightstream Business Capability Map
  type: CapabilityMap
  url: capabilities/lightstream-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lightstream/overlays/lightstream-event-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightstream-event-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lightstream/agentic-access/lightstream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightstream-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://golightstream.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.api.stream/
- group: docs
  title: ''
  type: Documentation
  url: https://www.api.stream/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.api.stream/docs/api/live/rest/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.api.stream/docs/
- group: auth
  href: https://artifacts.apis.io/lightstream/authentication/lightstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightstream-authentication.yml
- group: build
  href: https://artifacts.apis.io/lightstream/packages/lightstream-packages.yml
  title: ''
  type: SDKs
  url: packages/lightstream-packages.yml
- group: build
  href: https://artifacts.apis.io/lightstream/packages/lightstream-packages.yml
  title: ''
  type: Packages
  url: packages/lightstream-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/golightstream
- group: operate
  title: ''
  type: Support
  url: https://golightstream.com/support/
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/lightstream
- group: company
  title: ''
  type: Blog
  url: https://golightstream.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.api.stream/
- group: design
  href: https://artifacts.apis.io/lightstream/lifecycle/lightstream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightstream-lifecycle.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://golightstream.com/studio/#plans
- group: start
  title: ''
  type: SignUp
  url: https://studio.golightstream.com/welcome
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.stream/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.stream/privacy-policy/
- group: design
  href: https://artifacts.apis.io/lightstream/conventions/lightstream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightstream-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightstream/errors/lightstream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightstream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightstream/conformance/lightstream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightstream-conformance.yml
- group: design
  href: https://artifacts.apis.io/lightstream/data-model/lightstream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightstream-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lightstream/security/lightstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightstream-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lightstream/mcp/lightstream-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lightstream-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightstream/llms/lightstream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightstream-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightstream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/lightstream/examples/lightstream-examples.yml
  title: ''
  type: Examples
  url: examples/lightstream-examples.yml
- group: docs
  href: https://artifacts.apis.io/lightstream/asyncapi/lightstream-event-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/lightstream-event-asyncapi.yml
- group: start
  href: https://artifacts.apis.io/lightstream/sandbox/lightstream-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lightstream-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lightstream/components/lightstream-components.yml
  title: ''
  type: Components
  url: components/lightstream-components.yml
- group: operate
  href: https://artifacts.apis.io/lightstream/changelog/lightstream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightstream-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/lightstream/terms/lightstream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lightstream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lightstream/privacy/lightstream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightstream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lightstream/eligibility/lightstream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lightstream-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lightstream/ai-preferences/lightstream-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lightstream-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lightstream/data-license/lightstream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lightstream-data-license.yml
created: '2026-07-17'
description: 'Lightstream (Infiniscene, Inc.) is a Techstars-backed live video company best known for Lightstream Studio, a browser-based streaming studio used by creators to broadcast to Twitch, YouTube and other destinations without installing desktop encoding software. Lightstream also operates API.stream, its developer platform, which exposes the same cloud video pipeline to development partners as three API-first services: a Live API for managing collections, projects, sources, destinations and broadcasts; a Layout API for building and animating layered scene compositions; and an Event API for publishing and subscribing to real-time events across collaborators, guests and renderers. All three services are defined as gRPC Protobuf contracts and fronted by gRPC-Web and REST gateways, secured with a JWT access-token model and role-based permissions (HOST, COHOST, CONTRIBUTOR, GUEST, VIEWER), with first-party JavaScript/TypeScript SDKs and a Studio Kit for embedding a full studio experience.'
image: https://raw.githubusercontent.com/golightstream/api.stream-sdk/main/build/logo-dark.png
layout: provider
modified: '2026-07-19'
name: Lightstream
nav: Providers
network: true
overview: 'Lightstream publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including BackendAuthenticationService API, CollectionService API, DestinationService API, and 7 more. Tagged areas include Company, Video, Live Streaming, Broadcasting, and WebRTC.


  The Lightstream catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lightstream''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 32 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Lightstream API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 9
  slug: lightstream-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.41
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 60.8
    developer_ergonomics: 68.0
    discoverability: 78.6
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lightstream/lightstream-2026-07-25T225138.png
security:
- kind: authentication
  name: Lightstream Authentication
  slug: lightstream-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Lightstream Domain Security
  slug: lightstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Authenticate a partner user with API.stream
  slug: lightstream-authenticate-partner-user
  url: https://artifacts.apis.io/lightstream/skills/lightstream-authenticate-partner-user.md
- name: Set up and run an API.stream broadcast
  slug: lightstream-broadcast-a-project
  url: https://artifacts.apis.io/lightstream/skills/lightstream-broadcast-a-project.md
- name: Compose and animate a scene with the API.stream Layout API
  slug: lightstream-compose-a-scene
  url: https://artifacts.apis.io/lightstream/skills/lightstream-compose-a-scene.md
- name: Invite WebRTC guests to an API.stream broadcast
  slug: lightstream-invite-webrtc-guests
  url: https://artifacts.apis.io/lightstream/skills/lightstream-invite-webrtc-guests.md
- name: Publish and subscribe to API.stream events
  slug: lightstream-subscribe-to-events
  url: https://artifacts.apis.io/lightstream/skills/lightstream-subscribe-to-events.md
slug: lightstream
tags:
- Company
- Video
- Live Streaming
- Broadcasting
- WebRTC
- RTMP
- Media
- Compositing
- Real-Time
- Event
- gRPC
- Creator Tools
website: https://golightstream.com/
---
