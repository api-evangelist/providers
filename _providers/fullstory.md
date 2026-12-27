---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: FullStory Agentic Access
  operation_count: 19
  slug: fullstory-agentic-access
  summary_line: 19 operations · 9 acting
api_count: 3
apis:
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: FullStory Sessions API for retrieving session metadata, replay URLs, and session-level details.
  name: FullStory Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List a user's session replay URLs
    question: Can I get replay links for a user by their email?
  phrasing_ops: 1
  slug: fullstory-sessions-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Import large volumes of users and events asynchronously using batch import jobs that support up to 50,000 records per request.
  name: FullStory Batch Import API
  phrasing_intents:
  - id: createBatchUserImport
    intent: Import users in bulk
    question: How do I import up to 50,000 users at once?
  - id: createBatchEventsImport
    intent: Import events in bulk
    question: How do I send a large number of server-side events in one request?
  phrasing_ops: 2
  slug: fullstory-batch-import-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Create, retrieve, update, and delete webhook endpoints that receive real-time notifications from FullStory. Each endpoint has a destination URL, configured event types, signing secret, and enabled sta
  name: FullStory Endpoints API
  phrasing_intents:
  - id: createEndpoint
    intent: Create a webhook endpoint
    question: How do I send FullStory events to my own endpoint?
  - id: listEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are configured to receive events?
  - id: getEndpoint
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint use?
  - id: updateEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL or events of an existing webhook endpoint?
  - id: deleteEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop events going to an endpoint for good?
  phrasing_ops: 5
  slug: fullstory-endpoints-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: List available webhook event types that can be configured for endpoints. Some event types require subcategories and may be limited by plan.
  name: FullStory Event Types API
  phrasing_intents:
  - id: listEventTypes
    intent: List webhook event types
    question: Which event types can I configure for a webhook endpoint?
  phrasing_ops: 1
  slug: fullstory-event-types-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Send custom server-side events to FullStory. Events can be associated with sessions and users, and include custom properties for behavioral analysis.
  name: FullStory Events API
  phrasing_intents:
  - id: createEvent
    intent: Send a custom server-side event
    question: How do I send a custom event from my server to FullStory?
  phrasing_ops: 1
  slug: fullstory-events-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Create and manage asynchronous export jobs for segment data, including both individual and event exports.
  name: FullStory Exports API
  phrasing_intents:
  - id: createSegmentExport
    intent: Export a segment's user or event data
    question: How do I export the users who match a segment?
  phrasing_ops: 1
  slug: fullstory-exports-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Query the status of long-running asynchronous operations such as segment exports, and retrieve results when complete.
  name: FullStory Operations API
  phrasing_intents:
  - id: getOperationStatus
    intent: Check the status of an export operation
    question: Has my exported segment data finished processing?
  phrasing_ops: 1
  slug: fullstory-operations-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Retrieve segment metadata including name, creator, and creation time.
  name: FullStory Segments API
  phrasing_intents:
  - id: listSegments
    intent: List saved segments
    question: Which saved segments does my organization have?
  - id: getSegment
    intent: Get a saved segment
    question: How do I see the details of one saved segment?
  phrasing_ops: 2
  slug: fullstory-segments-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Retrieve the full set of captured events for a specific session, including page views, clicks, and custom events.
  name: FullStory Session Events API
  phrasing_intents:
  - id: getSessionEvents
    intent: Get all events recorded in a session
    question: How do I see every page view, click and custom event recorded in a session?
  phrasing_ops: 1
  slug: fullstory-session-events-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Generate AI-powered summaries of sessions using configurable prompt profiles. Summaries can be customized with pre and post prompts, response schemas, and session slicing options.
  name: FullStory Session Summaries API
  phrasing_intents:
  - id: generateSessionSummary
    intent: Summarize a session with AI
    question: Can I get an AI-generated summary of a recorded session?
  phrasing_ops: 1
  slug: fullstory-session-summaries-api
- baseURL: https://api.fullstory.com
  baseurl_source: declared
  description: Create, retrieve, update, and delete users in FullStory. Users can be anonymous or identified with a uid. Custom properties can be attached to enrich user profiles.
  name: FullStory Users API
  phrasing_intents:
  - id: createUser
    intent: Create or update a user
    question: How do I send a server-side user to FullStory?
  - id: deleteUser
    intent: Delete a user and their data
    question: How do I permanently delete a user and all their sessions?
  - id: getUser
    intent: Get a user's profile
    question: What email and custom properties are stored for a user?
  phrasing_ops: 3
  slug: fullstory-users-api
artifact_total: 63
asyncapis:
- description: FullStory delivers real-time webhook notifications when specific events occur within the platform. Supported event types include segment creation, segment threshold alerts, custom event processing, an
  name: FullStory Webhook Events
  slug: fullstory-webhooks-asyncapi
collections:
- collection_type: open
  name: FullStory Segments Export Batch Import API
  slug: open-fullstory-batch-import-api
- collection_type: open
  name: FullStory Segments Export Batch Import Endpoints API
  slug: open-fullstory-endpoints-api
- collection_type: open
  name: FullStory Segments Export Batch Import Event Types API
  slug: open-fullstory-event-types-api
- collection_type: open
  name: FullStory Segments Export Batch Import Events API
  slug: open-fullstory-events-api
- collection_type: open
  name: FullStory Segments Export Batch Import Exports API
  slug: open-fullstory-exports-api
- collection_type: open
  name: FullStory Segments Export Batch Import Operations API
  slug: open-fullstory-operations-api
- collection_type: open
  name: FullStory Export Batch Import Segments API
  slug: open-fullstory-segments-api
- collection_type: open
  name: FullStory Segments Export API
  slug: open-fullstory-segments-export-api
- collection_type: open
  name: FullStory Server API
  slug: open-fullstory-server-api
- collection_type: open
  name: FullStory Segments Export Batch Import Session Events API
  slug: open-fullstory-session-events-api
- collection_type: open
  name: FullStory Segments Export Batch Import Session Summaries API
  slug: open-fullstory-session-summaries-api
- collection_type: open
  name: FullStory Segments Export Batch Import Sessions API
  slug: open-fullstory-sessions-api
- collection_type: open
  name: FullStory Segments Export Batch Import Users API
  slug: open-fullstory-users-api
- collection_type: open
  name: FullStory Webhooks API
  slug: open-fullstory-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/fullstory/capabilities/fullstory-capability-edges.yml
  title: FullStory Business Capability Map
  type: CapabilityMap
  url: capabilities/fullstory-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fullstory/agentic-access/fullstory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fullstory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fullstory/security/fullstory-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fullstory-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fullstory/security/fullstory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fullstory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fullstory/security/fullstory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullstory-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fullstory/authentication/fullstory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fullstory-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fullstorydev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fullstory
- group: company
  title: ''
  type: Website
  url: https://www.fullstory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fullstory.com/
- group: commercial
  href: https://artifacts.apis.io/fullstory/plans/fullstory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fullstory-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fullstory/rate-limits/fullstory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fullstory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fullstory/finops/fullstory-finops.yml
  title: ''
  type: FinOps
  url: finops/fullstory-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.fullstory.com/platform/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.fullstory.com/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fullstorydev/fullstory-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fullstorydev/fs-skills
created: '2026-05-08'
description: FullStory is a behavioral data platform delivering session replay, product analytics, and digital experience intelligence across web and mobile.
finops:
- has_sources: true
  method: generated
  name: FullStory Finops
  primary_unit: ''
  service_category: Analytics
  slug: fullstory-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fullstory.png
json_schemas:
- name: BatchEventsImportRequest
  property_count: 1
  slug: fullstory-batcheventsimportrequest
- name: BatchJob
  property_count: 3
  slug: fullstory-batchjob
- name: BatchUserImportRequest
  property_count: 1
  slug: fullstory-batchuserimportrequest
- name: CreateEndpointRequest
  property_count: 2
  slug: fullstory-createendpointrequest
- name: CreateEventRequest
  property_count: 6
  slug: fullstory-createeventrequest
- name: CreateExportRequest
  property_count: 5
  slug: fullstory-createexportrequest
- name: CreateUserRequest
  property_count: 5
  slug: fullstory-createuserrequest
- name: Endpoint
  property_count: 6
  slug: fullstory-endpoint
- name: EndpointList
  property_count: 1
  slug: fullstory-endpointlist
- name: Error
  property_count: 2
  slug: fullstory-error
- name: FullStory Event
  property_count: 6
  slug: fullstory-event
- name: EventType
  property_count: 3
  slug: fullstory-eventtype
- name: EventTypeConfig
  property_count: 2
  slug: fullstory-eventtypeconfig
- name: EventTypeList
  property_count: 1
  slug: fullstory-eventtypelist
- name: Operation
  property_count: 8
  slug: fullstory-operation
- name: FullStory Segment
  property_count: 5
  slug: fullstory-segment
- name: SegmentList
  property_count: 2
  slug: fullstory-segmentlist
- name: FullStory Session
  property_count: 3
  slug: fullstory-session
- name: SessionEvent
  property_count: 3
  slug: fullstory-sessionevent
- name: SessionEvents
  property_count: 1
  slug: fullstory-sessionevents
- name: SessionList
  property_count: 1
  slug: fullstory-sessionlist
- name: SessionSummary
  property_count: 3
  slug: fullstory-sessionsummary
- name: UpdateEndpointRequest
  property_count: 4
  slug: fullstory-updateendpointrequest
- name: FullStory User
  property_count: 8
  slug: fullstory-user
- name: FullStory Webhook Endpoint
  property_count: 6
  slug: fullstory-webhook-endpoint
json_structures:
- name: FullStory Structure
  property_count: 0
  slug: fullstory-structure
jsonld:
- class_count: 0
  name: Fullstory Context
  property_count: 7
  slug: fullstory-context
layout: provider
modified: '2026-05-19'
name: FullStory
nav: Providers
network: true
overview: 'FullStory publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Sessions API, Batch Import API, Endpoints API, and 8 more. Tagged areas include Session Replay, Product Analytics, Digital Experience, Behavioral Analytics, and Frontend Monitoring.


  The FullStory catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  FullStory''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: FullStory Plans Pricing
  plan_count: 1
  slug: fullstory-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: FullStory Rate Limits
  slug: fullstory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: FullStory — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: fullstory-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: FullStory — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: fullstory-jsonschema-spectral-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 35.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.05
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 66.0
    developer_ergonomics: 29.5
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/fullstory/fullstory-2026-06-20T181612.png
security:
- kind: authentication
  name: FullStory Authentication
  slug: fullstory-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FullStory Domain Security
  slug: fullstory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FullStory Vulnerability Disclosure
  slug: fullstory-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FullStory Trust Center
  slug: fullstory-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR
slug: fullstory
tags:
- Session Replay
- Product Analytics
- Digital Experience
- Behavioral Analytics
- Frontend Monitoring
website: https://www.fullstory.com/
---
