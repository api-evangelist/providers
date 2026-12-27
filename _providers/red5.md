---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Red5 Agentic Access
  operation_count: 26
  slug: red5-agentic-access
  summary_line: 26 operations · 16 acting
api_count: 3
apis:
- baseURL: https://{streamManagerDomain}/as/v1
  baseurl_source: declared
  description: The Red5 Pro WebRTC SDK is a JavaScript library for integrating low-latency live streaming publish and subscribe capabilities into web applications. It supports WHIP for WebRTC publishing and WHEP for
  name: Red5 Pro WebRTC SDK
  slug: webrtc-sdk
- description: 'The Red5 Core SDK is a native client library for building real-time streaming applications on Linux, Windows, and macOS desktop platforms. It offers interfaces for server connection management, media '
  name: Red5 Core SDK
  slug: core-sdk
- description: The Red5 Pro iOS Streaming SDK is a native iOS library for integrating real-time live streaming publish and subscribe capabilities into iOS applications. It supports H.264 video and AAC/Opus audio enc
  name: Red5 Pro iOS Streaming SDK
  slug: ios-sdk
- description: The Red5 Pro Android Streaming SDK is a native Android library for integrating real-time live streaming publish and subscribe capabilities into Android applications. It supports H.264/H.265 video enco
  name: Red5 Pro Android Streaming SDK
  slug: android-sdk
- baseURL: https://{streamManagerDomain}/as/v1
  baseurl_source: declared
  description: Node metrics, system info, and autoscaling management
  name: Red5 Admin API
  phrasing_intents:
  - id: listNodeGroups
    intent: List node groups
    question: Which node groups are configured for autoscaling in my cluster?
  - id: listNodes
    intent: List nodes in a node group
    question: Which streaming nodes are active in a given node group?
  - id: getSystemInfo
    intent: Get Stream Manager system info
    question: What version and Java runtime is my Stream Manager running?
  phrasing_ops: 3
  slug: red5-admin-api
- baseURL: http://{host}:5080
  baseurl_source: declared
  description: Restream recorded FLV or MP4 files as pseudo-live streams
  name: Red5 File Restreamer API
  phrasing_intents:
  - id: createFileRestreamProvision
    intent: Restream a recorded file as pseudo-live
    question: How do I broadcast a recorded FLV or MP4 file as a pseudo-live stream?
  - id: deleteFileRestreamProvision
    intent: Stop and remove a file restream
    question: How do I stop broadcasting a recorded file as pseudo-live?
  phrasing_ops: 2
  slug: red5-file-restreamer-api
- baseURL: http://{host}:5080
  baseurl_source: declared
  description: Image overlay management for mixer sessions
  name: Red5 Images API
  phrasing_intents:
  - id: addImageOverlay
    intent: Add a logo or watermark to a mixer
    question: How do I put a logo in the corner of a live stream?
  - id: removeImageOverlay
    intent: Remove an image overlay from a mixer
    question: How do I take a watermark off a live stream?
  phrasing_ops: 2
  slug: red5-images-api
- baseURL: http://{host}:5080
  baseurl_source: declared
  description: Input stream management for mixer sessions
  name: Red5 Inputs API
  phrasing_intents:
  - id: listMixerInputs
    intent: List inputs on a brew mixer
    question: Which live streams are currently connected to my brew mixer?
  - id: addMixerInput
    intent: Add a stream to a brew mixer
    question: How do I add a live stream to my brew mixer?
  - id: updateMixerInput
    intent: Move or resize a mixer input
    question: Can I move an existing stream on my brew mixer?
  - id: removeMixerInput
    intent: Remove a stream from a brew mixer
    question: How do I drop a stream from my brew mixer?
  phrasing_ops: 4
  slug: red5-inputs-api
- baseURL: http://{host}:5080
  baseurl_source: declared
  description: Mixer session lifecycle management
  name: Red5 Mixers API
  phrasing_intents:
  - id: listMixers
    intent: List active brew mixer sessions
    question: Which live video mixers are currently running on my Red5 Pro server?
  - id: createMixer
    intent: Create a brew mixer session
    question: How do I combine several live streams into one mixed output stream?
  - id: getMixer
    intent: Get a brew mixer's details
    question: What inputs and output settings does a specific brew mixer have?
  - id: deleteMixer
    intent: Delete a brew mixer session
    question: How do I stop and tear down a brew mixer session?
  phrasing_ops: 4
  slug: red5-mixers-api
- baseURL: https://{streamManagerDomain}/as/v1
  baseurl_source: declared
  description: Stream provisioning, authentication, and configuration
  name: Red5 Provision API
  phrasing_intents:
  - id: getStreamProvision
    intent: Get a stream's provisioning settings
    question: What authentication and recording settings are configured for a stream?
  - id: createStreamProvision
    intent: Provision a stream with credentials and settings
    question: How do I set up a stream with a username and password before publishing?
  - id: deleteStreamProvision
    intent: Delete a stream's provisioning settings
    question: How do I clear the provisioning settings for a stream?
  phrasing_ops: 3
  slug: red5-provision-api
- baseURL: https://{streamManagerDomain}/as/v1
  baseurl_source: declared
  description: WHIP, WHEP, and WebSocket proxy endpoints
  name: Red5 Proxy API
  phrasing_intents:
  - id: whipPublish
    intent: Publish a WebRTC stream through WHIP
    question: How do I publish a live stream over WebRTC through the Stream Manager proxy?
  - id: whepSubscribe
    intent: Subscribe to a live stream over WHEP
    question: How do I subscribe to a live stream over WebRTC through the Stream Manager proxy?
  phrasing_ops: 2
  slug: red5-proxy-api
- baseURL: http://{host}:5080
  baseurl_source: declared
  description: Configure RTMP and RTMPS push/pull restreaming
  name: Red5 RTMP Restreamer API
  phrasing_intents:
  - id: createRtmpProvision
    intent: Push a live stream to RTMP destinations
    question: How do I push a live stream to YouTube or Facebook Live?
  - id: deleteRtmpProvision
    intent: Stop pushing a stream to RTMP destinations
    question: How do I stop retransmitting a stream to its RTMP destinations?
  - id: createRtmpPullProvision
    intent: Pull a live stream from an RTMP source
    question: How do I pull a live stream from an external encoder and make it available locally?
  phrasing_ops: 3
  slug: red5-rtmp-restreamer-api
- baseURL: http://{host}:5080
  baseurl_source: declared
  description: Server-level restreamer plugin configuration
  name: Red5 Servlet Configuration API
  phrasing_intents:
  - id: getRestreamConfig
    intent: Get the restreamer servlet configuration
    question: What is the current server-level restreamer configuration?
  phrasing_ops: 1
  slug: red5-servlet-configuration-api
- baseURL: https://{streamManagerDomain}/as/v1
  baseurl_source: declared
  description: Live stream enumeration, statistics, and control
  name: Red5 Streams API
  phrasing_intents:
  - id: getPublishStreamEndpoint
    intent: Get a publish endpoint for a stream
    question: Which node should a broadcaster connect to for a stream?
  - id: getSubscribeStreamEndpoint
    intent: Get a subscribe endpoint for a stream
    question: Where should a viewer connect to watch a stream?
  phrasing_ops: 2
  slug: red5-streams-api
- description: REST/JSON API embedded in the Red5 Pro media server providing server info/ping/statistics, applications, streams, recorded content (VOD), shared objects, client control, and log access. Base URL is in
  name: Red5 Pro Server API
  slug: red5-pro-server-api
- description: REST/JSON API used by both Red5 Pro clusters and Red5 Cloud for Auth, Admin, Proxy, Streams, Streams Provision, Streams Mixer, and Scheduling NodeGroups. Base URL is instance-specific ({streamManagerH
  name: Stream Manager 2.0 API
  slug: stream-manager-20-api
- description: Publicly hosted llms.txt providing a structured index of Red5 products, use cases, and documentation for AI agents.
  name: Red5 Agent-Native Surface
  slug: red5-agent-native-surface
artifact_total: 53
asyncapis:
- description: 'Red5 Pro''s webhook subsystem calls a customer-supplied REST endpoint when streaming events occur. Events are grouped into six categories — CONNECT, PUBLISH, SUBSCRIBE, WEBSOCKET, MEDIA and USER — and '
  name: Red5 Pro Webhooks
  slug: red5-webhooks-asyncapi
- description: AsyncAPI specification for the Red5 Pro WebRTC streaming event system, covering WebSocket signaling messages exchanged during publish and subscribe sessions. Red5 Pro WebRTC uses WebSocket connections
  name: Red5 Pro WebRTC Streaming Events
  slug: red5-webrtc-streaming-asyncapi
collections:
- collection_type: open
  name: Red5 Pro Brew Mixer Admin API
  slug: open-red5-admin-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Applications API
  slug: open-red5-applications-api
- collection_type: open
  name: Red5 Pro Brew Mixer API
  slug: open-red5-brew-mixer-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin File Restreamer API
  slug: open-red5-file-restreamer-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Images API
  slug: open-red5-images-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Inputs API
  slug: open-red5-inputs-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Logs API
  slug: open-red5-logs-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Mixers API
  slug: open-red5-mixers-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Provision API
  slug: open-red5-provision-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Proxy API
  slug: open-red5-proxy-api
- collection_type: open
  name: Red5 Pro Restreamer API
  slug: open-red5-restreamer-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin RTMP Restreamer API
  slug: open-red5-rtmp-restreamer-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Server API
  slug: open-red5-server-api
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Servlet Configuration API
  slug: open-red5-servlet-configuration-api
- collection_type: open
  name: Red5 Pro Stream Manager 2.0 API
  slug: open-red5-stream-manager-2
- collection_type: open
  name: Red5 Pro Brew Mixer Admin Streams API
  slug: open-red5-streams-api
common:
- group: other
  href: https://artifacts.apis.io/red5/capabilities/red5-capability-edges.yml
  title: Red5 Business Capability Map
  type: CapabilityMap
  url: capabilities/red5-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/red5/agentic-access/red5-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red5-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red5/security/red5-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red5-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/red5/authentication/red5-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red5-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/red5pro
- group: company
  title: ''
  type: Website
  url: https://www.red5.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.red5.net/docs/red5-pro/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/red5pro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Red5
- group: build
  title: ''
  type: SDKs
  url: https://www.red5.net/live-streaming-sdks/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.red5.net/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.red5.net/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.red5.net/contact/
- group: design
  href: https://artifacts.apis.io/red5/json-ld/red5-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/red5-context.jsonld
- group: docs
  href: https://artifacts.apis.io/red5/json-schema/red5-stream-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red5-stream-schema.json
- group: docs
  href: https://artifacts.apis.io/red5/json-schema/red5-restream-provision-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red5-restream-provision-schema.json
- group: docs
  href: https://artifacts.apis.io/red5/openapi/_superseded/red5-server-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_superseded/red5-server-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red5/openapi/_original/red5-stream-manager-2-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red5-stream-manager-2-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red5/openapi/_original/red5-brew-mixer-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red5-brew-mixer-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red5/openapi/_original/red5-restreamer-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red5-restreamer-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/red5/asyncapi/red5-webrtc-streaming-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/red5-webrtc-streaming-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/red5/json-structure/red5-stream-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/red5-stream-structure.json
- group: design
  href: https://artifacts.apis.io/red5/rules/red5-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/red5-rules.yml
- group: design
  href: https://artifacts.apis.io/red5/vocabulary/red5-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red5-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/red5/llms/red5-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red5-llms.txt
- group: build
  href: https://artifacts.apis.io/red5/packages/red5-packages.yml
  title: ''
  type: Packages
  url: packages/red5-packages.yml
- group: build
  href: https://artifacts.apis.io/red5/packages/red5-packages.yml
  title: ''
  type: SDKs
  url: packages/red5-packages.yml
- group: agent
  href: https://artifacts.apis.io/red5/skills/_index.yml
  title: Red5 published Agent Skills (red5pro, red5-cloud-pubnub)
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/red5/mcp/red5-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/red5-mcp.yml
- group: design
  href: https://artifacts.apis.io/red5/conformance/red5-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red5-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.red5.net/legal/data-processing-addendum/
- group: design
  href: https://artifacts.apis.io/red5/errors/red5-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red5-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red5/lifecycle/red5-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/red5-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.red5.net/
- group: design
  href: https://artifacts.apis.io/red5/conventions/red5-conventions.yml
  title: ''
  type: Conventions
  url: conventions/red5-conventions.yml
- group: operate
  href: https://artifacts.apis.io/red5/changelog/red5-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/red5-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.red5.net/docs/red5-pro/resources/release-notes/
- group: design
  href: https://artifacts.apis.io/red5/components/red5-components.yml
  title: ''
  type: Components
  url: components/red5-components.yml
- group: design
  href: https://artifacts.apis.io/red5/data-model/red5-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red5-data-model.yml
- group: start
  href: https://artifacts.apis.io/red5/sandbox/red5-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/red5-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/red5/asyncapi/red5-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/red5-webhooks-asyncapi.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.red5.net/docs/red5-pro/users-guide/red5-pro-webhooks-overview/
- group: commercial
  href: https://artifacts.apis.io/red5/plans/red5-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red5-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/red5/rate-limits/red5-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/red5-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/red5/finops/red5-finops.yml
  title: ''
  type: FinOps
  url: finops/red5-finops.yml
- group: build
  href: https://artifacts.apis.io/red5/examples/red5-server-api-list-streams-example.json
  title: ''
  type: Examples
  url: examples/red5-server-api-list-streams-example.json
- group: build
  href: https://artifacts.apis.io/red5/examples/red5-stream-manager-create-provision-example.json
  title: ''
  type: Examples
  url: examples/red5-stream-manager-create-provision-example.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.red5.net/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.red5.net/docs/red5-pro/development/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.red5.net/docs/red5-cloud/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://customer.support.red5.net/servicedesk/customer/portals
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.red5.net/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.red5.net/legal/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.red5.net/signup
- group: start
  title: ''
  type: Login
  url: https://account.red5.net/login
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.red5.net/legal/service-level-agreement/
- group: commercial
  href: https://artifacts.apis.io/red5/terms/red5-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/red5-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/red5/privacy/red5-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/red5-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/red5/compliance/red5-compliance.yml
  title: ''
  type: Attestations
  url: compliance/red5-compliance.yml
- group: other
  href: https://artifacts.apis.io/red5/eligibility/red5-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/red5-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/red5/data-license/red5-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/red5-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/red5pro/red5pro-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/red5/skills
created: '2026-03-01'
description: Red5 provides real-time streaming infrastructure for live video and audio delivery at scale. The Red5 Pro platform includes a media server, Stream Manager 2.0 for autoscaling cloud deployments, the Brew Mixer for composite stream production, a Restreamer for pushing live streams to social media and RTMP destinations, and WebRTC and native SDKs for browser and mobile integration. Red5 APIs enable programmatic management of streams, mixers, restreaming, cluster orchestration, and node monitoring. Use cases include live events, sports broadcasting, interactive video, gaming, surveillance, and enterprise communications requiring ultra-low latency streaming.
examples:
- key_count: 2
  name: Red5 Server Api List Streams Example
  slug: red5-server-api-list-streams-example
- key_count: 2
  name: Red5 Stream Manager Create Provision Example
  slug: red5-stream-manager-create-provision-example
finops:
- has_sources: true
  method: derived
  name: Red5 Finops
  primary_unit: license
  service_category: ''
  slug: red5-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red5.png
json_schemas:
- name: Red5 Pro Restream Provision
  property_count: 8
  slug: red5-restream-provision
- name: Red5 Pro Stream
  property_count: 12
  slug: red5-stream
json_structures:
- name: Red5 Stream Structure
  property_count: 0
  slug: red5-stream-structure
jsonld:
- class_count: 0
  name: Red5 Context
  property_count: 9
  slug: red5-context
layout: provider
modified: '2026-09-04'
name: Red5
nav: Providers
network: true
overview: 'Red5 publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Pro WebRTC SDK, Admin API, File Restreamer API, and 14 more. Tagged areas include Live Streaming, Media, Real-Time, RTMP, and Streaming.


  The Red5 catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Red5''s developer surface includes authentication, documentation, pricing, engineering blog, changelog, sandbox, code examples, and 56 more developer resources.'
plans:
- name: Red5 Plans Pricing
  plan_count: 8
  slug: red5-plans-pricing
- name: Red5 Price Estimates
  plan_count: 0
  slug: red5-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Red5 Rate Limits
  slug: red5-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Red5 — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: red5-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Red5 — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: red5-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Red5 API Rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 8
  slug: red5-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.12
  coverage:
    artifact_dirs: 47
    catalog_earned: 64.0
    catalog_earned_first_party: 12.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 60.3
    developer_ergonomics: 76.7
    discoverability: 69.6
    operational_transparency: 45.2
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/red5/red5-2026-06-20T192724.png
security:
- kind: authentication
  name: Red5 Authentication
  slug: red5-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Red5 Domain Security
  slug: red5-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: red5-cloud-pubnub
  slug: red5-red5-cloud-pubnub
  url: https://artifacts.apis.io/red5/skills/red5-red5-cloud-pubnub.md
- name: red5pro
  slug: red5-red5pro
  url: https://artifacts.apis.io/red5/skills/red5-red5pro.md
slug: red5
tags:
- Live Streaming
- Media
- Real-Time
- RTMP
- Streaming
- Video
- WebRTC
website: https://www.red5.net/
---
