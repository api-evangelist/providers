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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: BodySpec Agentic Access
  operation_count: 45
  slug: bodyspec-agentic-access
  summary_line: 45 operations · 10 acting
api_count: 1
apis:
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  conformant_ops: 0
  description: Health check and monitoring endpoints
  name: BodySpec API Status API
  phrasing_intents:
  - id: api_info_api_info_get
    intent: Get API information
    question: What version is the BodySpec API on and which endpoints does it expose?
  - id: health_check_health_get
    intent: Check API health
    question: Is the BodySpec API up and responding right now?
  phrasing_ops: 2
  slug: bodyspec-api-status-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Appointments scheduling and management
  name: BodySpec Appointments API
  phrasing_intents:
  - id: _list_appts_api_v1_users_me_appts_get
    intent: List my appointments
    question: What appointments do I have booked with BodySpec?
  - id: _get_appt_api_v1_users_me_appts__appt_id__get
    intent: Get an appointment
    question: What are the details of one of my appointments?
  phrasing_ops: 2
  slug: bodyspec-appointments-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  conformant_ops: 1
  description: Check appointment availability at locations
  name: BodySpec Availability API
  phrasing_intents:
  - id: _get_availability_api_v1_locations__location_id__availability_get
    intent: Get appointment slots at one location
    question: What appointment slots are available at a single location?
  - id: _get_multi_availability_api_v1_locations_availability_get
    intent: Get appointment slots across several locations
    question: Can I compare appointment slots across multiple locations in one request?
  phrasing_ops: 2
  slug: bodyspec-availability-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: The BodySpec API API from BodySpec — 0 operation(s) for bodyspec api.
  name: BodySpec BodySpec API
  slug: bodyspec-bodyspec-api-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  conformant_ops: 2
  description: Browse and search scan locations
  name: BodySpec Locations API
  phrasing_intents:
  - id: _list_locations_api_v1_locations_get
    intent: List scan locations
    question: Which BodySpec scan locations are near me?
  - id: _get_location_api_v1_locations__location_id__get
    intent: Get a scan location
    question: What are the details of one scan location?
  phrasing_ops: 2
  slug: bodyspec-locations-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Partner integration endpoints for user appointments
  name: BodySpec Partner Appointments API
  phrasing_intents:
  - id: _list_partner_user_appointments_api_v1_partners__partner_id__users__user_id__appts_get
    intent: List a partner user's appointments
    question: What appointments does a user have scheduled with my partner?
  phrasing_ops: 1
  slug: bodyspec-partner-appointments-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Partner integration endpoints for intake form submission
  name: BodySpec Partner Intake API
  phrasing_intents:
  - id: _create_intake_api_v1_partners__partner_id__users__user_id__intake_post
    intent: Create a user intake form for a partner
    question: How do I create an intake form for a user at my partner?
  phrasing_ops: 1
  slug: bodyspec-partner-intake-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Partner integration endpoints for medical order upload and management
  name: BodySpec Partner Orders API
  phrasing_intents:
  - id: _create_order_api_v1_partners__partner_id__orders_post
    intent: Upload a partner medical order
    question: How do I upload a doctor's order for a user?
  - id: _list_orders_api_v1_partners__partner_id__orders_get
    intent: List partner orders
    question: Which medical orders has my partner uploaded?
  - id: _get_order_api_v1_partners__partner_id__orders__order_id__get
    intent: Get a partner order
    question: What provider and date are on a partner order?
  - id: _update_order_api_v1_partners__partner_id__orders__order_id__patch
    intent: Update a partner order
    question: Can I change the provider name on an existing partner order?
  phrasing_ops: 4
  slug: bodyspec-partner-orders-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Partner integration endpoints for user results
  name: BodySpec Partner Results API
  phrasing_intents:
  - id: _list_partner_user_results_api_v1_partners__partner_id__users__user_id__results_get
    intent: List a partner user's DEXA results
    question: Which DEXA scans has a partner user completed?
  - id: _get_partner_user_result_detail_api_v1_partners__partner_id__users__user_id__results__result_id__get
    intent: Get a partner user result
    question: What sections are available on a partner user's DEXA result?
  - id: _create_partner_user_result_export_api_v1_partners__partner_id__users__user_id__results__result_id__export_post
    intent: Export a partner user's result
    question: Can I export a partner user's DEXA result as a PDF?
  - id: _get_partner_dexa_composition_api_v1_partners__partner_id__users__user_id__results__result_id__dexa_composition_get
    intent: Get body composition by region
    question: How much fat and lean mass does a partner user have in each body region?
  - id: _get_partner_dexa_bone_density_api_v1_partners__partner_id__users__user_id__results__result_id__dexa_bone_density_get
    intent: Get bone mineral density
    question: What is a partner user's bone mineral density score?
  - id: _get_partner_dexa_percentiles_api_v1_partners__partner_id__users__user_id__results__result_id__dexa_percentiles_get
    intent: Get DEXA percentiles
    question: How does a partner user's DEXA compare to age- and gender-matched peers?
  - id: _get_partner_dexa_visceral_fat_api_v1_partners__partner_id__users__user_id__results__result_id__dexa_visceral_fat_get
    intent: Get visceral fat analysis
    question: How much visceral fat does a partner user have?
  - id: _get_partner_dexa_rmr_api_v1_partners__partner_id__users__user_id__results__result_id__dexa_rmr_get
    intent: Get resting metabolic rate
    question: What is a partner user's estimated resting metabolic rate?
  phrasing_ops: 9
  slug: bodyspec-partner-results-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Partner integration endpoints for user management
  name: BodySpec Partner Users API
  phrasing_intents:
  - id: _list_partner_users_api_v1_partners__partner_id__users_get
    intent: List users linked to a partner
    question: Which users have linked their DEXA scans to my partner account?
  phrasing_ops: 1
  slug: bodyspec-partner-users-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Partner integration endpoints for webhook configuration
  name: BodySpec Partner Webhooks API
  phrasing_intents:
  - id: list_webhooks_api_v1_partners__partner_id__webhooks_get
    intent: List a partner's webhooks
    question: Which webhook URLs are configured for my partner account?
  - id: create_webhook_api_v1_partners__partner_id__webhooks_post
    intent: Create a webhook for a partner
    question: How do I send DEXA scan results to my own endpoint when a scan is uploaded?
  - id: get_webhook_api_v1_partners__partner_id__webhooks__webhook_id__get
    intent: Get a partner webhook
    question: What URL and events does one of my partner's webhooks send to?
  - id: update_webhook_api_v1_partners__partner_id__webhooks__webhook_id__patch
    intent: Update a partner webhook
    question: Can I change the URL of an existing partner webhook?
  - id: delete_webhook_api_v1_partners__partner_id__webhooks__webhook_id__delete
    intent: Delete a partner webhook
    question: How do I stop a partner from receiving webhook events?
  phrasing_ops: 5
  slug: bodyspec-partner-webhooks-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Partner integration endpoints for reservations
  name: BodySpec Reservations API
  phrasing_intents:
  - id: _list_partner_reservations_api_v1_partners__partner_id__reservations_get
    intent: List partner reservations
    question: What appointments have been booked for my partner integration?
  - id: _create_reservation_api_v1_partners__partner_id__reservations_post
    intent: Book an appointment for a partner
    question: How do I book an appointment for a user through my partner integration?
  - id: _get_partner_reservation_api_v1_partners__partner_id__reservations__appt_id__get
    intent: Get a partner reservation
    question: Did a specific partner appointment go through?
  - id: _cancel_reservation_api_v1_partners__partner_id__reservations__appt_id__delete
    intent: Cancel a partner reservation
    question: How do I cancel a partner appointment?
  phrasing_ops: 4
  slug: bodyspec-reservations-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Test results and analysis data
  name: BodySpec Results API
  phrasing_intents:
  - id: _get_results_api_v1_users_me_results__get
    intent: List my DEXA scan results
    question: What DEXA scans have I had?
  - id: _get_result_detail_api_v1_users_me_results__result_id__get
    intent: Get a DEXA scan result
    question: What sections are available in one of my scans?
  - id: _get_dexa_scan_info_api_v1_users_me_results__result_id__dexa_scan_info_get
    intent: Get a scan's metadata
    question: When was a scan performed and what was its scan ID?
  - id: _get_dexa_composition_api_v1_users_me_results__result_id__dexa_composition_get
    intent: Get body composition by region
    question: How much fat and lean mass do I have in each body region?
  - id: _get_dexa_bone_density_api_v1_users_me_results__result_id__dexa_bone_density_get
    intent: Get bone mineral density
    question: What is my bone mineral density from a scan?
  - id: _get_dexa_percentiles_api_v1_users_me_results__result_id__dexa_percentiles_get
    intent: Get percentile rankings for a scan
    question: Where do I rank against other people of my age and gender?
  - id: _get_dexa_visceral_fat_api_v1_users_me_results__result_id__dexa_visceral_fat_get
    intent: Get visceral fat analysis
    question: How much visceral fat do I have according to a scan?
  - id: _get_dexa_rmr_api_v1_users_me_results__result_id__dexa_rmr_get
    intent: Get resting metabolic rate estimate
    question: What is my estimated resting metabolic rate from a scan?
  phrasing_ops: 8
  slug: bodyspec-results-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  conformant_ops: 2
  description: Available scan types and services
  name: BodySpec Services API
  phrasing_intents:
  - id: _list_services_api_v1_services_get
    intent: List available scan services
    question: Which DEXA scan services can I book?
  - id: _get_service_api_v1_services__service_id__get
    intent: Get a scan service's details
    question: What does a specific scan service include?
  phrasing_ops: 2
  slug: bodyspec-services-api
- baseURL: https://app.bodyspec.com
  baseurl_source: declared
  description: Operations related to user management and profiles
  name: BodySpec Users API
  phrasing_intents:
  - id: _get_user_api_v1_users_me_get
    intent: Get my own user profile
    question: What profile details are stored for the signed-in user?
  - id: _update_user_api_v1_users_me_patch
    intent: Update my own user profile
    question: How do I change my own phone number?
  phrasing_ops: 2
  slug: bodyspec-users-api
artifact_total: 45
asyncapis:
- description: ''
  name: Bodyspec Webhooks
  slug: bodyspec-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bodyspec/capabilities/bodyspec-capability-edges.yml
  title: BodySpec Business Capability Map
  type: CapabilityMap
  url: capabilities/bodyspec-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bodyspec/vendors/bodyspec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bodyspec-vendors.yml
- group: agent
  href: https://artifacts.apis.io/bodyspec/agentic-access/bodyspec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bodyspec-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bodyspec/rules/bodyspec-rules.yml
  title: ''
  type: Spectral
  url: rules/bodyspec-rules.yml
- group: design
  href: https://artifacts.apis.io/bodyspec/json-ld/bodyspec-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bodyspec-context.jsonld
- group: design
  href: https://artifacts.apis.io/bodyspec/vocabulary/bodyspec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bodyspec-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bodyspec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bodyspec/asyncapi/bodyspec-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bodyspec-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bodyspec/data-model/bodyspec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bodyspec-data-model.yml
- group: design
  href: https://artifacts.apis.io/bodyspec/errors/bodyspec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bodyspec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bodyspec/conformance/bodyspec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bodyspec-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bodyspec/well-known/bodyspec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bodyspec-well-known.yml
- group: other
  href: https://artifacts.apis.io/bodyspec/hosts/bodyspec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bodyspec-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.bodyspec.com/sign-in
- group: auth
  href: https://artifacts.apis.io/bodyspec/scopes/bodyspec-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bodyspec-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bodyspec/authentication/bodyspec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bodyspec-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bodyspec/security/bodyspec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bodyspec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bodyspec.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.bodyspec.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.bodyspec.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bodyspec.com/pricing-packages
- group: company
  title: ''
  type: Blog
  url: https://www.bodyspec.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bodyspec.com/pricing-packages
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bodyspec.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bodyspec.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/bodyspec/terms/bodyspec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bodyspec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bodyspec/privacy/bodyspec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bodyspec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bodyspec/eligibility/bodyspec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bodyspec-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bodyspec/ai-preferences/bodyspec-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bodyspec-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bodyspec/data-license/bodyspec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bodyspec-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://app.bodyspec.com/openapi.json
  - status: null
    url: https://www.bodyspec.com/graphql
  - status: 401
    url: https://app.bodyspec.com/mcp
  - status: 401
    url: https://api.bodyspec.com/v1/graphql
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-10-02'
description: BodySpec provides full-body DEXA scanning services that deliver precise body composition data, including fat, muscle, and bone density. Their platform offers an API and MCP access for integrating scan results into health, fitness, and AI applications, supporting bookings, pricing, and data retrieval for individuals and enterprises.
image: https://static.bodyspec.com/at/55/6b/556bb64891d971a6
json_schemas:
- name: Appointment
  property_count: 7
  slug: bodyspec-appointment
- name: AvailabilityResponse
  property_count: 3
  slug: bodyspec-availability-response
- name: DexaComposition
  property_count: 5
  slug: bodyspec-dexa-composition-response
- name: IntakeCreateRequest
  property_count: 4
  slug: bodyspec-intake-create-request
- name: InteractiveFormatRequest
  property_count: 6
  slug: bodyspec-interactive-format-request
- name: LocationResponse
  property_count: 1
  slug: bodyspec-location-response
- name: LocationsListResponse
  property_count: 2
  slug: bodyspec-locations-list-response
- name: MultiLocationAvailabilityResponse
  property_count: 4
  slug: bodyspec-multi-location-availability-response
- name: OrderResponse
  property_count: 10
  slug: bodyspec-order-response
- name: PartnerUsersListResponse
  property_count: 2
  slug: bodyspec-partner-users-list-response
- name: PdfFormatRequest
  property_count: 6
  slug: bodyspec-pdf-format-request
- name: ServiceResponse
  property_count: 1
  slug: bodyspec-service-response
- name: ServicesListResponse
  property_count: 2
  slug: bodyspec-services-list-response
- name: User
  property_count: 5
  slug: bodyspec-user-response
- name: UserUpdateRequest
  property_count: 3
  slug: bodyspec-user-update-request
- name: WebhookCreateRequest
  property_count: 4
  slug: bodyspec-webhook-create-request
- name: WebhookResponse
  property_count: 6
  slug: bodyspec-webhook-response
- name: WebhookUpdateRequest
  property_count: 3
  slug: bodyspec-webhook-update-request
- name: WebhooksListResponse
  property_count: 1
  slug: bodyspec-webhooks-list-response
jsonld:
- class_count: 73
  name: Bodyspec Context
  property_count: 140
  slug: bodyspec-context
layout: provider
modified: '2026-10-02'
name: BodySpec
nav: Providers
network: true
overview: 'BodySpec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including API Status API, Appointments API, Availability API, and 12 more. Tagged areas include Company, Health, Fitness, and Data.


  The BodySpec catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BodySpec''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: BodySpec Plans Pricing
  plan_count: 0
  slug: bodyspec-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: BodySpec API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 3
  slug: bodyspec-rules
scopes:
- name: BodySpec Scopes
  scope_count: 3
  slug: bodyspec-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 12.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.87
  coverage:
    artifact_dirs: 34
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 43.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bodyspec/bodyspec-2026-11-03T122126.png
security:
- kind: authentication
  name: BodySpec Authentication
  slug: bodyspec-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: BodySpec Domain Security
  slug: bodyspec-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: bodyspec-manage-partner-webhooks
  slug: bodyspec-manage-partner-webhooks
  url: https://artifacts.apis.io/bodyspec/skills/bodyspec-manage-partner-webhooks.md
- name: bodyspec-partner-orders-create-and-manage
  slug: bodyspec-partner-orders-create-and-manage
  url: https://artifacts.apis.io/bodyspec/skills/bodyspec-partner-orders-create-and-manage.md
- name: bodyspec-partner-results-export
  slug: bodyspec-partner-results-export
  url: https://artifacts.apis.io/bodyspec/skills/bodyspec-partner-results-export.md
slug: bodyspec
tags:
- Company
- Health
- Fitness
- Data
website: https://www.bodyspec.com/
---
