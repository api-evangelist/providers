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
  - '{''url'': ''https://dyte.io/'', ''status'': 302, ''note'': ''declared website redirects to https://www.cloudflare.com/products/realtime/ — a different registrable domain (dyte.io -> cloudflare.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: Dyte Agentic Access
  operation_count: 27
  slug: dyte-agentic-access
  summary_line: 27 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.dyte.io/v2
  baseurl_source: declared
  description: Create and manage meeting rooms.
  name: Dyte Meetings API
  phrasing_intents:
  - id: listMeetings
    intent: List meetings
    question: Which meetings exist in my organization?
  - id: createMeeting
    intent: Create a meeting
    question: How do I create a new meeting room?
  - id: getMeeting
    intent: Get a meeting
    question: What are the details of a specific meeting?
  - id: updateMeeting
    intent: Update a meeting
    question: Can I rename an existing meeting?
  phrasing_ops: 4
  slug: dyte-meetings-api
- baseURL: https://api.dyte.io/v2
  baseurl_source: declared
  description: Add participants and issue/refresh their SDK auth tokens.
  name: Dyte Participants API
  phrasing_intents:
  - id: listParticipants
    intent: List participants in a meeting
    question: Who is in a particular meeting?
  - id: addParticipant
    intent: Add a participant to a meeting
    question: How do I invite a new person into a meeting?
  - id: getParticipant
    intent: Get a meeting participant
    question: What are the details of one participant in a meeting?
  - id: updateParticipant
    intent: Edit a meeting participant
    question: Can I change a participant's name or picture in a meeting?
  - id: deleteParticipant
    intent: Remove a participant from a meeting
    question: How do I kick someone out of a meeting?
  - id: regenerateParticipantToken
    intent: Issue a fresh auth token for a participant
    question: How do I give an existing participant a new auth token?
  phrasing_ops: 6
  slug: dyte-participants-api
- baseURL: https://api.dyte.io/v2
  baseurl_source: declared
  description: Start, stop, and fetch meeting recordings.
  name: Dyte Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings
    question: Which recordings have been saved for my meetings?
  - id: startRecording
    intent: Start recording a meeting
    question: How do I start recording a meeting?
  - id: getRecording
    intent: Get a recording
    question: What are the details of a specific recording?
  - id: updateRecording
    intent: Stop or update a recording
    question: How do I stop a recording that is in progress?
  - id: getActiveRecording
    intent: Get a meeting's active recording
    question: Is a meeting currently being recorded?
  phrasing_ops: 5
  slug: dyte-recordings-api
- baseURL: https://api.dyte.io/v2
  baseurl_source: declared
  description: Query completed and active sessions.
  name: Dyte Sessions API
  phrasing_intents:
  - id: listSessions
    intent: List completed sessions
    question: Which meetings have ended in my organization?
  - id: getSession
    intent: Get a completed session
    question: What happened in a specific ended meeting?
  - id: listSessionParticipants
    intent: List participants of a session
    question: Who joined a particular ended meeting?
  - id: getActiveSession
    intent: Get the active session of a meeting
    question: What is the active session for a meeting that is still running?
  phrasing_ops: 4
  slug: dyte-sessions-api
- baseURL: https://api.dyte.io/v2
  baseurl_source: declared
  description: Manage webhook event subscriptions.
  name: Dyte Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my organization?
  - id: createWebhook
    intent: Add a webhook
    question: How do I get notified when a meeting starts or ends?
  - id: updateWebhook
    intent: Edit a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 4
  slug: dyte-webhooks-api
- baseURL: https://api.dyte.io/v2
  baseurl_source: declared
  description: Manage livestreams for a meeting.
  name: Dyte Live Streams API
  phrasing_intents:
  - id: listLivestreams
    intent: List livestreams for a meeting
    question: Which livestreams have been started for a meeting?
  - id: startLivestream
    intent: Start livestreaming a meeting
    question: How do I start streaming a meeting to a livestream platform?
  - id: getActiveLivestream
    intent: Get the active livestream of a meeting
    question: Is a meeting currently being livestreamed?
  - id: stopLivestream
    intent: Stop the active livestream
    question: How do I stop a livestream that is already running?
  phrasing_ops: 4
  slug: dyte-live-streams-api
artifact_total: 20
collections:
- collection_type: open
  name: Dyte v2 REST Livestreams API
  slug: open-dyte-livestreams-api
- collection_type: open
  name: Dyte v2 REST Livestreams Meetings API
  slug: open-dyte-meetings-api
- collection_type: open
  name: Dyte v2 REST Livestreams Participants API
  slug: open-dyte-participants-api
- collection_type: open
  name: Dyte v2 REST Livestreams Recordings API
  slug: open-dyte-recordings-api
- collection_type: open
  name: Dyte v2 REST Livestreams Sessions API
  slug: open-dyte-sessions-api
- collection_type: open
  name: Dyte v2 REST Livestreams Webhooks API
  slug: open-dyte-webhooks-api
- collection_type: open
  name: Dyte v2 REST API
  slug: open-dyte
common:
- group: other
  href: https://artifacts.apis.io/dyte/capabilities/dyte-capability-edges.yml
  title: Dyte Business Capability Map
  type: CapabilityMap
  url: capabilities/dyte-capability-edges.yml
- group: other
  title: Cloudflare
  type: ParentCompany
  url: https://apis.io/providers/cloudflare/
- group: agent
  href: https://artifacts.apis.io/dyte/agentic-access/dyte-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dyte-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dyte/security/dyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyte-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dyte/authentication/dyte-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dyte-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dyte-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dyteio
- group: company
  title: ''
  type: Website
  url: https://dyte.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dyte.io/
- group: commercial
  href: https://artifacts.apis.io/dyte/plans/dyte-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dyte-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dyte/rate-limits/dyte-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dyte-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dyte/finops/dyte-finops.yml
  title: ''
  type: FinOps
  url: finops/dyte-finops.yml
created: '2026-06-20'
description: Dyte is a live video and voice developer platform offering client SDKs plus a v2 REST API for programmatically creating meetings, adding participants and issuing their auth tokens, querying completed sessions, and managing recordings, livestreams, and webhooks. Dyte was acquired by Cloudflare in 2025 and is transitioning into Cloudflare RealtimeKit; the Dyte SDKs and APIs are in maintenance mode.
finops:
- has_sources: true
  method: generated
  name: Dyte Finops
  primary_unit: ''
  service_category: Communications and Real-Time Media
  slug: dyte-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dyte.png
layout: provider
modified: '2026-06-20'
name: Dyte
nav: Providers
network: true
overview: 'Dyte publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Meetings API, Participants API, Recordings API, and 3 more. Tagged areas include Video, Voice, Real-Time, WebRTC, and SDK.


  The Dyte catalog on APIs.io includes 1 Spectral governance ruleset.


  Dyte''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Dyte Plans Pricing
  plan_count: 3
  slug: dyte-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Dyte Rate Limits
  slug: dyte-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Dyte API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: dyte-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.8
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dyte/dyte-2026-06-20T180436.png
security:
- kind: authentication
  name: Dyte Authentication
  slug: dyte-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dyte Domain Security
  slug: dyte-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: dyte
tags:
- Video
- Voice
- Real-Time
- WebRTC
- SDK
- Communications
website: https://dyte.io/
---
