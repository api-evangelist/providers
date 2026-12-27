---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Apptoto Agentic Access
  operation_count: 43
  slug: apptoto-agentic-access
  summary_line: 43 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Address Books API from Apptoto — 1 operation(s) for address books.
  name: Apptoto Address Books API
  phrasing_intents:
  - id: v1address_books
    intent: List address books
    question: Which address books do I have?
  phrasing_ops: 1
  slug: apptoto-address-books-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Availability API from Apptoto — 1 operation(s) for availability.
  name: Apptoto Availability API
  phrasing_intents:
  - id: v1availability
    intent: Get appointment availability
    question: When are slots open on my booking page?
  phrasing_ops: 1
  slug: apptoto-availability-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Book Now API from Apptoto — 1 operation(s) for book now.
  name: Apptoto Book Now API
  phrasing_intents:
  - id: get_v1book_now
    intent: Book an appointment on a Booking Page
    question: How do I book a client into a booking page?
  phrasing_ops: 1
  slug: apptoto-book-now-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Booking Pages API from Apptoto — 1 operation(s) for booking pages.
  name: Apptoto Booking Pages API
  phrasing_intents:
  - id: v1booking_pages
    intent: List my booking pages
    question: Which booking pages have I created?
  phrasing_ops: 1
  slug: apptoto-booking-pages-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Bookings API from Apptoto — 1 operation(s) for bookings.
  name: Apptoto Bookings API
  phrasing_intents:
  - id: get_v1bookings
    intent: List bookings
    question: What bookings have been made?
  phrasing_ops: 1
  slug: apptoto-bookings-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Calendars API from Apptoto — 1 operation(s) for calendars.
  name: Apptoto Calendars API
  phrasing_intents:
  - id: v1calendars-1
    intent: List my calendars
    question: Which calendars do I have set up?
  phrasing_ops: 1
  slug: apptoto-calendars-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Contact API from Apptoto — 1 operation(s) for contact.
  name: Apptoto Contact API
  phrasing_intents:
  - id: v1contact
    intent: Look up a contact
    question: How do I find a contact by its Apptoto ID?
  phrasing_ops: 1
  slug: apptoto-contact-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Contacts API from Apptoto — 2 operation(s) for contacts.
  name: Apptoto Contacts API
  phrasing_intents:
  - id: v1contacts
    intent: List contacts in an address book
    question: How do I list contacts in a specific address book?
  - id: v1contacts-3
    intent: Create contacts
    question: How do I add new contacts to Apptoto?
  - id: v1contacts-1
    intent: Create or update contacts
    question: How do I upsert a contact by external ID?
  - id: v1contacts-2
    intent: Delete a contact
    question: How do I delete a single contact?
  - id: v1contactstag
    intent: Add or remove a tag on a contact
    question: How do I tag a contact as a prospect?
  phrasing_ops: 5
  slug: apptoto-contacts-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Conversation Messages API from Apptoto — 1 operation(s) for conversation messages.
  name: Apptoto Conversation Messages API
  phrasing_intents:
  - id: v1conversation_messages
    intent: List the messages in a conversation
    question: What messages have been exchanged in a conversation?
  phrasing_ops: 1
  slug: apptoto-conversation-messages-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Conversation Reply API from Apptoto — 1 operation(s) for conversation reply.
  name: Apptoto Conversation Reply API
  phrasing_intents:
  - id: v1conversation_reply
    intent: Reply to a conversation
    question: How do I reply to a customer conversation through the same channel and sender?
  phrasing_ops: 1
  slug: apptoto-conversation-reply-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Conversation Templates API from Apptoto — 1 operation(s) for conversation templates.
  name: Apptoto Conversation Templates API
  phrasing_intents:
  - id: v1conversation_templates
    intent: List message templates for starting conversations
    question: Which message templates can I use to start a conversation?
  phrasing_ops: 1
  slug: apptoto-conversation-templates-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Conversations API from Apptoto — 1 operation(s) for conversations.
  name: Apptoto Conversations API
  phrasing_intents:
  - id: v1conversations
    intent: List my conversations
    question: Which text, email or call threads have I had with each contact?
  phrasing_ops: 1
  slug: apptoto-conversations-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Event API from Apptoto — 3 operation(s) for event.
  name: Apptoto Event API
  phrasing_intents:
  - id: v1event
    intent: Get one event
    question: Can I fetch a single appointment event by its Apptoto id?
  - id: v1eventmark
    intent: Confirm or cancel all participants on an event
    question: How do I confirm every participant on an appointment?
  - id: v1eventtag
    intent: Add or remove a hashtag tag on an event
    question: How do I tag an appointment event with a hashtag?
  phrasing_ops: 3
  slug: apptoto-event-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Events API from Apptoto — 1 operation(s) for events.
  name: Apptoto Events API
  phrasing_intents:
  - id: v1events
    intent: List events
    question: How do I list events on a calendar?
  - id: v1events-1
    intent: Create events
    question: How do I add new events to Apptoto?
  - id: v1events-2
    intent: Delete an event
    question: How do I delete an event by its external id?
  - id: v1events-3
    intent: Create or update events
    question: How do I create events that send auto messages?
  phrasing_ops: 4
  slug: apptoto-events-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Import API from Apptoto — 1 operation(s) for import.
  name: Apptoto Import API
  phrasing_intents:
  - id: import-upload
    intent: Import contacts or events from a CSV
    question: How do I bulk import contacts or events from a CSV file?
  - id: v1import
    intent: Get an import
    question: How do I check the status of an import I started?
  phrasing_ops: 2
  slug: apptoto-import-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Lists API from Apptoto — 1 operation(s) for lists.
  name: Apptoto Lists API
  phrasing_intents:
  - id: v1lists
    intent: List opt-in and opt-out numbers
    question: Which phone numbers and emails are on my opt-out list?
  - id: v1lists-1
    intent: Add an entry to an opt-in or opt-out list
    question: How do I add a phone number to the opt-out list?
  - id: v1lists-3
    intent: Replace an opt-in or opt-out list
    question: How do I overwrite my entire opt-out list with a new set of numbers?
  - id: v1lists-2
    intent: Remove an entry from an opt-in or opt-out list
    question: How do I take a number off the opt-out list?
  phrasing_ops: 4
  slug: apptoto-lists-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Participant API from Apptoto — 2 operation(s) for participant.
  name: Apptoto Participant API
  phrasing_intents:
  - id: v1participantmark
    intent: Mark a participant's status
    question: How do I mark a participant as confirmed or cancelled?
  - id: v1participanttag
    intent: Add or remove a tag on a participant
    question: How do I tag a participant as VIP?
  phrasing_ops: 2
  slug: apptoto-participant-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Participants API from Apptoto — 2 operation(s) for participants.
  name: Apptoto Participants API
  phrasing_intents:
  - id: v1participants
    intent: List participants on an event
    question: Who is signed up for my event?
  - id: v1participants-1
    intent: Add a participant to an event
    question: How do I add a new person to an event?
  - id: v1participants-2
    intent: Change a participant's RSVP state
    question: How do I mark a participant as confirmed at an event?
  - id: v1participants-3
    intent: Remove a participant from the event
    question: How do I remove a participant from an event and stop messages going to them?
  - id: v1participants_auto_messages
    intent: List a participant's automated reminders
    question: Which automated reminders are scheduled for a participant?
  - id: v1participants_auto_messages-1
    intent: Queue or unqueue a participant's reminder
    question: How do I send a participant a reminder automatically?
  phrasing_ops: 6
  slug: apptoto-participants-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Start Conversation API from Apptoto — 1 operation(s) for start conversation.
  name: Apptoto Start Conversation API
  phrasing_intents:
  - id: v1start_conversation
    intent: Start a conversation by sending a message
    question: How do I start a conversation with a patient by SMS, email or call?
  phrasing_ops: 1
  slug: apptoto-start-conversation-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The Webhooks API from Apptoto — 1 operation(s) for webhooks.
  name: Apptoto Webhooks API
  phrasing_intents:
  - id: v1webhooks
    intent: List webhooks
    question: Which webhooks are set up on my account?
  - id: v1webhooks-1
    intent: Create a webhook
    question: How do I get notified by POST when an event happens?
  - id: v1webhooks-2
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: v1webhooks-3
    intent: Delete a webhook
    question: How do I stop a webhook from sending anything?
  phrasing_ops: 4
  slug: apptoto-webhooks-api
- baseURL: https://api.apptoto.com
  baseurl_source: declared
  description: The User Info API from Apptoto — 1 operation(s) for user info.
  name: Apptoto User Info API
  phrasing_intents:
  - id: v1userinfo
    intent: Get the signed-in user's profile
    question: How do I fetch the user profile for the signed-in user?
  phrasing_ops: 1
  slug: apptoto-user-info-api
artifact_total: 31
asyncapis:
- description: ''
  name: Apptoto Webhooks
  slug: apptoto-webhooks
common:
- group: other
  href: https://artifacts.apis.io/apptoto/capabilities/apptoto-capability-edges.yml
  title: Apptoto Business Capability Map
  type: CapabilityMap
  url: capabilities/apptoto-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apptoto/agentic-access/apptoto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apptoto-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apptoto/rate-limits/apptoto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apptoto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apptoto/plans/apptoto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apptoto-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apptoto/rules/apptoto-rules.yml
  title: ''
  type: Spectral
  url: rules/apptoto-rules.yml
- group: agent
  href: https://artifacts.apis.io/apptoto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apptoto/asyncapi/apptoto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apptoto-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/apptoto/authentication/apptoto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apptoto-authentication.yml
- group: design
  href: https://artifacts.apis.io/apptoto/errors/apptoto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apptoto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apptoto/conformance/apptoto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apptoto-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apptoto/llms/apptoto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apptoto-llms.txt
- group: agent
  href: https://artifacts.apis.io/apptoto/well-known/apptoto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apptoto-well-known.yml
- group: other
  href: https://artifacts.apis.io/apptoto/hosts/apptoto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apptoto-hosts.yml
- group: other
  href: https://artifacts.apis.io/apptoto/vendors/apptoto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apptoto-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.apptoto.com/apptoto-manual/article/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apptoto.com/tos
- group: operate
  title: ''
  type: Support
  url: https://www.apptoto.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apptoto.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apptoto.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.apptoto.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.apptoto.com/apptoto-manual/article/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.apptoto.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.apptoto.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/apptoto/scopes/apptoto-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apptoto-scopes.yml
- group: auth
  href: https://artifacts.apis.io/apptoto/security/apptoto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apptoto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apptoto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.apptoto.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apptoto.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.apptoto.com/about
- group: other
  href: https://artifacts.apis.io/apptoto/privacy/apptoto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apptoto-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apptoto.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.apptoto.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-28'
  detail: Documentation is served as HTML pages requiring JavaScript to render markdown, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://apidocs.apptoto.com/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: Apptoto provides automated appointment reminders via SMS, email, and voice messages to reduce no‑shows, streamline scheduling, and improve client satisfaction. Founded in 2010, the platform offers a 14‑day free trial and integrates with calendars, payment systems, and popular apps. It serves businesses of all sizes to grow revenue through reliable communications.
finops:
- has_sources: true
  method: derived
  name: Apptoto Finops
  primary_unit: subscription
  service_category: ''
  slug: apptoto-finops
  template: false
layout: provider
modified: '2026-10-28'
name: Apptoto
nav: Providers
network: true
overview: 'Apptoto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Address Books API, Availability API, Book Now API, and 18 more. Tagged areas include Company, Scheduling, Appointment-Reminders, SMS, and Email.


  The Apptoto catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Apptoto''s developer surface includes authentication, support, getting-started guide, engineering blog, API reference, documentation, pricing, and 25 more developer resources.'
plans:
- name: Apptoto Plans Pricing
  plan_count: 1
  slug: apptoto-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Apptoto Rate Limits
  slug: apptoto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Apptoto API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 2
  slug: apptoto-rules
scopes:
- name: Apptoto Scopes
  scope_count: 16
  slug: apptoto-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.4
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.49
  coverage:
    artifact_dirs: 31
    catalog_earned: 53.5
    catalog_earned_first_party: 16.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 61.2
    developer_ergonomics: 43.6
    discoverability: 71.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apptoto/apptoto-2026-11-03T121039.png
security:
- kind: authentication
  name: Apptoto Authentication
  slug: apptoto-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Apptoto Domain Security
  slug: apptoto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: apptoto-create-and-tag-contact
  slug: apptoto-create-and-tag-contact
  url: https://artifacts.apis.io/apptoto/skills/apptoto-create-and-tag-contact.md
slug: apptoto
tags:
- Company
- Scheduling
- Appointment-Reminders
- SMS
- Email
- Voice
website: https://apptoto.com/
---
