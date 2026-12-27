---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Qminder Agentic Access
  operation_count: 53
  slug: qminder-agentic-access
  summary_line: 53 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.qminder.com
  baseurl_source: declared
  description: Manage scheduled appointments
  name: Qminder Appointments API
  phrasing_intents:
  - id: create-appointment
    intent: Schedule a visitor's appointment
    question: How do I book a visitor into a queue line for a specific time slot?
  - id: create-auto-assign-appointment
    intent: Schedule an appointment auto-assigned to staff
    question: Can an appointment be assigned to the next available staff member automatically?
  - id: edit-appointment
    intent: Change an appointment's time or staff
    question: Can I move an existing appointment to a different time slot?
  - id: cancel-appointment
    intent: Cancel a scheduled appointment
    question: How do I cancel a visitor's scheduled appointment?
  - id: checkin-appointment
    intent: Check a visitor in for their appointment
    question: How do I check a visitor in for their scheduled appointment?
  - id: mark-appointment-noshow
    intent: Mark an appointment as a no-show
    question: How do I record that a visitor never showed up for their appointment?
  phrasing_ops: 6
  slug: qminder-appointments-api
- baseURL: https://api.qminder.com
  baseurl_source: declared
  description: Manage custom data fields for locations
  name: Qminder Input Fields API
  phrasing_intents:
  - id: create-input-field
    intent: Create a custom input field for a location
    question: How do I add a custom field for visitors to fill in at my location?
  - id: edit-input-field
    intent: Edit an existing input field
    question: Can I change the title shown to visitors on an existing input field?
  phrasing_ops: 2
  slug: qminder-input-fields-api
- baseURL: https://api.qminder.com
  baseurl_source: declared
  description: Manage virtual queues within locations
  name: Qminder Lines API
  phrasing_intents:
  - id: create-line
    intent: Create a line at a location
    question: How do I add a new queue to a location?
  - id: get-list-of-lines
    intent: List the lines at a location
    question: What queues are set up at a location?
  - id: editing-a-line
    intent: Rename or recolor a line
    question: Can I change the name of an existing line?
  - id: get-details-of-a-line
    intent: Get a line's details
    question: What color and settings does a specific line have?
  - id: deletion
    intent: Delete a line
    question: How do I permanently remove a queue?
  - id: enabling-a-line
    intent: Enable a disabled line
    question: How do I turn a disabled line back on?
  - id: disabling-a-line
    intent: Disable a line
    question: Can I temporarily turn off a line without deleting it?
  - id: archiving-a-line
    intent: Archive a line
    question: How do I archive a line that's no longer in use?
  phrasing_ops: 9
  slug: qminder-lines-api
- baseURL: https://api.qminder.com
  baseurl_source: declared
  description: Manage physical service locations
  name: Qminder Locations API
  phrasing_intents:
  - id: create-location
    intent: Create a new location
    question: How do I add a new restaurant or office location to my account?
  - id: edit-location
    intent: Update a location's details
    question: How do I change the name or address of a location?
  - id: get-details-of-a-location
    intent: Get a location's details
    question: What are the details of one location in my account?
  - id: get-desks-of-a-location
    intent: List the desks at a location
    question: Which desks are set up at a given location?
  - id: get-the-list-of-locations
    intent: List all locations
    question: Which locations are in my account?
  phrasing_ops: 5
  slug: qminder-locations-api
- baseURL: https://api.qminder.com
  baseurl_source: declared
  description: Manage visitor queue entries
  name: Qminder Tickets API
  phrasing_intents:
  - id: create-ticket
    intent: Create a ticket in a line
    question: How do I add a new visitor to a queue line?
  - id: searching-tickets
    intent: Search tickets in a line
    question: Which tickets are still waiting in a line?
  - id: counting-tickets
    intent: Count tickets in a line
    question: How many tickets are waiting in a line?
  - id: calling-a-ticket
    intent: Call a ticket at a desk
    question: How do I call a ticket at a specific desk?
  - id: re-calling-a-ticket
    intent: Recall a ticket
    question: How do I bring back a ticket that was called?
  - id: editing-a-ticket
    intent: Update a ticket's name, phone or line
    question: How do I change a visitor's phone number on their ticket?
  - id: marking-a-ticket-as-served
    intent: Mark a ticket as served
    question: How do I mark a ticket as served?
  - id: marking-a-ticket-as-no-show
    intent: Mark a ticket as a no-show
    question: How do I mark a visitor who didn't show up?
  phrasing_ops: 21
  slug: qminder-tickets-api
- baseURL: https://api.qminder.com
  baseurl_source: declared
  description: Manage user accounts and permissions
  name: Qminder Users API
  phrasing_intents:
  - id: getting-a-list-of-users
    intent: List users in a location
    question: Which staff users are set up in my Qminder location?
  - id: creating-a-user
    intent: Create a staff user
    question: How do I add a new staff member to Qminder?
  - id: getting-details-of-a-user
    intent: Get a user's details
    question: What roles and details does a particular user have?
  - id: getting-users-selected-desk-id
    intent: Get a user's selected desk
    question: Which desk has a staff member selected?
  - id: changing-the-users-selected-desk
    intent: Set a user's selected desk
    question: How do I assign a staff member to a different desk?
  - id: clearing-the-users-selected-desk
    intent: Clear a user's selected desk
    question: How do I remove a desk selection from a staff member?
  - id: getting-the-users-selected-lines
    intent: List a user's selected lines
    question: Which service lines has a staff member selected?
  - id: selecting-lines
    intent: Set a user's selected lines
    question: How do I assign several lines to a staff member?
  phrasing_ops: 8
  slug: qminder-users-api
- baseURL: https://api.qminder.com
  baseurl_source: declared
  description: Manage webhook subscriptions
  name: Qminder Webhooks API
  phrasing_intents:
  - id: adding-a-webhook
    intent: Add a webhook to receive queue events
    question: How do I get notified when a customer joins or leaves a queue?
  - id: removing-a-webhook
    intent: Remove a webhook
    question: How do I stop a webhook from sending events?
  phrasing_ops: 2
  slug: qminder-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Qminder Events Webhooks
  slug: qminder-events-webhooks
collections:
- collection_type: open
  name: Qminder Appointments API
  slug: open-qminder-appointments-api
- collection_type: open
  name: Qminder Appointments Input Fields API
  slug: open-qminder-input-fields-api
- collection_type: open
  name: Qminder Appointments Lines API
  slug: open-qminder-lines-api
- collection_type: open
  name: Qminder Appointments Locations API
  slug: open-qminder-locations-api
- collection_type: open
  name: Qminder Appointments Tickets API
  slug: open-qminder-tickets-api
- collection_type: open
  name: Qminder Appointments Users API
  slug: open-qminder-users-api
- collection_type: open
  name: Qminder Appointments Webhooks API
  slug: open-qminder-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/qminder/plans/qminder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qminder-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/qminder/capabilities/qminder-capability-edges.yml
  title: Qminder Business Capability Map
  type: CapabilityMap
  url: capabilities/qminder-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.qminder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.qminder.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.qminder.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.qminder.com/reference/overview
- group: docs
  href: https://artifacts.apis.io/qminder/openapi/_original/qminder-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/qminder-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/qminder/llms/qminder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qminder-llms.txt
- group: auth
  href: https://artifacts.apis.io/qminder/authentication/qminder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qminder-authentication.yml
- group: build
  href: https://artifacts.apis.io/qminder/packages/qminder-packages.yml
  title: ''
  type: SDKs
  url: packages/qminder-packages.yml
- group: build
  href: https://artifacts.apis.io/qminder/packages/qminder-packages.yml
  title: ''
  type: Packages
  url: packages/qminder-packages.yml
- group: agent
  href: https://artifacts.apis.io/qminder/mcp/qminder-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/qminder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qminder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/qminder/agentic-access/qminder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qminder-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qminder/asyncapi/qminder-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qminder-events-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/qminder/rate-limits/qminder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qminder-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/qminder/errors/qminder-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qminder-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qminder/conventions/qminder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qminder-conventions.yml
- group: design
  href: https://artifacts.apis.io/qminder/data-model/qminder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qminder-data-model.yml
- group: design
  href: https://artifacts.apis.io/qminder/conformance/qminder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qminder-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.qminder.com/security/
- group: auth
  href: https://artifacts.apis.io/qminder/security/qminder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qminder-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qminder/security/qminder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qminder-domain-security.yml
- group: other
  href: https://artifacts.apis.io/qminder/overlays/qminder-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qminder-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/qminder/lifecycle/qminder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qminder-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qminder.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Qminder
- group: company
  title: ''
  type: Blog
  url: https://www.qminder.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.qminder.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qminder.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.qminder.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.qminder.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qminder.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qminder.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.qminder.com
- group: commercial
  href: https://artifacts.apis.io/qminder/terms/qminder-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qminder-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qminder/privacy/qminder-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qminder-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qminder/compliance/qminder-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qminder-compliance.yml
- group: other
  href: https://artifacts.apis.io/qminder/eligibility/qminder-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qminder-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qminder/ai-preferences/qminder-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qminder-ai-preferences.yml
created: '2026-07-17'
description: Qminder is a cloud-based queue management and appointment scheduling platform that helps retail, healthcare, government, and education organizations manage visitor flow, virtual queues, and service points across physical locations. Its developer platform exposes a REST API and a GraphQL API (with real-time subscriptions) at api.qminder.com for creating tickets, calling and serving visitors, scheduling appointments, managing locations, lines, desks, users, and custom input fields, plus webhooks for ticket, line, and location events. An official JavaScript/TypeScript SDK (qminder-api) is published to npm.
finops:
- has_sources: true
  method: derived
  name: Qminder Finops
  primary_unit: subscription
  service_category: ''
  slug: qminder-finops
  template: false
image: https://www.qminder.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Qminder
nav: Providers
network: true
overview: 'Qminder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointments API, Input Fields API, Lines API, and 4 more. Tagged areas include Company, Queue Management, Appointment Scheduling, Visitor Management, and Customer Experience.


  The Qminder catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Qminder''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 33 more developer resources.'
plans:
- name: Qminder Plans Pricing
  plan_count: 7
  slug: qminder-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Qminder Rate Limits
  slug: qminder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Qminder API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 4
  slug: qminder-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.09
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 64.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qminder/qminder-2026-08-17T081418.png
security:
- kind: authentication
  name: Qminder Authentication
  slug: qminder-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qminder Domain Security
  slug: qminder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Qminder Trust Center
  slug: qminder-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: Check a visitor into a queue and serve them
  slug: qminder-check-in-and-serve
  url: https://artifacts.apis.io/qminder/skills/qminder-check-in-and-serve.md
- name: Register and manage webhook listeners
  slug: qminder-manage-webhooks
  url: https://artifacts.apis.io/qminder/skills/qminder-manage-webhooks.md
- name: Schedule and check in an appointment
  slug: qminder-schedule-appointment
  url: https://artifacts.apis.io/qminder/skills/qminder-schedule-appointment.md
slug: qminder
tags:
- Company
- Queue Management
- Appointment Scheduling
- Visitor Management
- Customer Experience
- REST
- GraphQL
- Webhook
- Software-as-a-Service
- Scheduling
website: https://www.qminder.com
---
