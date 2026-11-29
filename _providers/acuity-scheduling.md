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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Acuity Scheduling Agentic Access
  operation_count: 5
  slug: acuity-scheduling-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: REST API for managing appointments, appointment types, clients, calendars, availability, intake forms, products, and webhooks in Acuity Scheduling. Supports HTTP Basic Auth (User ID + API Key) for sin
  name: Acuity Scheduling REST API v1
  slug: rest-api-v1
- description: AsyncAPI 2.6 definition for Acuity Scheduling's outbound webhook surface. Models the documented appointment events (scheduled, rescheduled, canceled, changed) and order events (order.completed) delive
  name: Acuity Scheduling Webhooks
  slug: webhooks-asyncapi
- baseURL: https://acuityscheduling.com/api/v1
  baseurl_source: declared
  description: The Appointments API from Acuity Scheduling — 2 operation(s) for appointments.
  name: Acuity Scheduling Appointments API
  phrasing_intents:
  - id: getAppointments
    intent: List my scheduled appointments
    question: Which appointments are scheduled on my calendar?
  - id: postAppointments
    intent: Schedule an appointment
    question: How do I book a new appointment for a client?
  - id: putAppointmentsById
    intent: Update an appointment
    question: Can I change the time or notes on an existing appointment?
  phrasing_ops: 3
  slug: acuity-scheduling-appointments-api
- baseURL: https://acuityscheduling.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Meta API from Acuity Scheduling — 1 operation(s) for meta.
  name: Acuity Scheduling Meta API
  phrasing_intents:
  - id: getMeta
    intent: Get metadata for services
    question: What metadata is available for my services?
  phrasing_ops: 1
  slug: acuity-scheduling-meta-api
- baseURL: https://acuityscheduling.com/api/v1
  baseurl_source: declared
  description: The Payments API from Acuity Scheduling — 1 operation(s) for payments.
  name: Acuity Scheduling Payments API
  phrasing_intents:
  - id: getAppointmentsByIdPayments
    intent: List payments for an appointment
    question: What payments have been made on a booked appointment?
  phrasing_ops: 1
  slug: acuity-scheduling-payments-api
artifact_total: 14
collections:
- collection_type: open
  name: Acuity Scheduling Appointments API
  slug: open-acuity-scheduling-appointments-api
- collection_type: open
  name: Acuity Scheduling Webhooks
  slug: open-acuity-scheduling-asyncapi
- collection_type: open
  name: Acuity Scheduling Appointments Meta API
  slug: open-acuity-scheduling-meta-api
- collection_type: open
  name: Acuity Scheduling Appointments Payments API
  slug: open-acuity-scheduling-payments-api
- collection_type: open
  name: Acuity Scheduling API
  slug: open-acuity-scheduling
common:
- group: other
  href: https://artifacts.apis.io/acuity-scheduling/capabilities/acuity-scheduling-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/acuity-scheduling-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acuity-scheduling/agentic-access/acuity-scheduling-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acuity-scheduling-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acuity-scheduling/security/acuity-scheduling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acuity-scheduling-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acuity-scheduling/authentication/acuity-scheduling-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acuity-scheduling-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acuity-scheduling
- group: company
  title: ''
  type: Website
  url: https://acuityscheduling.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.acuityscheduling.com
- group: commercial
  title: ''
  type: Pricing
  url: https://acuityscheduling.com/signup.php
- group: start
  title: ''
  type: Signup
  url: https://acuityscheduling.com/signup.php
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.acuityscheduling.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.acuityscheduling.com/learn
created: '2026-05-11'
description: Acuity Scheduling is an online appointment scheduling platform (a Squarespace product) used by service businesses, coaches, and practitioners to manage client bookings, calendars, intake forms, payments, and reminders. The Acuity REST API provides programmatic access to appointments, appointment types, clients, calendars, availability, forms, and webhooks at acuityscheduling.com/api/v1. Authentication uses HTTP Basic Auth (User ID + API Key) for single accounts or OAuth 2.0 for multi-tenant applications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acuity-scheduling.png
layout: provider
modified: '2026-05-30'
name: Acuity Scheduling
nav: Providers
network: true
overview: 'Acuity Scheduling publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Webhooks, Appointments API, Meta API, and 2 more. Tagged areas include Appointment Scheduling, Booking, Calendar, Scheduling, and Squarespace.


  The Acuity Scheduling catalog on APIs.io includes 1 Spectral governance ruleset.


  Acuity Scheduling''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 6 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Acuity Scheduling API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: acuity-scheduling-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 52.1
    developer_ergonomics: 35.7
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acuity-scheduling/acuity-scheduling-2026-06-20T164418.png
security:
- kind: authentication
  name: Acuity Scheduling Authentication
  slug: acuity-scheduling-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Acuity Scheduling Domain Security
  slug: acuity-scheduling-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: acuity-scheduling
tags:
- Appointment Scheduling
- Booking
- Calendar
- Scheduling
- Squarespace
website: https://acuityscheduling.com
---
