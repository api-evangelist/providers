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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: verified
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
  score: 28.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api-gateway.airmeet.com/prod
  baseurl_source: declared
  description: Exchange access/secret keys for an access token.
  name: Airmeet Authentication API
  phrasing_intents:
  - id: authenticate
    intent: Get an access token for the Airmeet API
    question: How do I get an access token to call the Airmeet API?
  phrasing_ops: 1
  slug: airmeet-authentication-api
- baseURL: https://api-gateway.airmeet.com/prod
  baseurl_source: declared
  description: Read events, participants, sessions, engagement and attendance data.
  name: Airmeet Event Details API
  phrasing_intents:
  - id: listAirmeets
    intent: List events I can access
    question: Which events can I see with my credentials?
  - id: getAirmeetInfo
    intent: Get an event's sessions and metadata
    question: What sessions are in a particular event?
  - id: getParticipants
    intent: List an event's registrants
    question: Who has registered for an event?
  - id: getCustomFields
    intent: Get an event's custom registration fields
    question: What custom fields did we ask registrants to fill in for an event?
  - id: getAttendees
    intent: Get an event's attendance data (async)
    question: How many people actually attended an event?
  - id: getSessionAttendees
    intent: Get attendance for one session (async)
    question: How many people attended a specific session?
  - id: listBooths
    intent: List the booths in an event
    question: What booths are set up for an event?
  - id: getBoothAttendance
    intent: Get attendance at one booth (async)
    question: How many people visited a specific booth?
  phrasing_ops: 14
  slug: airmeet-event-details-api
- baseURL: https://api-gateway.airmeet.com/prod
  baseurl_source: declared
  description: Create and manage events, speakers, sessions, booths and landing pages.
  name: Airmeet Manage Event API
  phrasing_intents:
  - id: createBooth
    intent: Add a booth to an event
    question: How do I add a sponsor booth to my Airmeet?
  - id: createAirmeet
    intent: Create an Airmeet event
    question: How do I create a virtual event for my community?
  - id: addSpeaker
    intent: Add a speaker to an event
    question: How do I add a speaker to my Airmeet?
  - id: createSession
    intent: Add a session to an event
    question: How do I schedule a session on my Airmeet?
  - id: deleteSession
    intent: Delete a session
    question: How do I remove a session from my Airmeet?
  - id: updateAirmeetStatus
    intent: Start, pause or end an event
    question: How do I start or end an Airmeet programmatically?
  - id: customizeLandingPage
    intent: Customize an event's landing page
    question: How do I change the landing page color and layout of my Airmeet?
  - id: duplicateAirmeet
    intent: Duplicate an event
    question: How do I copy an existing Airmeet to a new event?
  phrasing_ops: 8
  slug: airmeet-manage-event-api
- baseURL: https://api-gateway.airmeet.com/prod
  baseurl_source: declared
  description: List event series and the events within a series.
  name: Airmeet Manage Event Series API
  phrasing_intents:
  - id: listEventSeries
    intent: List event series
    question: Which event series exist in my community?
  - id: listEventSeriesEvents
    intent: List events in an event series
    question: What events are part of a given event series?
  phrasing_ops: 2
  slug: airmeet-manage-event-series-api
- baseURL: https://api-gateway.airmeet.com/prod
  baseurl_source: declared
  description: Add authorized attendees and block or unblock them.
  name: Airmeet Manage Registrations API
  phrasing_intents:
  - id: addAttendee
    intent: Add an attendee to an event
    question: How do I add a new attendee to an Airmeet?
  - id: blockAttendee
    intent: Block an attendee from an event
    question: How do I stop an attendee from entering an Airmeet?
  - id: unblockAttendee
    intent: Unblock an attendee
    question: How do I lift the block on an attendee?
  phrasing_ops: 3
  slug: airmeet-manage-registrations-api
- baseURL: https://api-gateway.airmeet.com/prod
  baseurl_source: declared
  description: Register webhook subscriptions for Airmeet event triggers.
  name: Airmeet Webhooks API
  phrasing_intents:
  - id: registerWebhook
    intent: Subscribe a URL to Airmeet event triggers
    question: How do I get Airmeet to send event notifications to my server?
  phrasing_ops: 1
  slug: airmeet-webhooks-api
artifact_total: 31
asyncapis:
- description: Airmeet delivers event engagement and lifecycle notifications via webhooks. Subscribers register a destination URL against a trigger via POST /platform-integration/v1/webhook-register (headers x-acces
  name: Airmeet Webhooks
  slug: airmeet-webhooks-asyncapi
collections:
- collection_type: postman
  name: Airmeet Public Authentication API
  slug: postman-airmeet-authentication-api
- collection_type: postman
  name: Airmeet Public Authentication Event Details API
  slug: postman-airmeet-event-details-api
- collection_type: postman
  name: Airmeet Public Authentication Manage Event API
  slug: postman-airmeet-manage-event-api
- collection_type: postman
  name: Airmeet Public Authentication Manage Event Series API
  slug: postman-airmeet-manage-event-series-api
- collection_type: postman
  name: Airmeet Public Authentication Manage Registrations API
  slug: postman-airmeet-manage-registrations-api
- collection_type: postman
  name: Airmeet Public Authentication Webhooks API
  slug: postman-airmeet-webhooks-api
- collection_type: open
  name: Airmeet Public Authentication API
  slug: open-airmeet-authentication-api
- collection_type: open
  name: Airmeet Public Authentication Event Details API
  slug: open-airmeet-event-details-api
- collection_type: open
  name: Airmeet Public Authentication Manage Event API
  slug: open-airmeet-manage-event-api
- collection_type: open
  name: Airmeet Public Authentication Manage Event Series API
  slug: open-airmeet-manage-event-series-api
- collection_type: open
  name: Airmeet Public Authentication Manage Registrations API
  slug: open-airmeet-manage-registrations-api
- collection_type: open
  name: Airmeet Public Authentication Webhooks API
  slug: open-airmeet-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/airmeet/plans/airmeet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airmeet-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.airmeet.com/hub/feed/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/airmeet/overview
- group: company
  title: ''
  type: Website
  url: https://www.airmeet.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.airmeet.com/support/solutions/82000362508
- group: docs
  title: ''
  type: Documentation
  url: https://help.airmeet.com/support/home
- group: docs
  title: ''
  type: APIReference
  url: https://help.airmeet.com/support/solutions/articles/82000467794-airmeet-public-api-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://help.airmeet.com/support/solutions/articles/82000467794-airmeet-public-api-introduction
- group: docs
  href: https://artifacts.apis.io/airmeet/openapi/_original/airmeet-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/airmeet-openapi.yml
- group: docs
  href: https://artifacts.apis.io/airmeet/asyncapi/airmeet-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/airmeet-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/airmeet/asyncapi/airmeet-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/airmeet-webhooks-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/airmeet/overlays/airmeet-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airmeet-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/airmeet/mcp/airmeet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/airmeet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/airmeet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/airmeet/authentication/airmeet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airmeet-authentication.yml
- group: design
  href: https://artifacts.apis.io/airmeet/conventions/airmeet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airmeet-conventions.yml
- group: design
  href: https://artifacts.apis.io/airmeet/errors/airmeet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airmeet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airmeet/data-model/airmeet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airmeet-data-model.yml
- group: design
  href: https://artifacts.apis.io/airmeet/lifecycle/airmeet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airmeet-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airmeet.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.airmeet.com/en/
- group: design
  href: https://artifacts.apis.io/airmeet/conformance/airmeet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airmeet-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.airmeet.com/hub/security-and-compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.airmeet.com/hub/security-and-compliance/
- group: auth
  href: https://artifacts.apis.io/airmeet/security/airmeet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airmeet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airmeet/security/airmeet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airmeet-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.airmeet.com/hub/responsible-disclosure/
- group: build
  title: ''
  type: Integrations
  url: https://www.airmeet.com/hub/product-integrations/
- group: operate
  title: ''
  type: Support
  url: https://help.airmeet.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.airmeet.com/hub/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airmeet.com/hub/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.airmeet.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airmeet.com/hub/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airmeet.com/hub/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/airmeet/terms/airmeet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airmeet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airmeet/privacy/airmeet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airmeet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airmeet/compliance/airmeet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/airmeet-compliance.yml
- group: other
  href: https://artifacts.apis.io/airmeet/eligibility/airmeet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airmeet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airmeet/ai-preferences/airmeet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airmeet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/airmeet/data-license/airmeet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airmeet-data-license.yml
created: '2026-07-17'
description: 'Airmeet is a virtual, hybrid and in-person events platform used to run webinars, conferences, summits, meetups, workshops and trade shows with interactive stages, networking lounges, booths, polls, Q&A and engagement analytics. Its Public API lets developers create and manage events (Airmeets), sessions, speakers, booths and event series; manage registrations (add, block and unblock attendees with custom fields); pull engagement and attendance data including polls, questions, UTMs, recordings and replay attendance; and subscribe to 24+ webhook event triggers. Authentication is a two-step flow: exchange an access key and secret key for a 30-day access token, then send it as the X-Airmeet-Access-Token header. The API is served from regional gateways (default Mumbai, EU and US). Airmeet is backed by Accel, Prosus Ventures and Redpoint Ventures.'
finops:
- has_sources: true
  method: derived
  name: Airmeet Finops
  primary_unit: yearly billing (16% off)
  service_category: ''
  slug: airmeet-finops
  template: false
image: https://www.airmeet.com/hub/wp-content/uploads/2023/03/Airmeet-Featured-Image.png
layout: provider
modified: '2026-10-06'
name: Airmeet
nav: Providers
network: true
overview: 'Airmeet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Event Details API, Manage Event API, and 3 more. Tagged areas include Company, Cloud Saas, Event, Virtual Events, and Webinars.


  The Airmeet catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Airmeet''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 33 more developer resources.'
plans:
- name: Airmeet Plans Pricing
  plan_count: 5
  slug: airmeet-plans-pricing
- name: Airmeet Price Estimates
  plan_count: 0
  slug: airmeet-price-estimates
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Airmeet API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 4
  slug: airmeet-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.19
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 60.3
    developer_ergonomics: 49.4
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 60.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airmeet/airmeet-2026-07-25T195432.png
security:
- kind: authentication
  name: Airmeet Authentication
  slug: airmeet-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: Airmeet Domain Security
  slug: airmeet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Airmeet Vulnerability Disclosure
  slug: airmeet-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Airmeet Trust Center
  slug: airmeet-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type 2
skill_count: 4
skills:
- name: Create and launch an Airmeet event
  slug: airmeet-create-and-launch-event
  url: https://artifacts.apis.io/airmeet/skills/airmeet-create-and-launch-event.md
- name: Manage event registrations
  slug: airmeet-manage-registrations
  url: https://artifacts.apis.io/airmeet/skills/airmeet-manage-registrations.md
- name: Pull post-event engagement and attendance data
  slug: airmeet-pull-engagement-data
  url: https://artifacts.apis.io/airmeet/skills/airmeet-pull-engagement-data.md
- name: Subscribe to Airmeet webhook events
  slug: airmeet-subscribe-webhooks
  url: https://artifacts.apis.io/airmeet/skills/airmeet-subscribe-webhooks.md
slug: airmeet
tags:
- Company
- Cloud Saas
- Event
- Virtual Events
- Webinars
- Event Management
- Community
- Webhook
website: https://www.airmeet.com/
---
