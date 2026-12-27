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
    event_surface_described: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Airship Agentic Access
  operation_count: 29
  slug: airship-agentic-access
  summary_line: 29 operations · 15 acting
api_count: 1
apis:
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: Send push notifications across iOS, Android and web channels.
  name: Airship Push API
  phrasing_intents:
  - id: sendPush
    intent: Send a push notification
    question: How do I send a push notification to my users?
  - id: validatePush
    intent: Validate a push payload without sending
    question: Can I check a push payload for errors before sending it?
  phrasing_ops: 2
  slug: airship-push-api
- description: Register, list and manage channels (devices) and named users.
  name: Airship Channels & Named Users API
  slug: airship-channels-named-users-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: Create and manage segments and tags for targeting.
  name: Airship Segments API
  phrasing_intents:
  - id: listSegments
    intent: List message segments
    question: Which segments have I defined for targeting users?
  - id: createSegment
    intent: Create a message segment
    question: How do I define a new segment to target users?
  - id: getSegment
    intent: Get a message segment
    question: What query defines a particular segment?
  - id: deleteSegment
    intent: Delete a message segment
    question: How do I delete a segment I no longer use?
  phrasing_ops: 4
  slug: airship-segments-api
- description: Build automated and triggered journeys across channels.
  name: Airship Automation & Journeys API
  slug: airship-automation-journeys-api
- description: Send email and SMS messages alongside push.
  name: Airship Email & SMS API
  slug: airship-email-sms-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: Read message and engagement reports.
  name: Airship Reports API
  phrasing_intents:
  - id: reportSends
    intent: Get a report of app sends
    question: How many times has a message been sent to my app?
  - id: reportOpens
    intent: Get a report of app opens
    question: How many times have my users opened the app?
  phrasing_ops: 2
  slug: airship-reports-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Channels API from Airship — 2 operation(s) for channels.
  name: Airship Channels API
  phrasing_intents:
  - id: listChannels
    intent: List all channels
    question: Which channels are registered for push and in-app messaging?
  - id: getChannel
    intent: Get a channel
    question: How do I look up one channel by its ID?
  phrasing_ops: 2
  slug: airship-channels-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Custom Events API from Airship — 1 operation(s) for custom events.
  name: Airship Custom Events API
  phrasing_intents:
  - id: createCustomEvents
    intent: Record a custom event
    question: How do I record a custom event from my server?
  phrasing_ops: 1
  slug: airship-custom-events-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Lists API from Airship — 2 operation(s) for lists.
  name: Airship Lists API
  phrasing_intents:
  - id: listLists
    intent: List static contact lists
    question: Which static contact lists do I have?
  - id: createList
    intent: Create a static contact list
    question: How do I create a static list of contacts?
  - id: getList
    intent: Get a static contact list
    question: How do I see the contacts in one static list?
  - id: deleteList
    intent: Delete a static contact list
    question: How do I delete a static contact list?
  phrasing_ops: 4
  slug: airship-lists-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Message Center API from Airship — 2 operation(s) for message center.
  name: Airship Message Center API
  phrasing_intents:
  - id: deleteUserMessage
    intent: Delete one Message Center message
    question: How do I remove a single Message Center message from a user's inboxes?
  - id: batchDeleteUserMessages
    intent: Delete several Message Center messages at once
    question: Can I delete up to 50 Message Center messages in one request?
  phrasing_ops: 2
  slug: airship-message-center-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Named Users API from Airship — 3 operation(s) for named users.
  name: Airship Named Users API
  phrasing_intents:
  - id: listNamedUsers
    intent: List named users
    question: Which named users exist in my Airship account?
  - id: associateNamedUser
    intent: Associate a channel with a named user
    question: How do I link a device channel to a named user?
  - id: disassociateNamedUser
    intent: Disassociate a channel from a named user
    question: How do I unlink a channel from a named user?
  phrasing_ops: 3
  slug: airship-named-users-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Push API from Airship — 2 operation(s) for push.
  name: Airship Push API
  phrasing_intents:
  - id: sendPush
    intent: Send a push notification
    question: How do I send a push notification to my users?
  - id: validatePush
    intent: Validate a push payload without sending
    question: Can I check a push payload for errors before sending it?
  phrasing_ops: 2
  slug: airship-push-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Reports API from Airship — 2 operation(s) for reports.
  name: Airship Reports API
  phrasing_intents:
  - id: reportSends
    intent: Get a report of app sends
    question: How many times has a message been sent to my app?
  - id: reportOpens
    intent: Get a report of app opens
    question: How many times have my users opened the app?
  phrasing_ops: 2
  slug: airship-reports-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Schedules API from Airship — 2 operation(s) for schedules.
  name: Airship Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List scheduled messages
    question: Which messages are scheduled to go out?
  - id: createSchedule
    intent: Schedule a message
    question: How do I schedule a message to go out later?
  - id: getSchedule
    intent: Get a scheduled message
    question: What are the details of one scheduled message?
  - id: updateSchedule
    intent: Update a scheduled message
    question: Can I change a message I already scheduled?
  - id: deleteSchedule
    intent: Delete a scheduled message
    question: How do I cancel a scheduled message?
  phrasing_ops: 5
  slug: airship-schedules-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Segments API from Airship — 2 operation(s) for segments.
  name: Airship Segments API
  phrasing_intents:
  - id: listSegments
    intent: List message segments
    question: Which segments have I defined for targeting users?
  - id: createSegment
    intent: Create a message segment
    question: How do I define a new segment to target users?
  - id: getSegment
    intent: Get a message segment
    question: What query defines a particular segment?
  - id: deleteSegment
    intent: Delete a message segment
    question: How do I delete a segment I no longer use?
  phrasing_ops: 4
  slug: airship-segments-api
- baseURL: https://go.urbanairship.com/api
  baseurl_source: declared
  description: The Templates API from Airship — 2 operation(s) for templates.
  name: Airship Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List content templates
    question: Which content templates are available for my campaigns?
  - id: createTemplate
    intent: Create a content template
    question: How do I create a reusable template for messages?
  - id: getTemplate
    intent: Get a content template
    question: What are the details of one template?
  - id: deleteTemplate
    intent: Delete a content template
    question: How do I remove a template I no longer use?
  phrasing_ops: 4
  slug: airship-templates-api
artifact_total: 36
collections:
- collection_type: open
  name: Airship REST Channels API
  slug: open-airship-channels-api
- collection_type: open
  name: Airship REST Channels Custom Events API
  slug: open-airship-custom-events-api
- collection_type: open
  name: Airship REST Channels Lists API
  slug: open-airship-lists-api
- collection_type: open
  name: Airship REST Channels Message Center API
  slug: open-airship-message-center-api
- collection_type: open
  name: Airship REST Channels Named Users API
  slug: open-airship-named-users-api
- collection_type: open
  name: Airship REST Channels Push API
  slug: open-airship-push-api
- collection_type: open
  name: Airship REST Channels Reports API
  slug: open-airship-reports-api
- collection_type: open
  name: Airship REST Channels Schedules API
  slug: open-airship-schedules-api
- collection_type: open
  name: Airship REST Channels Segments API
  slug: open-airship-segments-api
- collection_type: open
  name: Airship REST Channels Templates API
  slug: open-airship-templates-api
- collection_type: open
  name: Airship REST API
  slug: open-airship
common:
- group: other
  href: https://artifacts.apis.io/airship/capabilities/airship-capability-edges.yml
  title: Airship Business Capability Map
  type: CapabilityMap
  url: capabilities/airship-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/airship/agentic-access/airship-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airship-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airship/security/airship-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airship-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airship/security/airship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airship-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airship/authentication/airship-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airship-authentication.yml
- group: auth
  href: https://artifacts.apis.io/airship/scopes/airship-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airship-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.airship.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airship-social
- group: company
  title: ''
  type: Website
  url: https://www.airship.com/
- group: commercial
  href: https://artifacts.apis.io/airship/plans/airship-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airship-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airship/rate-limits/airship-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airship-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airship/finops/airship-finops.yml
  title: ''
  type: FinOps
  url: finops/airship-finops.yml
created: '2026-05-08'
description: Airship is a mobile experience and customer engagement platform offering push, in-app, email, SMS, MMS, and feature-flagged in-app messaging across mobile and web.
finops:
- has_sources: true
  method: generated
  name: Airship Finops
  primary_unit: ''
  service_category: Notifications
  slug: airship-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airship.png
layout: provider
modified: '2026-05-08'
name: Airship
nav: Providers
network: true
overview: 'Airship publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Push API, Segments API, Reports API, and 13 more. Tagged areas include Notification, Push, Email, Mobile, and CDP.


  The Airship catalog on APIs.io includes 1 Spectral governance ruleset.


  Airship''s developer surface includes authentication, engineering blog, and 10 more developer resources.'
plans:
- name: Airship Plans Pricing
  plan_count: 1
  slug: airship-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Airship Rate Limits
  slug: airship-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Airship API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: airship-rules
scopes:
- name: Airship Scopes
  scope_count: 11
  slug: airship-scopes
  summary_line: 11 scopes · clientCredentials
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airship/airship-2026-06-20T171434.png
security:
- kind: authentication
  name: Airship Authentication
  slug: airship-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Airship Domain Security
  slug: airship-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Airship Vulnerability Disclosure
  slug: airship-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: airship
tags:
- Notification
- Push
- Email
- Mobile
- CDP
website: https://www.airship.com/
---
