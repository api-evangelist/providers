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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: SmartRoutes Agentic Access
  operation_count: 45
  slug: smartroutes-io-agentic-access
  summary_line: 45 operations · 22 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Booking API from SmartRoutes — 1 operation(s) for booking.
  name: SmartRoutes Booking API
  slug: smartroutes-io-booking-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Capacities API from SmartRoutes — 1 operation(s) for capacities.
  name: SmartRoutes Capacities API
  slug: smartroutes-io-capacities-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Custom Fields API from SmartRoutes — 1 operation(s) for custom fields.
  name: SmartRoutes Custom Fields API
  slug: smartroutes-io-custom-fields-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Customers API from SmartRoutes — 2 operation(s) for customers.
  name: SmartRoutes Customers API
  slug: smartroutes-io-customers-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Driver Questionnaires API from SmartRoutes — 2 operation(s) for driver questionnaires.
  name: SmartRoutes Driver Questionnaires API
  slug: smartroutes-io-driver-questionnaires-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Notification Tasks API from SmartRoutes — 1 operation(s) for notification tasks.
  name: SmartRoutes Notification Tasks API
  slug: smartroutes-io-notification-tasks-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Notifications API from SmartRoutes — 2 operation(s) for notifications.
  name: SmartRoutes Notifications API
  slug: smartroutes-io-notifications-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Order Statuses API from SmartRoutes — 2 operation(s) for order statuses.
  name: SmartRoutes Order Statuses API
  slug: smartroutes-io-order-statuses-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Orders API from SmartRoutes — 4 operation(s) for orders.
  name: SmartRoutes Orders API
  slug: smartroutes-io-orders-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Plans API from SmartRoutes — 6 operation(s) for plans.
  name: SmartRoutes Plans API
  slug: smartroutes-io-plans-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Proof of Delivery API from SmartRoutes — 2 operation(s) for proof of delivery.
  name: SmartRoutes Proof of Delivery API
  slug: smartroutes-io-proof-of-delivery-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Routes API from SmartRoutes — 6 operation(s) for routes.
  name: SmartRoutes Routes API
  slug: smartroutes-io-routes-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Third Parties API from SmartRoutes — 1 operation(s) for third parties.
  name: SmartRoutes Third Parties API
  slug: smartroutes-io-third-parties-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Vehicles API from SmartRoutes — 2 operation(s) for vehicles.
  name: SmartRoutes Vehicles API
  slug: smartroutes-io-vehicles-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: 'Configure a webhook receiver URL in your depot settings and SmartRoutes will deliver event notifications as they happen. Ten event types are emitted, each documented below with its payload schema and '
  name: SmartRoutes Webhooks API
  slug: smartroutes-io-webhooks-api
- baseURL: https://api.smartroutes.io/v2/
  baseurl_source: declared
  description: The Zone Groups API from SmartRoutes — 2 operation(s) for zone groups.
  name: SmartRoutes Zone Groups API
  slug: smartroutes-io-zone-groups-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/smartroutes-io/capabilities/smartroutes-io-capability-edges.yml
  title: SmartRoutes Business Capability Map
  type: CapabilityMap
  url: capabilities/smartroutes-io-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://smartroutes.io/guides/smartroutes-mcp-server/
- group: agent
  href: https://artifacts.apis.io/smartroutes-io/agentic-access/smartroutes-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartroutes-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smartroutes-io/plans/smartroutes-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartroutes-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartroutes-io/rules/smartroutes-io-rules.yml
  title: ''
  type: Spectral
  url: rules/smartroutes-io-rules.yml
- group: design
  href: https://artifacts.apis.io/smartroutes-io/json-ld/smartroutes-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartroutes-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartroutes-io/vocabulary/smartroutes-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartroutes-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartroutes-io/data-model/smartroutes-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartroutes-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartroutes-io/conventions/smartroutes-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/smartroutes-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/smartroutes-io/conventions/smartroutes-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartroutes-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/smartroutes-io/authentication/smartroutes-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartroutes-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/smartroutes-io/errors/smartroutes-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartroutes-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartroutes-io/conformance/smartroutes-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartroutes-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartroutes-io/llms/smartroutes-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartroutes-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartroutes-io/well-known/smartroutes-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartroutes-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartroutes-io/hosts/smartroutes-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartroutes-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/smartroutes-io/security/smartroutes-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartroutes-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartroutes.io/
- group: docs
  title: ''
  type: Documentation
  url: https://smartroutes.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://smartroutes.io/api
- group: operate
  title: ''
  type: Support
  url: https://smartroutes.io/support
- group: company
  title: ''
  type: Blog
  url: https://smartroutes.io/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://smartroutes.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartroutes.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartroutes.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://smartroutes.io/sign-up
created: '2026-11-24'
description: SmartRoutes provides route planning software for logistics and delivery operations. Their platform enables businesses to build optimized routes for drivers, send delivery notifications with live tracking, manage fleet tracking, barcode scanning, and define delivery zones. Integrated with various store and order systems, SmartRoutes serves industries such as logistics, furniture, couriers, retail, eCommerce, and cannabis, offering analytics and reporting to improve route efficiency and customer experience.
image: https://smartroutes.io/img/2024/sharing-image.png
json_schemas:
- name: BookingAvailabilityResponse
  property_count: 1
  slug: smartroutes-io-booking-availability-response
- name: DriverQuestionnaireSubmissionDetail
  property_count: 7
  slug: smartroutes-io-driver-questionnaire-submission-detail
- name: OrderStatusOption
  property_count: 2
  slug: smartroutes-io-order-status-option
- name: OrdersListResponse
  property_count: 1
  slug: smartroutes-io-orders-list-response
- name: PlanOptimisationResponse
  property_count: 3
  slug: smartroutes-io-plan-optimisation-response
- name: PlanSequenceResponse
  property_count: 1
  slug: smartroutes-io-plan-sequence-response
jsonld:
- class_count: 33
  name: Smartroutes Io Context
  property_count: 133
  slug: smartroutes-io-context
layout: provider
modified: '2026-11-24'
name: SmartRoutes
nav: Providers
network: true
overview: 'SmartRoutes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Booking API, Capacities API, Custom Fields API, and 13 more. Tagged areas include Logistics, Delivery, Route Planning, Software-as-a-Service, and Smart Routes.


  The SmartRoutes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SmartRoutes'' developer surface includes getting-started guide, authentication, documentation, API reference, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: SmartRoutes Plans Pricing
  plan_count: 3
  slug: smartroutes-io-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: SmartRoutes API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 7
  slug: smartroutes-io-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.3
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: SmartRoutes Authentication
  slug: smartroutes-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SmartRoutes Domain Security
  slug: smartroutes-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smartroutes-io
tags:
- Logistics
- Delivery
- Route Planning
- Software-as-a-Service
- Smart Routes
website: https://smartroutes.io/
---
