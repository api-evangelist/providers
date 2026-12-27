---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Avoma Agentic Access
  operation_count: 59
  slug: avoma-agentic-access
  summary_line: 59 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Calls API from Avoma — 2 operation(s) for calls.
  name: Avoma Calls API
  phrasing_intents:
  - id: getV1Calls
    intent: List calls in a date range
    question: Can I pull all calls made between two dates?
  - id: createExtCall
    intent: Import a call from a dialer
    question: How do I import a call from my dialer into Avoma?
  - id: getV1CallsByExternalId
    intent: Get a call by its external id
    question: Can I fetch a call from Avoma by my own external call id?
  - id: patchV1CallsByExternalId
    intent: Update a call's metadata after processing
    question: Can I update call metadata after the meeting has been processed?
  phrasing_ops: 4
  slug: avoma-calls-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: '**Deprecated**: The "Custom Category" feature is deprecated and will be removed in future versions. We recommend using the "Smart Category" feature instead.'
  name: Avoma Custom Category API
  phrasing_intents:
  - id: getV1CustomCategories
    intent: List custom categories
    question: What custom categories have we defined for our meetings?
  - id: getV1CustomCategoriesByUuid
    intent: Get a custom category
    question: How do I look up one custom category by its ID?
  phrasing_ops: 2
  slug: avoma-custom-category-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Engagement Analytics API from Avoma — 4 operation(s) for engagement analytics.
  name: Avoma Engagement Analytics API
  phrasing_intents:
  - id: getV1Engagement
    intent: List engagement metrics for all users
    question: How engaged are all users across the organization in meetings?
  - id: getV1EngagementByUserUuid
    intent: Get one user's engagement with each participant
    question: How much did one user listen to each participant in meetings?
  - id: getV1EngagementSummary
    intent: Get overall engagement summary for the org
    question: What are the organization's total conversations, shares and comments?
  - id: getV1EngagementByUserUuidSummary
    intent: Summarize a user's engagement with participants
    question: How engaged was a given user with each participant over a period?
  phrasing_ops: 4
  slug: avoma-engagement-analytics-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Meeting Outcomes API from Avoma — 2 operation(s) for meeting outcomes.
  name: Avoma Meeting Outcomes API
  phrasing_intents:
  - id: getV1MeetingOutcome
    intent: List meeting outcomes
    question: What meeting outcomes have been recorded for my organization?
  - id: postV1MeetingOutcome
    intent: Create a meeting outcome
    question: How do I record a new outcome from a meeting?
  - id: getV1MeetingOutcomeByUuid
    intent: Get a meeting outcome
    question: What label and description does a specific meeting outcome have?
  - id: patchV1MeetingOutcomeByUuid
    intent: Update a meeting outcome
    question: Can I change the label or description of a meeting outcome?
  - id: deleteV1MeetingOutcomeByUuid
    intent: Delete a meeting outcome
    question: How do I delete a meeting outcome I recorded by mistake?
  phrasing_ops: 5
  slug: avoma-meeting-outcomes-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Meeting Types API from Avoma — 2 operation(s) for meeting types.
  name: Avoma Meeting Types API
  phrasing_intents:
  - id: getV1MeetingType
    intent: List meeting types
    question: What meeting types are set up for my organization?
  - id: postV1MeetingType
    intent: Create a meeting type
    question: How do I add a new meeting type for my team?
  - id: getV1MeetingTypeByUuid
    intent: Get a meeting type
    question: How do I look up one meeting type by its UUID?
  - id: patchV1MeetingTypeByUuid
    intent: Update a meeting type
    question: How do I rename an existing meeting type?
  - id: deleteV1MeetingTypeByUuid
    intent: Delete a meeting type
    question: How do I remove a meeting type we no longer use?
  phrasing_ops: 5
  slug: avoma-meeting-types-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: Meetings are the foundation and starting point of the flow in Avoma. You can fetch recordings , transcriptions , ai notes , sentiments and coaching once the meeting is recorded and finished processing
  name: Avoma Meetings API
  phrasing_intents:
  - id: getV1MeetingSegments
    intent: Get segments of a meeting
    question: Can I get the speaker segments of a meeting by its UUID?
  - id: getV1Meetings
    intent: List meetings in a date range
    question: Which meetings happened between two dates?
  - id: getV1MeetingsByMeetingUuidInsights
    intent: Get insights for a completed meeting
    question: Can I get the insights for a meeting that has already ended?
  - id: getV1MeetingsByUuid
    intent: Get a single meeting
    question: Can I fetch one meeting by its UUID?
  - id: postV1MeetingsByUuidDrop
    intent: Drop a meeting the bot is in
    question: Can the bot drop a meeting it is currently in?
  phrasing_ops: 5
  slug: avoma-meetings-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: Avoma's meeting sentiment feature is a powerful tool designed to provide end users with a deeper understanding of the emotional tone and dynamics within their meetings. By analyzing the content of con
  name: Avoma Meetings Sentiments API
  phrasing_intents:
  - id: getV1MeetingSentiments
    intent: Get a meeting's sentiment summary
    question: How did participants feel about a specific meeting?
  phrasing_ops: 1
  slug: avoma-meetings-sentiments-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: Avoma's AI takes notes so that you can focus on engaging in the conversation. These notes are intelligently categorised using Avoma's Smart Categories feature, which employs natural language processin
  name: Avoma Notes API
  phrasing_intents:
  - id: getV1Notes
    intent: List notes from a date range
    question: Can I pull all notes taken in my organization between two dates?
  phrasing_ops: 1
  slug: avoma-notes-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: 'Recordings contain Audio and Video information for a completed meeting. Once recording is available you should be able to download the same using the pre-signed url. The url will be valid for 5 days. '
  name: Avoma Recording API
  phrasing_intents:
  - id: getV1Recordings
    intent: Get a meeting's recording
    question: Where do I get the video and audio recording of a meeting?
  - id: getV1RecordingsByUuid
    intent: Get a recording by its UUID
    question: How do I fetch a recording when I already have its recording UUID?
  phrasing_ops: 2
  slug: avoma-recording-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Revenue Intelligence [Beta] API from Avoma — 2 operation(s) for revenue intelligence [beta].
  name: Avoma Revenue Intelligence [Beta] API
  phrasing_intents:
  - id: getV1RevenueIntelTimeline
    intent: Get aggregated engagement metrics over time
    question: How much time did reps and customers spend on meetings and calls for an opportunity?
  - id: getV1RevenueIntelTimelineDetails
    intent: List detailed engagement records
    question: Who sent or received each email for an opportunity?
  phrasing_ops: 2
  slug: avoma-revenue-intelligence-beta-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Scorecard Evaluations API from Avoma — 1 operation(s) for scorecard evaluations.
  name: Avoma Scorecard Evaluations API
  phrasing_intents:
  - id: scorecard_evaluations_list
    intent: List scorecard evaluations for meetings
    question: Which scorecard evaluations exist for a meeting?
  phrasing_ops: 1
  slug: avoma-scorecard-evaluations-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Scorecards API from Avoma — 2 operation(s) for scorecards.
  name: Avoma Scorecards API
  phrasing_intents:
  - id: scorecards_list
    intent: List scorecard templates
    question: What scorecard templates are available to use?
  - id: scorecards_retrieve
    intent: Get a scorecard template
    question: How do I see the questions in a specific scorecard template?
  phrasing_ops: 2
  slug: avoma-scorecards-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: Smart Categories can help organize your meeting notes into logical groupings, making it effortless to navigate and extract specific information from large volumes of conversational data.
  name: Avoma Smart Category API
  phrasing_intents:
  - id: getV1SmartCategories
    intent: List smart categories
    question: What smart categories exist in my Avoma organization?
  - id: postV1SmartCategories
    intent: Create a smart category
    question: How do I create a smart category that tags recordings by keywords?
  - id: getV1SmartCategoriesByUuid
    intent: Get a smart category
    question: What keywords and prompts does a specific smart category use?
  - id: patchV1SmartCategoriesByUuid
    intent: Update a smart category
    question: Can I change the keywords or prompts of an existing smart category?
  phrasing_ops: 4
  slug: avoma-smart-category-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Snippets API from Avoma — 1 operation(s) for snippets.
  name: Avoma Snippets API
  phrasing_intents:
  - id: getV1Snippets
    intent: List meeting snippets
    question: How do I get the AI highlights from a meeting?
  phrasing_ops: 1
  slug: avoma-snippets-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: '`Templates` help in extraction of AI-generated notes based on mentioned categories. A template will be automatically inserted into the meeting notes page, if the `meeting type` is set and has a templa'
  name: Avoma Templates API
  phrasing_intents:
  - id: getV1Template
    intent: List meeting templates
    question: What meeting templates exist in my organization?
  - id: postV1Template
    intent: Create a meeting template
    question: How do I save a reusable meeting template?
  - id: getV1TemplateByUuid
    intent: Get a meeting template
    question: How do I view one meeting template by its ID?
  - id: putV1TemplateByUuid
    intent: Replace a meeting template
    question: How do I overwrite an existing meeting template?
  phrasing_ops: 4
  slug: avoma-templates-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: Transcription is generated for meeting's recording. This is available once the meeting recording is processed. Availability of transcription can be verified using `transcript_ready` parameter in get m
  name: Avoma Transcriptions API
  phrasing_intents:
  - id: getV1Transcriptions
    intent: List meeting transcriptions
    question: How do I get the transcription of one meeting?
  - id: getV1TranscriptionsByUuid
    intent: Get a meeting transcription
    question: Can I fetch a single transcription by its UUID?
  phrasing_ops: 2
  slug: avoma-transcriptions-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: The Users API from Avoma — 2 operation(s) for users.
  name: Avoma Users API
  phrasing_intents:
  - id: getV1Users
    intent: List users
    question: Who are the users in my Avoma account?
  - id: GetUser
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: avoma-users-api
- baseURL: https://api.avoma.com
  baseurl_source: declared
  description: '**Webhooks** Avoma Webhooks notify users about the successful occurrence of events within the Avoma application. Instead of polling or calling APIs to detect events, Avoma sends webhook events as HTTP'
  name: Avoma Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List active webhook subscriptions
    question: Which webhook subscriptions are active in my Avoma organization?
  - id: createWebhook
    intent: Subscribe a URL to an Avoma event
    question: How do I get Avoma to POST meeting notes to my own webhook URL?
  - id: webhookEventAinote
    intent: Receive AI notes when a meeting is ready
    question: What does Avoma send when AI notes are ready for a meeting?
  - id: webhookEventMeetingBookedViaScheduler
    intent: Receive a scheduler-booked meeting
    question: How do I get notified when someone books a meeting through my scheduling page?
  - id: webhookEventMeetingBookedViaSchedulerCanceled
    intent: Receive a canceled scheduler meeting
    question: How do I know when a scheduler-booked meeting is canceled?
  - id: webhookEventMeetingBookedViaSchedulerRescheduled
    intent: Receive a rescheduled meeting
    question: How do I get notified when a scheduler meeting is rescheduled?
  - id: webhookEventNewConversation
    intent: Receive a new conversation for Zapier
    question: What does the new conversation webhook contain for a Zapier trigger?
  - id: clearWebhookSigningSecret
    intent: Remove the webhook signing secret
    question: How do I stop Avoma from signing my webhook deliveries?
  phrasing_ops: 12
  slug: avoma-webhooks-api
artifact_total: 27
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.avoma.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/avoma/capabilities/avoma-capability-edges.yml
  title: Avoma Business Capability Map
  type: CapabilityMap
  url: capabilities/avoma-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/avoma/agentic-access/avoma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avoma-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/avoma/plans/avoma-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avoma-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/avoma/rules/avoma-rules.yml
  title: ''
  type: Spectral
  url: rules/avoma-rules.yml
- group: design
  href: https://artifacts.apis.io/avoma/vocabulary/avoma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/avoma-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.avoma.com/
- group: design
  href: https://artifacts.apis.io/avoma/errors/avoma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avoma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avoma/conformance/avoma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avoma-conformance.yml
- group: agent
  href: https://artifacts.apis.io/avoma/llms/avoma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avoma-llms.txt
- group: agent
  href: https://artifacts.apis.io/avoma/well-known/avoma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avoma-well-known.yml
- group: other
  href: https://artifacts.apis.io/avoma/hosts/avoma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avoma-hosts.yml
- group: other
  href: https://artifacts.apis.io/avoma/vendors/avoma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avoma-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avoma.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.avoma.com/
- group: auth
  title: ''
  type: Security
  url: https://www.avoma.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avoma.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.avoma.com/team/albert-lai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.avoma.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.avoma.com/release-notes
- group: auth
  href: https://artifacts.apis.io/avoma/authentication/avoma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avoma-authentication.yml
- group: auth
  href: https://artifacts.apis.io/avoma/security/avoma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/avoma-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/avoma/security/avoma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/avoma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/avoma/security/avoma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avoma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avoma.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.avoma.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.avoma.com/
- group: company
  title: ''
  type: Blog
  url: https://www.avoma.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.avoma.com/pricing
- group: commercial
  href: https://artifacts.apis.io/avoma/terms/avoma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avoma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avoma/privacy/avoma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avoma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avoma/compliance/avoma-compliance.yml
  title: ''
  type: Attestations
  url: compliance/avoma-compliance.yml
- group: other
  href: https://artifacts.apis.io/avoma/eligibility/avoma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avoma-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/avoma/data-license/avoma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avoma-data-license.yml
created: '2026-09-27'
description: Avoma is an AI-powered meeting assistant platform that automates note‑taking, scheduling, and coaching for sales and revenue teams. It records and transcribes meetings in real time, generates structured summaries, pushes data to CRMs, and provides AI‑driven sales coaching and guidance. The platform also offers lead routing, meeting reminders, and revenue intelligence tools to help organizations improve productivity and close deals faster.
finops:
- has_sources: true
  method: derived
  name: Avoma Finops
  primary_unit: seat
  service_category: ''
  slug: avoma-finops
  template: false
image: https://cdn.prod.website-files.com/5de236b4d41434460ade73ac/675b1cc5e923eddc26d5aa07_Og%20Image.webp
layout: provider
modified: '2026-10-06'
name: Avoma
nav: Providers
network: true
overview: 'Avoma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Calls API, Custom Category API, Engagement Analytics API, and 15 more. Tagged areas include Artificial Intelligence, Meeting Assistant, Sales Enablement, Automation, and Productivity.


  The Avoma catalog on APIs.io includes 1 Spectral governance ruleset.


  Avoma''s developer surface includes support, changelog, authentication, documentation, API reference, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Avoma Plans Pricing
  plan_count: 5
  slug: avoma-plans-pricing
- name: Avoma Price Estimates
  plan_count: 0
  slug: avoma-price-estimates
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Avoma API Rules
  rule_count: 12
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 3
  slug: avoma-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.36
  coverage:
    artifact_dirs: 32
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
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
    score: 27.8
screenshot: https://apis.io/screenshots/avoma/avoma-2026-10-11T101202.png
security:
- kind: authentication
  name: Avoma Authentication
  slug: avoma-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Avoma Domain Security
  slug: avoma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Avoma Vulnerability Disclosure
  slug: avoma-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Avoma Trust Center
  slug: avoma-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: avoma
tags:
- Artificial Intelligence
- Meeting Assistant
- Sales Enablement
- Automation
- Productivity
website: https://www.avoma.com/
---
