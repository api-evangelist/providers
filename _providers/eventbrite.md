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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Eventbrite Agentic Access
  operation_count: 14
  slug: eventbrite-agentic-access
  summary_line: 14 operations · 3 acting
api_count: 1
apis:
- description: The Eventbrite Platform API is a REST API that lets developers manage events, attendees, orders, organizations, ticket classes, venues, categories, and event series on Eventbrite. The API uses OAuth 2
  name: Eventbrite Platform API
  slug: platform-api
- description: Eventbrite Webhooks deliver HTTP POST notifications to subscriber URLs when events such as event publish/unpublish, order placement and updates, attendee changes, refunds, and check-ins occur on Event
  name: Eventbrite Webhooks
  slug: webhooks
- description: The Eventbrite Python SDK is an open-source client library maintained by Eventbrite that provides idiomatic Python access to the Eventbrite Platform API for managing events, orders, attendees, and rel
  name: Eventbrite Python SDK
  slug: python-sdk
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Attendees API from Eventbrite — 1 operation(s) for attendees.
  name: Eventbrite Attendees API
  phrasing_intents:
  - id: listEventAttendees
    intent: List an event's attendees
    question: Who has bought tickets to my event?
  phrasing_ops: 1
  slug: eventbrite-attendees-api
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Categories API from Eventbrite — 1 operation(s) for categories.
  name: Eventbrite Categories API
  phrasing_intents:
  - id: listCategories
    intent: List event categories
    question: What categories can I use for events?
  phrasing_ops: 1
  slug: eventbrite-categories-api
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Events API from Eventbrite — 2 operation(s) for events.
  name: Eventbrite Events API
  phrasing_intents:
  - id: listOrganizationEvents
    intent: List an organization's events
    question: Which events does my organization have scheduled?
  - id: getEvent
    intent: Get an event
    question: How do I look up one event by its ID?
  - id: updateEvent
    intent: Update an event
    question: How do I change the details of an existing event?
  phrasing_ops: 3
  slug: eventbrite-events-api
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Orders API from Eventbrite — 2 operation(s) for orders.
  name: Eventbrite Orders API
  phrasing_intents:
  - id: listEventOrders
    intent: List orders for an event
    question: Which orders have been placed for my event?
  - id: getOrder
    intent: Get an order
    question: How do I look up one order by its ID?
  phrasing_ops: 2
  slug: eventbrite-orders-api
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Organizations API from Eventbrite — 1 operation(s) for organizations.
  name: Eventbrite Organizations API
  phrasing_intents:
  - id: listUserOrganizations
    intent: List organizations a user belongs to
    question: Which organizations does a user belong to?
  phrasing_ops: 1
  slug: eventbrite-organizations-api
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Ticket Classes API from Eventbrite — 1 operation(s) for ticket classes.
  name: Eventbrite Ticket Classes API
  phrasing_intents:
  - id: listTicketClasses
    intent: List ticket classes for an event
    question: What ticket classes are available for my event?
  - id: createTicketClass
    intent: Create a ticket class
    question: How do I add a new ticket type to an event?
  phrasing_ops: 2
  slug: eventbrite-ticket-classes-api
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Users API from Eventbrite — 1 operation(s) for users.
  name: Eventbrite Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current authenticated user
    question: Who am I logged in as on Eventbrite?
  phrasing_ops: 1
  slug: eventbrite-users-api
- baseURL: https://www.eventbriteapi.com/v3
  baseurl_source: declared
  description: The Venues API from Eventbrite — 2 operation(s) for venues.
  name: Eventbrite Venues API
  phrasing_intents:
  - id: getVenue
    intent: Get a venue
    question: How do I look up a venue's details by its ID?
  - id: listOrganizationVenues
    intent: List an organization's venues
    question: Which venues does an organization own?
  - id: createOrganizationVenue
    intent: Create a venue for an organization
    question: How do I add a new venue to an organizer?
  phrasing_ops: 3
  slug: eventbrite-venues-api
artifact_total: 26
collections:
- collection_type: open
  name: Eventbrite Platform Attendees API
  slug: open-eventbrite-attendees-api
- collection_type: open
  name: Eventbrite Platform Attendees Categories API
  slug: open-eventbrite-categories-api
- collection_type: open
  name: Eventbrite Platform Attendees Events API
  slug: open-eventbrite-events-api
- collection_type: open
  name: Eventbrite Platform Attendees Orders API
  slug: open-eventbrite-orders-api
- collection_type: open
  name: Eventbrite Platform Attendees Organizations API
  slug: open-eventbrite-organizations-api
- collection_type: open
  name: Eventbrite Platform Attendees Ticket Classes API
  slug: open-eventbrite-ticket-classes-api
- collection_type: open
  name: Eventbrite Platform Attendees Users API
  slug: open-eventbrite-users-api
- collection_type: open
  name: Eventbrite Platform Attendees Venues API
  slug: open-eventbrite-venues-api
- collection_type: open
  name: Eventbrite Platform API
  slug: open-eventbrite
common:
- group: other
  href: https://artifacts.apis.io/eventbrite/capabilities/eventbrite-capability-edges.yml
  title: Eventbrite Business Capability Map
  type: CapabilityMap
  url: capabilities/eventbrite-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/eventbrite/eventbrite-sdk-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/eventbrite/eventbrite-sdk-python/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/eventbrite/eventbrite-sdk-python/blob/master/CONTRIBUTING.rst
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/eventbrite/eventbrite-sdk-python/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/eventbrite/agentic-access/eventbrite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eventbrite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eventbrite/security/eventbrite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eventbrite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eventbrite/security/eventbrite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eventbrite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eventbrite/security/eventbrite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventbrite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eventbrite/authentication/eventbrite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eventbrite-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eventbrite
- group: company
  title: ''
  type: Website
  url: https://www.eventbrite.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.eventbrite.com/platform/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eventbrite.com/platform/api
- group: start
  title: ''
  type: SignupURL
  url: https://www.eventbrite.com/platform/api-keys
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/eventbrite
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eventbrite.com/support/articles/en_US/Troubleshooting/eventbrite-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eventbrite.com/support/articles/en_US/Troubleshooting/eventbrite-terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.eventbrite.com/support/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.eventbrite.com/blog/
- group: start
  title: ''
  type: Login
  url: https://www.eventbrite.com/signin/
- group: commercial
  href: https://artifacts.apis.io/eventbrite/terms/eventbrite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventbrite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventbrite/privacy/eventbrite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventbrite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventbrite/compliance/eventbrite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eventbrite-compliance.yml
- group: other
  href: https://artifacts.apis.io/eventbrite/eligibility/eventbrite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventbrite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventbrite/ai-preferences/eventbrite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventbrite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eventbrite/data-license/eventbrite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eventbrite-data-license.yml
created: '2026-05-05'
description: A global self-service ticketing and event technology platform for live experiences. Enables creators to plan, promote, and sell tickets for events of all sizes. The Eventbrite Platform exposes a REST API plus webhooks that lets developers manage events, attendees, orders, organizations, ticket classes, and venues.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eventbrite.png
layout: provider
modified: '2026-05-16'
name: Eventbrite
nav: Providers
network: true
overview: 'Eventbrite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Attendees API, Categories API, Events API, and 8 more. Tagged areas include Event, Event Technology, Ticketing, and Marketplace.


  The Eventbrite catalog on APIs.io includes 1 Spectral governance ruleset.


  Eventbrite''s developer surface includes authentication, documentation, support, engineering blog, and 23 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Eventbrite API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: eventbrite-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: base
      contribution: 0.77
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 33.5
    catalog_earned_first_party: 0.0
    catalog_gap: 81.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 13.6
    contract_quality: 49.2
    developer_ergonomics: 44.2
    discoverability: 51.8
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 50.0
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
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
    score: 0.0
screenshot: https://apis.io/screenshots/eventbrite/eventbrite-2026-06-20T180900.png
security:
- kind: authentication
  name: Eventbrite Authentication
  slug: eventbrite-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eventbrite Domain Security
  slug: eventbrite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eventbrite Vulnerability Disclosure
  slug: eventbrite-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Eventbrite Trust Center
  slug: eventbrite-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: eventbrite
tags:
- Event
- Event Technology
- Ticketing
- Marketplace
website: https://www.eventbrite.com/
---
