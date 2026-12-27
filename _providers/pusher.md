---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: false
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Pusher Agentic Access
  operation_count: 6
  slug: pusher-agentic-access
  summary_line: 6 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-{cluster}.pusher.com/apps/{app_id}
  baseurl_source: declared
  description: 'Pub/sub channels over WebSocket (client) and HTTP (server publish). Public, private, and presence channels supported. WebSocket endpoint at ws-{cluster}.pusher.com. Cluster hostnames include eu, us2, '
  name: Pusher Channels API
  slug: channels-api
- description: Server API for sending iOS, Android, and Web push notifications via FCM, APNs, and Web Push.
  name: Pusher Beams API
  slug: beams-api
- baseURL: https://api-{cluster}.pusher.com/apps/{app_id}
  baseurl_source: declared
  description: The Channels API from Pusher — 3 operation(s) for channels.
  name: Pusher Channels API
  phrasing_intents:
  - id: listChannels
    intent: List occupied channels in an app
    question: Which channels in my Pusher app are currently occupied?
  - id: getChannel
    intent: Get info about one channel
    question: How many users are subscribed to a particular channel?
  - id: listChannelUsers
    intent: List users in a presence channel
    question: Who is currently subscribed to a presence channel?
  phrasing_ops: 3
  slug: pusher-channels-api
- baseURL: https://api-{cluster}.pusher.com/apps/{app_id}
  baseurl_source: declared
  description: The Events API from Pusher — 2 operation(s) for events.
  name: Pusher Events API
  phrasing_intents:
  - id: triggerEvent
    intent: Trigger an event on one or more channels
    question: How do I broadcast a server event to several channels in Pusher?
  - id: triggerBatchEvents
    intent: Send many events in one request
    question: Can I send a batch of events to my Pusher app in a single request?
  phrasing_ops: 2
  slug: pusher-events-api
- baseURL: https://api-{cluster}.pusher.com/apps/{app_id}
  baseurl_source: declared
  description: The Users API from Pusher — 1 operation(s) for users.
  name: Pusher Users API
  phrasing_intents:
  - id: terminateUserConnections
    intent: Terminate a user's connections
    question: How do I disconnect a user from all their channels at once?
  phrasing_ops: 1
  slug: pusher-users-api
artifact_total: 22
asyncapis:
- description: AsyncAPI definition of the Pusher Channels public WebSocket wire protocol (protocol version 7). Pusher Channels is a pub/sub realtime messaging service. Clients connect over WebSocket to `ws-{cluster}
  name: Pusher Channels WebSocket Protocol
  slug: pusher-asyncapi
- description: ''
  name: Pusher Webhooks
  slug: pusher-webhooks
collections:
- collection_type: open
  name: Pusher HTTP Channels API
  slug: open-pusher-channels-api
- collection_type: open
  name: Pusher HTTP Channels Events API
  slug: open-pusher-events-api
- collection_type: open
  name: Pusher HTTP Channels Users API
  slug: open-pusher-users-api
- collection_type: open
  name: Pusher Channels HTTP API
  slug: open-pusher
common:
- group: agent
  href: https://artifacts.apis.io/pusher/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pusher/rules/pusher-rules.yml
  title: ''
  type: Spectral
  url: rules/pusher-rules.yml
- group: design
  href: https://artifacts.apis.io/pusher/rules/pusher-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pusher-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pusher/vocabulary/pusher-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pusher-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pusher/asyncapi/pusher-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pusher-webhooks.yml
- group: build
  href: https://artifacts.apis.io/pusher/cli/pusher-cli.yml
  title: ''
  type: CLI
  url: cli/pusher-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pusher.com/security/
- group: design
  href: https://artifacts.apis.io/pusher/errors/pusher-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pusher-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pusher/conformance/pusher-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pusher-conformance.yml
- group: other
  href: https://artifacts.apis.io/pusher/overlays/pusher-channels-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pusher-channels-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/pusher/well-known/pusher-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pusher-www-security.txt
- group: auth
  href: https://artifacts.apis.io/pusher/well-known/pusher-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pusher-security.txt
- group: agent
  href: https://artifacts.apis.io/pusher/well-known/pusher-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pusher-well-known.yml
- group: other
  href: https://artifacts.apis.io/pusher/hosts/pusher-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pusher-hosts.yml
- group: build
  href: https://artifacts.apis.io/pusher/integrations/pusher-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pusher-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pusher/vendors/pusher-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pusher-vendors.yml
- group: build
  href: https://artifacts.apis.io/pusher/packages/pusher-packages.yml
  title: ''
  type: SDKs
  url: packages/pusher-packages.yml
- group: build
  href: https://artifacts.apis.io/pusher/packages/pusher-packages.yml
  title: ''
  type: Packages
  url: packages/pusher-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pusher.com/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://pusher.com/security/
- group: start
  title: ''
  type: GettingStarted
  url: https://pusher.com/docs/channels/getting_started/javascript/?ref=docs-index
- group: other
  href: https://artifacts.apis.io/pusher/capabilities/pusher-capability-edges.yml
  title: Pusher Business Capability Map
  type: CapabilityMap
  url: capabilities/pusher-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.pusher.com/
- group: agent
  href: https://artifacts.apis.io/pusher/agentic-access/pusher-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pusher-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pusher/security/pusher-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pusher-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pusher/security/pusher-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pusher-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pusher/security/pusher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pusher-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pusher/authentication/pusher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pusher-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pusher-app
- group: start
  title: ''
  type: Portal
  url: https://pusher.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pusher.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pusher.com/channels/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/pusher
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pusher.com/
- group: commercial
  href: https://artifacts.apis.io/pusher/plans/pusher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pusher-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pusher/rate-limits/pusher-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pusher-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pusher/finops/pusher-finops.yml
  title: ''
  type: FinOps
  url: finops/pusher-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://pusher.com/blog
- group: other
  href: https://artifacts.apis.io/pusher/compliance/pusher-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pusher-compliance.yml
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the API host despite public documentation.
  evidence:
  - status: error
    url: https://api.pusher.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Pusher empowers developers with real‑time APIs that enable collaboration, communication, and live data experiences in web and mobile applications. Its flagship Channels product offers pub/sub messaging over WebSocket and HTTP, supporting public, private, and presence channels across multiple regions. Beams provides push notifications to iOS, Android, and web browsers via APNs, FCM, and Web Push. The platform is owned by MessageBird and delivers scalable, reliable services trusted by enterprises for dashboards, chat, geotracking, and more.
finops:
- has_sources: true
  method: generated
  name: Pusher Finops
  primary_unit: ''
  service_category: Realtime Infrastructure
  slug: pusher-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pusher.png
layout: provider
modified: '2026-05-29'
name: Pusher
nav: Providers
network: true
overview: 'Pusher publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Channels API, Events API, and 3 more. Tagged areas include Real-Time, WebSocket, Pub/Sub, Push Notifications, and Messaging.


  The Pusher catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 2 Spectral governance rulesets.


  Pusher''s developer surface includes CLI, getting-started guide, authentication, developer portal, documentation, pricing, GitHub presence, and 32 more developer resources.'
plans:
- name: Pusher Plans Pricing
  plan_count: 9
  slug: pusher-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 9
  name: Pusher Rate Limits
  slug: pusher-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Pusher — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: pusher-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Pusher API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: pusher-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.8
      facet: regulatory
      mean: 15.1
      score: 33.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.09
  coverage:
    artifact_dirs: 31
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 54.3
    developer_ergonomics: 62.2
    discoverability: 76.8
    operational_transparency: 42.9
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pusher/pusher-2026-06-20T192318.png
security:
- kind: authentication
  name: Pusher Authentication
  slug: pusher-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pusher Domain Security
  slug: pusher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pusher Vulnerability Disclosure
  slug: pusher-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Pusher Trust Center
  slug: pusher-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: pusher-send-events
  slug: pusher-send-events
  url: https://artifacts.apis.io/pusher/skills/pusher-send-events.md
slug: pusher
tags:
- Real-Time
- WebSocket
- Pub/Sub
- Push Notifications
- Messaging
website: https://www.pusher.com/
---
