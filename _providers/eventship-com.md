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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Eventship Agentic Access
  operation_count: 27
  slug: eventship-com-agentic-access
  summary_line: 27 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Attendees API from Eventship — 1 operation(s) for attendees.
  name: Eventship Attendees API
  slug: eventship-com-attendees-api
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Broadcast API from Eventship — 2 operation(s) for broadcast.
  name: Eventship Broadcast API
  slug: eventship-com-broadcast-api
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Events API from Eventship — 3 operation(s) for events.
  name: Eventship Events API
  slug: eventship-com-events-api
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Hubs API from Eventship — 3 operation(s) for hubs.
  name: Eventship Hubs API
  slug: eventship-com-hubs-api
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Questions API from Eventship — 3 operation(s) for questions.
  name: Eventship Questions API
  slug: eventship-com-questions-api
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Registration API from Eventship — 1 operation(s) for registration.
  name: Eventship Registration API
  slug: eventship-com-registration-api
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Speakers API from Eventship — 3 operation(s) for speakers.
  name: Eventship Speakers API
  slug: eventship-com-speakers-api
- baseURL: https://api.eventship.com
  baseurl_source: declared
  description: The Ticket Types API from Eventship — 2 operation(s) for ticket types.
  name: Eventship Ticket Types API
  slug: eventship-com-ticket-types-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/eventship-com/capabilities/eventship-com-capability-edges.yml
  title: Eventship Business Capability Map
  type: CapabilityMap
  url: capabilities/eventship-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eventship-com/agentic-access/eventship-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eventship-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eventship-com/rules/eventship-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eventship-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eventship-com/json-ld/eventship-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eventship-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eventship-com/vocabulary/eventship-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eventship-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eventship-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eventship-com/data-model/eventship-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eventship-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/eventship-com/conventions/eventship-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eventship-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://eventship.com/security
- group: auth
  href: https://artifacts.apis.io/eventship-com/authentication/eventship-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eventship-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/eventship-com/errors/eventship-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eventship-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eventship-com/conformance/eventship-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eventship-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eventship-com/llms/eventship-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eventship-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-webservices-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-webservices-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-rising-tide-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-rising-tide-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-devportal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-devportal-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-cocardio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-cocardio-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-cname-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-cname-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-apidocs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-apidocs-security.txt
- group: auth
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventship-com-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/eventship-com/well-known/eventship-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eventship-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eventship-com/hosts/eventship-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eventship-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eventship-com/vendors/eventship-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eventship-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eventship.com/terms
- group: operate
  title: ''
  type: Support
  url: https://eventship.com/help
- group: auth
  title: ''
  type: Security
  url: https://eventship.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://eventship.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://eventship.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://developer.eventship.com/
- group: auth
  href: https://artifacts.apis.io/eventship-com/security/eventship-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eventship-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eventship-com/security/eventship-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eventship-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eventship-com/security/eventship-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventship-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventship.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventship.com/privacy
- group: commercial
  href: https://artifacts.apis.io/eventship-com/terms/eventship-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventship-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventship-com/privacy/eventship-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventship-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventship-com/eligibility/eventship-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventship-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventship-com/ai-preferences/eventship-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventship-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eventship-com/data-license/eventship-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eventship-com-data-license.yml
created: '2026-11-07'
description: The Eventship API lets you manage events, attendees, tickets, and more programmatically. Authenticate with your host API key. Every error response carries its body under `detail`, in one of three shapes. Most give an object with a machine-readable `code` and a human-readable `message`, plus occasional extra fields. Some give a plain string. A request that fails schema validation gives an array of validation objects. Check the type of `detail` before reading `code`.
image: https://eventship.com/favicon.ico
json_schemas:
- name: ApiResponse[dict]
  property_count: 3
  slug: eventship-com-api-response-dict
- name: ApiResponse[ExternalHubAgendaEntry]
  property_count: 3
  slug: eventship-com-api-response-external-hub-agenda-entry
- name: ApiResponse[ExternalHubAgendaResponse]
  property_count: 3
  slug: eventship-com-api-response-external-hub-agenda-response
- name: ApiResponse[ExternalHubList]
  property_count: 3
  slug: eventship-com-api-response-external-hub-list
- name: ApiResponse[ExternalTicketType]
  property_count: 3
  slug: eventship-com-api-response-external-ticket-type
- name: ApiResponse[list[ExternalTicketType]]
  property_count: 3
  slug: eventship-com-api-response-list-external-ticket-type
- name: SpeakerCreateRequest
  property_count: 12
  slug: eventship-com-api-schemas-event-speaker-create-request
- name: ExternalBroadcastRequest
  property_count: 5
  slug: eventship-com-external-broadcast-request
- name: ExternalEventCreateRequest
  property_count: 20
  slug: eventship-com-external-event-create-request
- name: ExternalEvent
  property_count: 26
  slug: eventship-com-external-event
- name: ExternalEventUpdateRequest
  property_count: 16
  slug: eventship-com-external-event-update-request
- name: ExternalHubAddEventRequest
  property_count: 1
  slug: eventship-com-external-hub-add-event-request
- name: ExternalQuestionResponse
  property_count: 7
  slug: eventship-com-external-question-response
- name: ExternalRegisterRequest
  property_count: 5
  slug: eventship-com-external-register-request
- name: ExternalRegistrationResponse
  property_count: 4
  slug: eventship-com-external-registration-response
- name: ExternalTicketTypeCreateRequest
  property_count: 8
  slug: eventship-com-external-ticket-type-create-request
- name: ExternalTicketTypeUpdateRequest
  property_count: 8
  slug: eventship-com-external-ticket-type-update-request
- name: PaginatedResponse[ExternalAttendee]
  property_count: 5
  slug: eventship-com-paginated-response-external-attendee
jsonld:
- class_count: 120
  name: Eventship Com Context
  property_count: 388
  slug: eventship-com-context
layout: provider
modified: '2026-11-07'
name: Eventship
nav: Providers
network: true
overview: 'Eventship publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Attendees API, Broadcast API, Events API, and 5 more. Tagged areas include Event, Attendees, Ticketing, and Event Management.


  The Eventship catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eventship''s developer surface includes authentication, support, pricing, API reference, and 37 more developer resources.'
plans:
- name: Eventship Plans Pricing
  plan_count: 0
  slug: eventship-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Eventship API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 8
  slug: eventship-com-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 29.5
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Eventship Authentication
  slug: eventship-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Eventship Domain Security
  slug: eventship-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Eventship Vulnerability Disclosure
  slug: eventship-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Eventship Trust Center
  slug: eventship-com-trust-center
  summary_line: ISO 27001, ISO 27017, ISO 27018, PCI DSS
skill_count: 2
skills:
- name: attendees
  slug: eventship-com-attendees
  url: https://artifacts.apis.io/eventship-com/skills/eventship-com-attendees.md
- name: events
  slug: eventship-com-events
  url: https://artifacts.apis.io/eventship-com/skills/eventship-com-events.md
slug: eventship-com
tags:
- Event
- Attendees
- Ticketing
- Event Management
website: https://eventship.com/
---
