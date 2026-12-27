---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: CDK Global Agentic Access
  operation_count: 25
  slug: cdk-global-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 5
apis:
- description: Fortellis is CDK Global's open automotive commerce platform — an API gateway, app marketplace, and developer community that brokers data flow between dealerships, ISVs, OEMs, heavy-truck, and powerspo
  name: Fortellis Platform
  slug: fortellis-platform
- description: AsyncAPI specification for the Fortellis Event Relay data-plane proxy used by event sources to publish events into Fortellis for fan-out to subscribers.
  name: Fortellis Event Relay Data Plane Proxy (AsyncAPI)
  slug: fortellis-event-relay-data-plane
- description: Hello World AsyncAPI reference distributed by Fortellis to teach the asynchronous API pattern, channel topology, and message envelope conventions used across Fortellis event APIs.
  name: Fortellis AsyncAPI Hello World Reference
  slug: fortellis-async-hello-world
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The adopt API from CDK Global — 2 operation(s) for adopt.
  name: CDK Global Adopt API
  slug: cdk-global-adopt-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The adopt delete API from CDK Global — 1 operation(s) for adopt delete.
  name: CDK Global adopt delete API
  slug: cdk-global-adopt-delete-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The adopt update API from CDK Global — 1 operation(s) for adopt update.
  name: CDK Global adopt update API
  slug: cdk-global-adopt-update-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The cancel API from CDK Global — 1 operation(s) for cancel.
  name: CDK Global Cancel API
  slug: cdk-global-cancel-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The create API from CDK Global — 1 operation(s) for create.
  name: CDK Global Create API
  slug: cdk-global-create-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The events API from CDK Global — 1 operation(s) for events.
  name: CDK Global Events API
  slug: cdk-global-events-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The manage API from CDK Global — 1 operation(s) for manage.
  name: CDK Global Manage API
  slug: cdk-global-manage-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The query API from CDK Global — 6 operation(s) for query.
  name: CDK Global Query API
  slug: cdk-global-query-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The Service Booking API from CDK Global — 6 operation(s) for service booking.
  name: CDK Global Service Booking API
  slug: cdk-global-service-booking-api
- baseURL: https://api.fortellis.io
  baseurl_source: declared
  description: The update API from CDK Global — 1 operation(s) for update.
  name: CDK Global Update API
  slug: cdk-global-update-api
arazzos:
- description: Create a booking session, add a requested service item, and read it back.
  name: CDK Global Add Service Session Item
  slug: cdk-global-add-service-session-item-workflow
- description: Create a booking session, discover an available store and slot, and book it.
  name: CDK Global Book Service Session
  slug: cdk-global-book-service-session-workflow
- description: Find a customer's appointment, confirm it exists, then cancel it with a reason.
  name: CDK Global Cancel Service Appointment
  slug: cdk-global-cancel-appointment-workflow
- description: Add a record to the data domain store and read it back by its identifier.
  name: CDK Global Create Data Record
  slug: cdk-global-create-data-record-workflow
- description: List a store's open slots and pull the full detail of the first slot.
  name: CDK Global Inspect Available Slot
  slug: cdk-global-inspect-available-slot-workflow
- description: Health-check the parts store, then look up a product only when it is up.
  name: CDK Global Parts Availability Check
  slug: cdk-global-parts-availability-check-workflow
- description: List parts inventory, pull a product's detail, then read its size.
  name: CDK Global Parts Inventory Lookup
  slug: cdk-global-parts-inventory-lookup-workflow
- description: Read a service appointment, then relay it as an event to an event sink.
  name: CDK Global Relay Appointment Event
  slug: cdk-global-relay-appointment-event-workflow
- description: Confirm a booking session item exists, then remove it from the session.
  name: CDK Global Remove Service Session Item
  slug: cdk-global-remove-service-session-item-workflow
- description: Read an existing appointment, update its date/time, then confirm the change.
  name: CDK Global Reschedule Service Appointment
  slug: cdk-global-reschedule-appointment-workflow
- description: Create a service appointment for a vehicle and read it back to confirm.
  name: CDK Global Schedule Service Appointment
  slug: cdk-global-schedule-service-appointment-workflow
- description: Read a data-domain record, branch on whether it exists, then update it.
  name: CDK Global Update Data Record
  slug: cdk-global-update-data-record-workflow
- description: Create a booking session, query a requested item, and update its details.
  name: CDK Global Update Service Session Item
  slug: cdk-global-update-service-session-item-workflow
artifact_total: 71
asyncapis:
- description: Provides an Event Source (Publisher) the ability to post event through Fortellis Event Relay.
  name: Fortellis Event Relay Data API
  slug: fortellis-event-relay-data-plane-proxy-asyncapi
- description: This is the example hellos world asynchronous API.
  name: Hello World
  slug: fortellis-hello-world-asyncapi
collections:
- collection_type: postman
  name: appointments
  slug: postman-fortellis-appointments
- collection_type: postman
  name: Fortellis Event Relay Webhook
  slug: postman-fortellis-event-relay-webhook
- collection_type: postman
  name: Fortellis Sample Application
  slug: postman-fortellis-parts-store
- collection_type: postman
  name: Pet Adoption
  slug: postman-fortellis-pet-adoption
- collection_type: postman
  name: Booking Sessions
  slug: postman-fortellis-user-service
- collection_type: open
  name: appointments adopt API
  slug: open-cdk-global-adopt-api
- collection_type: open
  name: appointments adopt adopt delete API
  slug: open-cdk-global-adopt-delete-api
- collection_type: open
  name: appointments adopt adopt update API
  slug: open-cdk-global-adopt-update-api
- collection_type: open
  name: appointments adopt cancel API
  slug: open-cdk-global-cancel-api
- collection_type: open
  name: appointments adopt create API
  slug: open-cdk-global-create-api
- collection_type: open
  name: appointments adopt events API
  slug: open-cdk-global-events-api
- collection_type: open
  name: appointments adopt manage API
  slug: open-cdk-global-manage-api
- collection_type: open
  name: appointments adopt query API
  slug: open-cdk-global-query-api
- collection_type: open
  name: appointments adopt Service Booking API
  slug: open-cdk-global-service-booking-api
- collection_type: open
  name: appointments adopt update API
  slug: open-cdk-global-update-api
- collection_type: open
  name: appointments
  slug: open-fortellis-appointments
- collection_type: open
  name: Fortellis Event Relay Webhook
  slug: open-fortellis-event-relay-webhook
- collection_type: open
  name: Fortellis Sample Application
  slug: open-fortellis-parts-store
- collection_type: open
  name: Pet Adoption
  slug: open-fortellis-pet-adoption
- collection_type: open
  name: Booking Sessions
  slug: open-fortellis-user-service
common:
- group: agent
  href: https://artifacts.apis.io/cdk-global/agentic-access/cdk-global-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cdk-global-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cdk-global/security/cdk-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cdk-global-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cdk-global/authentication/cdk-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cdk-global-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cdk-global/scopes/cdk-global-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cdk-global-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cdk-global/overview
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-add-service-session-item-workflow.yml
  title: CDK Global Add Service Session Item
  type: Arazzo
  url: arazzo/cdk-global-add-service-session-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-book-service-session-workflow.yml
  title: CDK Global Book Service Session
  type: Arazzo
  url: arazzo/cdk-global-book-service-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-cancel-appointment-workflow.yml
  title: CDK Global Cancel Service Appointment
  type: Arazzo
  url: arazzo/cdk-global-cancel-appointment-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-create-data-record-workflow.yml
  title: CDK Global Create Data Record
  type: Arazzo
  url: arazzo/cdk-global-create-data-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-inspect-available-slot-workflow.yml
  title: CDK Global Inspect Available Slot
  type: Arazzo
  url: arazzo/cdk-global-inspect-available-slot-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-parts-availability-check-workflow.yml
  title: CDK Global Parts Availability Check
  type: Arazzo
  url: arazzo/cdk-global-parts-availability-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-parts-inventory-lookup-workflow.yml
  title: CDK Global Parts Inventory Lookup
  type: Arazzo
  url: arazzo/cdk-global-parts-inventory-lookup-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-relay-appointment-event-workflow.yml
  title: CDK Global Relay Appointment Event
  type: Arazzo
  url: arazzo/cdk-global-relay-appointment-event-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-remove-service-session-item-workflow.yml
  title: CDK Global Remove Service Session Item
  type: Arazzo
  url: arazzo/cdk-global-remove-service-session-item-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-reschedule-appointment-workflow.yml
  title: CDK Global Reschedule Service Appointment
  type: Arazzo
  url: arazzo/cdk-global-reschedule-appointment-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-schedule-service-appointment-workflow.yml
  title: CDK Global Schedule Service Appointment
  type: Arazzo
  url: arazzo/cdk-global-schedule-service-appointment-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-update-data-record-workflow.yml
  title: CDK Global Update Data Record
  type: Arazzo
  url: arazzo/cdk-global-update-data-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/arazzo/cdk-global-update-service-session-item-workflow.yml
  title: CDK Global Update Service Session Item
  type: Arazzo
  url: arazzo/cdk-global-update-service-session-item-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.cdkglobal.com
- group: start
  title: ''
  type: Portal
  url: https://fortellis.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fortellis.io
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.fortellis.io
- group: start
  title: ''
  type: Signup
  url: https://sso.fortellis.io
- group: other
  title: ''
  type: Marketplace
  url: https://fortellis.io/marketplace
- group: operate
  title: ''
  type: Community
  url: https://fortellis.io/community
- group: auth
  title: ''
  type: Authentication
  url: https://identity.fortellis.io/oauth2/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fortellis
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Fortellis/fortellis-cli
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/@fortellis/fortellis-cli
- group: build
  title: ''
  type: VSCodeExtension
  url: https://github.com/Fortellis/vscode-fortellis-spec-tools
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/Fortellis/api-spec-lint-action
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/Fortellis/api-spec-push-action
- group: build
  title: ''
  type: SpecLinter
  url: https://github.com/Fortellis/fortellis-spec-linter
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Fortellis/python-admin-api
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Fortellis/Admin-API-Implementation-Java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Fortellis/admin-api-implementation
- group: build
  title: ''
  type: Sample
  url: https://github.com/Fortellis/Java-Public-Webhook-Example
- group: build
  title: ''
  type: Sample
  url: https://github.com/Fortellis/AuthorizationCodeFlowInDotNet
- group: build
  title: ''
  type: Sample
  url: https://github.com/Fortellis/ImplicitFlowInDotNet
- group: build
  title: ''
  type: Sample
  url: https://github.com/Fortellis/ClientCredentialsFlowIn.Net
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cdk-global
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cdkglobal
- group: commercial
  href: https://artifacts.apis.io/cdk-global/plans/cdk-global-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cdk-global-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cdk-global/rate-limits/cdk-global-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cdk-global-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cdk-global/finops/cdk-global-finops.yml
  title: ''
  type: FinOps
  url: finops/cdk-global-finops.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/vocabulary/cdk-global-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cdk-global-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cdk-global/json-ld/cdk-global-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cdk-global-context.jsonld
- group: design
  href: https://artifacts.apis.io/cdk-global/rules/fortellis-rules.yml
  title: ''
  type: SpectralRules
  url: rules/fortellis-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://fortellis.io/insights
created: '2026-05-22'
description: CDK Global is the dominant U.S. dealer management system (DMS) provider, serving roughly 15,000 automotive dealerships with software covering sales, F&I, fixed operations, parts, CRM, and digital retail. CDK was spun out of ADP in 2014 and acquired by Brookfield Business Partners in July 2022 for $8.3B (taken private). The company operates the Fortellis platform — a developer marketplace and integration hub with 135+ published APIs, 425+ marketplace apps, 82,000+ dealer integrations, and 6.7B+ API transactions per year — exposing CDK DMS data to ISVs, OEMs, and third-party automotive systems. CDK suffered a major BlackSuit ransomware attack on June 19, 2024, paying ~$25M in bitcoin to restore service over roughly two weeks; the outage caused an estimated $605M in dealer losses and triggered numerous lawsuits.
examples:
- key_count: 2
  name: Fortellis Create Appointment Example
  slug: fortellis-create-appointment-example
- key_count: 2
  name: Fortellis Create Booking Session Example
  slug: fortellis-create-booking-session-example
- key_count: 3
  name: Fortellis Event Relay Webhook Delivery Example
  slug: fortellis-event-relay-webhook-delivery-example
- key_count: 2
  name: Fortellis Get Part Info Example
  slug: fortellis-get-part-info-example
- key_count: 2
  name: Fortellis Query Appointments Example
  slug: fortellis-query-appointments-example
finops:
- has_sources: true
  method: generated
  name: CDK Global Finops
  primary_unit: ''
  service_category: Dealer Management Software / Automotive API Platform
  slug: cdk-global-finops
  template: false
image: https://avatars.githubusercontent.com/u/46600511
json_schemas:
- name: Fortellis Booking Session
  property_count: 7
  slug: fortellis-booking-session
- name: Fortellis Event
  property_count: 6
  slug: fortellis-event
- name: Fortellis Marketplace App
  property_count: 8
  slug: fortellis-marketplace-app
- name: Fortellis Part
  property_count: 8
  slug: fortellis-part
- name: Fortellis Service Appointment
  property_count: 10
  slug: fortellis-service-appointment
json_structures:
- name: Fortellis Event Structure
  property_count: 0
  slug: fortellis-event-structure
- name: Fortellis Service Appointment Structure
  property_count: 0
  slug: fortellis-service-appointment-structure
jsonld:
- class_count: 0
  name: Cdk Global Context
  property_count: 9
  slug: cdk-global-context
layout: provider
modified: '2026-05-23'
name: CDK Global
nav: Providers
network: true
overview: 'CDK Global publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Fortellis Event Relay Data Plane Proxy (AsyncAPI), Fortellis AsyncAPI Hello World Reference, Adopt API, and 10 more. Tagged areas include Automotive, Dealer Management, DMS, Auto Retail, and F&I.


  The CDK Global catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  CDK Global''s developer surface includes authentication, developer portal, documentation, API reference, signup flow, CLI, engineering blog, and 42 more developer resources.'
plans:
- name: CDK Global Plans Pricing
  plan_count: 6
  slug: cdk-global-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: CDK Global Rate Limits
  slug: cdk-global-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: CDK Global — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 3
  slug: cdk-global-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CDK Global — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cdk-global-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CDK Global — fortellis rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 3
    info: 0
    warn: 5
  slug: fortellis-rules
scopes:
- name: CDK Global Scopes
  scope_count: 3
  slug: cdk-global-scopes
  summary_line: 3 scopes · implicit
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.12
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 66.4
    developer_ergonomics: 43.0
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cdk-global/cdk-global-2026-06-20T174106.png
security:
- kind: authentication
  name: CDK Global Authentication
  slug: cdk-global-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CDK Global Domain Security
  slug: cdk-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cdk-global
tags:
- Automotive
- Dealer Management
- DMS
- Auto Retail
- F&I
- Fixed Operations
- Parts
- CRM
- Digital Retail
- Marketplace
- Developer Platform
- Event
- Webhook
- AsyncAPI
website: https://www.cdkglobal.com
---
