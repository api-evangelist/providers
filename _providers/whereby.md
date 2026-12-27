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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Whereby Agentic Access
  operation_count: 27
  slug: whereby-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- description: Bearer-authenticated REST API for creating meeting rooms, managing live sessions, retrieving recordings, transcriptions, summaries, and pulling usage insights. Base URL https://api.whereby.dev/v1.
  name: Whereby REST API
  slug: whereby-rest-api
- description: Outbound webhook notifications for room and session lifecycle events including client join/leave, knock, session start/end, recording finished, transcription started/finished/failed, and assistant req
  name: Whereby Webhooks
  slug: whereby-webhooks
- baseURL: https://api.whereby.dev/v1
  baseurl_source: spec
  description: The Insights API from Whereby — 4 operation(s) for insights.
  name: Whereby Insights API
  phrasing_intents:
  - id: insightsRooms
    intent: Get room usage insights
    question: How many meetings happened in each room?
  - id: insightsRoomSessions
    intent: Get room session insights
    question: How long did each room session last?
  - id: insightsParticipants
    intent: Get participant insights
    question: Which participants spoke the most across meetings?
  - id: insightsParticipant
    intent: Get insights for one participant
    question: What did a specific participant contribute to meetings?
  phrasing_ops: 4
  slug: whereby-insights-api
- baseURL: https://api.whereby.dev/v1
  baseurl_source: spec
  description: The Meetings API from Whereby — 2 operation(s) for meetings.
  name: Whereby Meetings API
  phrasing_intents:
  - id: listMeetings
    intent: List my meetings
    question: Which meetings have I scheduled?
  - id: createMeeting
    intent: Create a meeting
    question: How do I create a meeting that expires automatically after an end time?
  - id: getMeeting
    intent: Get a meeting
    question: What are the details of one meeting?
  - id: deleteMeeting
    intent: Delete a meeting
    question: How do I delete a meeting I no longer need?
  phrasing_ops: 4
  slug: whereby-meetings-api
- baseURL: https://api.whereby.dev/v1
  baseurl_source: spec
  description: The Recordings API from Whereby — 4 operation(s) for recordings.
  name: Whereby Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings
    question: Which recordings have been made in my account?
  - id: getRecording
    intent: Get a recording
    question: How do I fetch the media file of one recording?
  - id: deleteRecording
    intent: Delete a recording
    question: Can I permanently delete one recording?
  - id: getRecordingAccessLink
    intent: Get a recording's access link
    question: How do I share a recording with someone?
  - id: bulkDeleteRecordings
    intent: Delete several recordings at once
    question: Can I delete many recordings in one request?
  phrasing_ops: 5
  slug: whereby-recordings-api
- baseURL: https://api.whereby.dev/v1
  baseurl_source: spec
  description: The Rooms API from Whereby — 4 operation(s) for rooms.
  name: Whereby Rooms API
  phrasing_intents:
  - id: putRoomThemeLogo
    intent: Upload a logo for a room theme
    question: How do I upload a custom logo for my room's theme?
  - id: putRoomThemeTokens
    intent: Update a room's theme tokens
    question: Can I change the color theme tokens of a room?
  - id: putRoomBackground
    intent: Set the room background image
    question: How do I change the background image in a room?
  - id: putRoomKnockBackground
    intent: Set the knock page background image
    question: How do I change the background of the knock page?
  phrasing_ops: 4
  slug: whereby-rooms-api
- baseURL: https://api.whereby.dev/v1
  baseurl_source: spec
  description: The Summaries API from Whereby — 2 operation(s) for summaries.
  name: Whereby Summaries API
  phrasing_intents:
  - id: listSummaries
    intent: List meeting summaries
    question: What summaries have been generated for my meetings?
  - id: createSummary
    intent: Create a meeting summary
    question: How do I generate a summary for a meeting?
  - id: getSummary
    intent: Retrieve a meeting summary
    question: Can I fetch one meeting summary by its ID?
  - id: deleteSummary
    intent: Delete a meeting summary
    question: How do I delete a meeting summary?
  phrasing_ops: 4
  slug: whereby-summaries-api
- baseURL: https://api.whereby.dev/v1
  baseurl_source: spec
  description: The Transcriptions API from Whereby — 4 operation(s) for transcriptions.
  name: Whereby Transcriptions API
  phrasing_intents:
  - id: listTranscriptions
    intent: List meeting transcriptions
    question: Which meeting transcriptions have been generated?
  - id: createTranscription
    intent: Start a transcription for a recording
    question: How do I generate a transcription for a recording?
  - id: getTranscription
    intent: Get a transcription
    question: What does a specific transcription say?
  - id: deleteTranscription
    intent: Delete a transcription
    question: Can I delete a transcription I no longer need?
  - id: getTranscriptionAccessLink
    intent: Get a link to a transcription
    question: How do I share a transcription with someone?
  - id: bulkDeleteTranscriptions
    intent: Delete several transcriptions at once
    question: Can I delete multiple transcriptions in one request?
  phrasing_ops: 6
  slug: whereby-transcriptions-api
artifact_total: 37
asyncapis:
- description: ''
  name: Review
  slug: review
collections:
- collection_type: open
  name: Whereby REST Insights API
  slug: open-whereby-insights-api
- collection_type: open
  name: Whereby REST Insights Meetings API
  slug: open-whereby-meetings-api
- collection_type: open
  name: Whereby REST Insights Recordings API
  slug: open-whereby-recordings-api
- collection_type: open
  name: Whereby REST Insights Rooms API
  slug: open-whereby-rooms-api
- collection_type: open
  name: Whereby REST Insights Summaries API
  slug: open-whereby-summaries-api
- collection_type: open
  name: Whereby REST Insights Transcriptions API
  slug: open-whereby-transcriptions-api
- collection_type: open
  name: Whereby REST API
  slug: open-whereby
common:
- group: other
  href: https://artifacts.apis.io/whereby/capabilities/whereby-capability-edges.yml
  title: Whereby Business Capability Map
  type: CapabilityMap
  url: capabilities/whereby-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/whereby/plans/whereby-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whereby-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whereby/rate-limits/whereby-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whereby-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whereby/finops/whereby-finops.yml
  title: ''
  type: FinOps
  url: finops/whereby-finops.yml
- group: agent
  href: https://artifacts.apis.io/whereby/agentic-access/whereby-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whereby-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whereby/security/whereby-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/whereby-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/whereby/security/whereby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whereby-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whereby/authentication/whereby-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whereby-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://whereby.com
- group: other
  title: ''
  type: Product
  url: https://whereby.com/information/embedded/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whereby.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.whereby.com/reference/whereby-rest-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.whereby.com/reference/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.whereby.com/reference/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://whereby.com/information/embedded/pricing
- group: start
  title: ''
  type: Signup
  url: https://whereby.com/org/signup/embedded?signupFlowPlanType=embedded_free
- group: other
  title: ''
  type: Product
  url: https://whereby.com/information/select-product
- group: operate
  title: ''
  type: Support
  url: https://whereby.frontkb.com/en
- group: operate
  title: ''
  type: StatusPage
  url: https://wherebystatus.com/
- group: company
  title: ''
  type: Blog
  url: https://whereby.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whereby.com/information/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whereby.com/information/tos/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://careers.whereby.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whereby
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whereby
- group: build
  title: ''
  type: SDKs
  url: https://docs.whereby.com/reference/sdks
- group: design
  title: ''
  type: WebComponent
  url: https://docs.whereby.com/reference/web-component
- group: build
  title: ''
  type: BrowserSDK
  url: https://docs.whereby.com/reference/browser-sdk
- group: build
  title: ''
  type: AndroidSDK
  url: https://docs.whereby.com/reference/android-sdk
- group: build
  title: ''
  type: iOSSDK
  url: https://docs.whereby.com/reference/ios-sdk
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.whereby.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/whereby/terms/whereby-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whereby-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whereby/privacy/whereby-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whereby-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/whereby/eligibility/whereby-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whereby-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/whereby/ai-preferences/whereby-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/whereby-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/whereby/data-license/whereby-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/whereby-data-license.yml
created: '2026-05-23'
description: Whereby is an embeddable video API plus standalone meetings product that lets developers add browser-based, no-download video calls to their apps with a few lines of code or build deeply customized experiences via SDKs. The REST API at api.whereby.dev/v1 covers meetings, rooms, recordings, transcriptions, summaries, and insights.
features:
- Embeddable video calls via iframe, Web Component, or React Browser SDK
- Native Android and iOS SDKs
- REST API for programmatic meeting and room creation
- Cloud recording with retrieval via API
- AI-generated transcriptions and meeting summaries
- Breakout groups, in-call chat, and file sharing
- Pre-call device and connectivity checks
- Webhooks for room, session, recording, transcription, and assistant events
- Whereby-Signature HMAC verification on webhook deliveries
- Point-based rate limiting (100/min Build, 1000/min Enterprise)
- GDPR and ISO 27001 compliance, optional HIPAA configuration
- Global mesh network for low-latency media
finops:
- has_sources: true
  method: derived
  name: Whereby Finops
  primary_unit: subscription
  service_category: ''
  slug: whereby-finops
  template: false
image: https://whereby.com/static/whereby-logo.svg
layout: provider
modified: '2026-05-23'
name: Whereby
nav: Providers
network: true
overview: 'Whereby publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Insights API, Meetings API, Recordings API, and 5 more. Tagged areas include Video, Communications, Real-Time, WebRTC, and Embedded.


  The Whereby catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Whereby''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 29 more developer resources.'
plans:
- name: Whereby Plans Pricing
  plan_count: 3
  slug: whereby-plans-pricing
- name: Whereby Price Estimates
  plan_count: 0
  slug: whereby-price-estimates
random_paper: 38
rate_limits:
- limit_count: 2
  name: Whereby Rate Limits
  slug: whereby-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Whereby API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: whereby-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.45
  coverage:
    artifact_dirs: 31
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 13.6
    contract_quality: 54.6
    developer_ergonomics: 53.5
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 53.4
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whereby/whereby-2026-06-20T201431.png
security:
- kind: authentication
  name: Whereby Authentication
  slug: whereby-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Whereby Domain Security
  slug: whereby-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Whereby Trust Center
  slug: whereby-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: whereby
tags:
- Video
- Communications
- Real-Time
- WebRTC
- Embedded
- Meetings
- Collaboration
website: https://whereby.com
---
