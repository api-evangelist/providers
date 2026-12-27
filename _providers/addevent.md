---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: platform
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: AddEvent Agentic Access
  operation_count: 22
  slug: addevent-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.addevent.com/calevent/v2
  baseurl_source: declared
  description: The Calendar subscribers API from AddEvent — 2 operation(s) for calendar subscribers.
  name: AddEvent Calendar subscribers API
  phrasing_intents:
  - id: search-calendar-subscribers
    intent: Search calendar subscribers
    question: Which calendars are subscribed to my calendar feed?
  - id: retrieve-calendar-subscriber
    intent: Get a calendar subscriber
    question: How do I look up one calendar subscriber by ID?
  - id: delete-calendar-subscriber
    intent: Delete a calendar subscriber
    question: How do I permanently remove a calendar subscriber?
  phrasing_ops: 3
  slug: addevent-calendar-subscribers-api
- baseURL: https://api.addevent.com/calevent/v2
  baseurl_source: declared
  description: The Calendars API from AddEvent — 2 operation(s) for calendars.
  name: AddEvent Calendars API
  phrasing_intents:
  - id: create-calendar
    intent: Create a calendar
    question: How do I create a new calendar?
  - id: search-calendars
    intent: Search my calendars
    question: Which calendars have I created?
  - id: retrieve-calendar
    intent: Get a calendar
    question: What are the details of one calendar?
  - id: update-calendar
    intent: Update a calendar
    question: Can I change the color or timezone of an existing calendar?
  - id: delete-calendar
    intent: Delete a calendar
    question: How do I permanently delete a calendar?
  phrasing_ops: 5
  slug: addevent-calendars-api
- baseURL: https://api.addevent.com/calevent/v2
  baseurl_source: declared
  description: The Events API from AddEvent — 2 operation(s) for events.
  name: AddEvent Events API
  phrasing_intents:
  - id: create-event
    intent: Create an event on a calendar
    question: How do I add an event to a calendar?
  - id: search-events
    intent: Search my events
    question: How do I find events I created on a calendar?
  - id: retrieve-event
    intent: Get an event
    question: What are the details of one event?
  - id: update-event
    intent: Update an event
    question: How do I change an event's time or title?
  - id: delete-event
    intent: Delete an event
    question: Can I permanently delete an event?
  phrasing_ops: 5
  slug: addevent-events-api
- baseURL: https://api.addevent.com/calevent/v2
  baseurl_source: declared
  description: The RSVP attendees API from AddEvent — 3 operation(s) for rsvp attendees.
  name: AddEvent RSVP attendees API
  phrasing_intents:
  - id: create-rsvp-attendee
    intent: RSVP a person for an event
    question: How do I add a guest to an event by email?
  - id: search-rsvp-attendees
    intent: Search RSVP attendees
    question: Who has RSVP'd to a particular event?
  - id: retrieve-rsvp-attendee
    intent: Get an RSVP attendee
    question: What's the RSVP response of one attendee?
  - id: update-rsvp-attendee
    intent: Change an RSVP response
    question: Can I change a guest's RSVP from maybe to going?
  - id: delete-rsvp-attendee
    intent: Cancel an RSVP
    question: Can I remove a guest from an event?
  phrasing_ops: 5
  slug: addevent-rsvp-attendees-api
- baseURL: https://api.addevent.com/calevent/v2
  baseurl_source: declared
  description: The Templates API from AddEvent — 3 operation(s) for templates.
  name: AddEvent Templates API
  phrasing_intents:
  - id: list-calendar-templates
    intent: List calendar templates
    question: Which calendar landing page templates do I have?
  - id: list-rsvp-forms
    intent: List RSVP forms
    question: What RSVP forms have I created for events?
  - id: list-event-templates
    intent: List event templates
    question: Which event landing page templates do I have?
  phrasing_ops: 3
  slug: addevent-templates-api
- baseURL: https://api.addevent.com/calevent/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Timezones API from AddEvent — 1 operation(s) for timezones.
  name: AddEvent Timezones API
  phrasing_intents:
  - id: list-timezones
    intent: List timezones supported by AddEvent
    question: Which timezones can I set on my events?
  phrasing_ops: 1
  slug: addevent-timezones-api
artifact_total: 18
common:
- group: auth
  href: https://artifacts.apis.io/addevent/well-known/addevent-addevent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addevent-addevent-security.txt
- group: agent
  href: https://artifacts.apis.io/addevent/agentic-access/addevent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/addevent-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/addevent/plans/addevent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/addevent-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/addevent/rules/addevent-rules.yml
  title: ''
  type: Spectral
  url: rules/addevent-rules.yml
- group: design
  href: https://artifacts.apis.io/addevent/json-ld/addevent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/addevent-context.jsonld
- group: design
  href: https://artifacts.apis.io/addevent/vocabulary/addevent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/addevent-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/addevent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/addevent/data-model/addevent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/addevent-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.addevent.com:443/c/legal/security
- group: auth
  href: https://artifacts.apis.io/addevent/authentication/addevent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/addevent-authentication.yml
- group: design
  href: https://artifacts.apis.io/addevent/errors/addevent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/addevent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/addevent/conformance/addevent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/addevent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/addevent/llms/addevent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/addevent-llms.txt
- group: auth
  href: https://artifacts.apis.io/addevent/well-known/addevent-jobs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/addevent-jobs-security.txt
- group: agent
  href: https://artifacts.apis.io/addevent/well-known/addevent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/addevent-well-known.yml
- group: other
  href: https://artifacts.apis.io/addevent/hosts/addevent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/addevent-hosts.yml
- group: other
  href: https://artifacts.apis.io/addevent/vendors/addevent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/addevent-vendors.yml
- group: build
  href: https://artifacts.apis.io/addevent/packages/addevent-packages.yml
  title: ''
  type: SDKs
  url: packages/addevent-packages.yml
- group: build
  href: https://artifacts.apis.io/addevent/packages/addevent-packages.yml
  title: ''
  type: Packages
  url: packages/addevent-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.addevent.com
- group: operate
  title: ''
  type: StatusPage
  url: https://addevent.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.addevent.com:443/c/legal/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.addevent.com/integrations/1684/roadmap/zapier
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AddEventinc
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.addevent.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.addevent.com/reference/getting-started
- group: auth
  href: https://artifacts.apis.io/addevent/security/addevent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/addevent-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/addevent/security/addevent-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/addevent-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/addevent/security/addevent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/addevent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.addevent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.addevent.com/c/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.addevent.com/c/documentation/calendar-events-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.addevent.com/c/plans-and-pricing
- group: company
  title: ''
  type: Blog
  url: https://www.addevent.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.addevent.com/signup?source=homepage&position=navigation&btn=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.addevent.com/c/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.addevent.com/c/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/addevent/terms/addevent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/addevent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/addevent/privacy/addevent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/addevent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/addevent/compliance/addevent-compliance.yml
  title: ''
  type: Attestations
  url: compliance/addevent-compliance.yml
- group: other
  href: https://artifacts.apis.io/addevent/eligibility/addevent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/addevent-eligibility.yml
created: '2026-10-27'
description: AddEvent provides calendar integration tools that let websites and apps add events to users’ calendars via simple buttons, dynamic links, and subscription calendars. Their platform includes RSVP forms, analytics, and marketing features to reduce no‑shows and improve event attendance. Developers can access a RESTful Calendar Events API, documentation, and SDKs to embed scheduling functionality across multiple platforms.
finops:
- has_sources: true
  method: derived
  name: AddEvent Finops
  primary_unit: subscription
  service_category: ''
  slug: addevent-finops
  template: false
image: https://cdn.addevent.com/web/images/opengraph-image.png
jsonld:
- class_count: 15
  name: Addevent Context
  property_count: 74
  slug: addevent-context
layout: provider
modified: '2026-10-27'
name: AddEvent
nav: Providers
network: true
overview: 'AddEvent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Calendar subscribers API, Calendars API, Events API, and 3 more. Tagged areas include Calendar, Integration, Marketing, Software-as-a-Service, and Event.


  The AddEvent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AddEvent''s developer surface includes authentication, support, changelog, getting-started guide, documentation, API reference, pricing, and 34 more developer resources.'
plans:
- name: AddEvent Plans Pricing
  plan_count: 7
  slug: addevent-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AddEvent API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: addevent-rules
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.35
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 47.1
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/addevent/addevent-2026-11-03T120246.png
security:
- kind: authentication
  name: AddEvent Authentication
  slug: addevent-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AddEvent Domain Security
  slug: addevent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AddEvent Vulnerability Disclosure
  slug: addevent-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: AddEvent Trust Center
  slug: addevent-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: addevent-create-and-retrieve-calendar
  slug: addevent-create-and-retrieve-calendar
  url: https://artifacts.apis.io/addevent/skills/addevent-create-and-retrieve-calendar.md
- name: addevent-manage-event
  slug: addevent-manage-event
  url: https://artifacts.apis.io/addevent/skills/addevent-manage-event.md
- name: addevent-rsvp-attendee-create-and-retrieve
  slug: addevent-rsvp-attendee-create-and-retrieve
  url: https://artifacts.apis.io/addevent/skills/addevent-rsvp-attendee-create-and-retrieve.md
slug: addevent
tags:
- Calendar
- Integration
- Marketing
- Software-as-a-Service
- Event
website: https://www.addevent.com/
---
