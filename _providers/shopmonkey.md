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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    openapi_examples: partial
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
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Shopmonkey Agentic Access
  operation_count: 101
  slug: shopmonkey-agentic-access
  summary_line: 101 operations · 50 acting
api_count: 1
apis:
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Schedule, search, confirm, cancel, and update appointments.
  name: Shopmonkey Appointments API
  slug: shopmonkey-appointments-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Create, update, search, and manage customer records, emails, and phone numbers.
  name: Shopmonkey Customers API
  slug: shopmonkey-customers-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Manage Shopmonkey users (employees), roles, and the authenticated user's own profile.
  name: Shopmonkey Employees API
  slug: shopmonkey-employees-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Search the parts catalog, find compatible parts, and manage line-item assignments of parts/tires/labor.
  name: Shopmonkey Inventory & Parts API
  slug: shopmonkey-inventory-parts-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Shared (customer-facing) invoices/PDFs on an order, and manual payment and refund entries.
  name: Shopmonkey Invoices & Payments API
  slug: shopmonkey-invoices-payments-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Manage shop location details for a multi-location company.
  name: Shopmonkey Locations API
  slug: shopmonkey-locations-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Create, update, and look up vehicles, VIN/plate validation, year/make/model data, mileage, and tire-pressure logs.
  name: Shopmonkey Vehicles API
  slug: shopmonkey-vehicles-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Register and manage webhook subscriptions for Shopmonkey events.
  name: Shopmonkey Webhooks API
  slug: shopmonkey-webhooks-api
- baseURL: https://api.shopmonkey.cloud/v3
  baseurl_source: declared
  description: Create and manage repair orders, order line items (services, parts, labor, fees, tires, subcontracts), authorizations, files, and PDFs.
  name: Shopmonkey Work Orders API
  slug: shopmonkey-work-orders-api
artifact_total: 48
asyncapis:
- description: ''
  name: Shopmonkey Webhooks
  slug: shopmonkey-webhooks
collections:
- collection_type: open
  name: Shopmonkey Appointments API
  slug: open-shopmonkey-appointments-api
- collection_type: open
  name: Shopmonkey Appointments Customers API
  slug: open-shopmonkey-customers-api
- collection_type: open
  name: Shopmonkey Appointments Employees API
  slug: open-shopmonkey-employees-api
- collection_type: open
  name: Shopmonkey Appointments Inventory & Parts API
  slug: open-shopmonkey-inventory-parts-api
- collection_type: open
  name: Shopmonkey Appointments Invoices & Payments API
  slug: open-shopmonkey-invoices-payments-api
- collection_type: open
  name: Shopmonkey Appointments Locations API
  slug: open-shopmonkey-locations-api
- collection_type: open
  name: Shopmonkey Appointments Vehicles API
  slug: open-shopmonkey-vehicles-api
- collection_type: open
  name: Shopmonkey Appointments Webhooks API
  slug: open-shopmonkey-webhooks-api
- collection_type: open
  name: Shopmonkey Appointments Work Orders API
  slug: open-shopmonkey-work-orders-api
- collection_type: open
  name: Shopmonkey API
  slug: open-shopmonkey
common:
- group: design
  href: https://artifacts.apis.io/shopmonkey/rules/shopmonkey-rules.yml
  title: ''
  type: Spectral
  url: rules/shopmonkey-rules.yml
- group: design
  href: https://artifacts.apis.io/shopmonkey/json-ld/shopmonkey-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shopmonkey-context.jsonld
- group: design
  href: https://artifacts.apis.io/shopmonkey/vocabulary/shopmonkey-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopmonkey-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shopmonkey/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shopmonkey/asyncapi/shopmonkey-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shopmonkey-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shopmonkey/data-model/shopmonkey-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopmonkey-data-model.yml
- group: design
  href: https://artifacts.apis.io/shopmonkey/errors/shopmonkey-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopmonkey-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopmonkey/conformance/shopmonkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopmonkey-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shopmonkey/llms/shopmonkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopmonkey-llms.txt
- group: agent
  href: https://artifacts.apis.io/shopmonkey/well-known/shopmonkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopmonkey-well-known.yml
- group: other
  href: https://artifacts.apis.io/shopmonkey/hosts/shopmonkey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shopmonkey-hosts.yml
- group: build
  href: https://artifacts.apis.io/shopmonkey/integrations/shopmonkey-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shopmonkey-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shopmonkey/vendors/shopmonkey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shopmonkey-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shopmonkey.io/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.shopmonkey.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shopmonkey.io/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shopmonkey.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.shopmonkey.io/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://shopmonkey.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.shopmonkey.io/blog/
- group: other
  href: https://artifacts.apis.io/shopmonkey/capabilities/shopmonkey-capability-edges.yml
  title: Shopmonkey Business Capability Map
  type: CapabilityMap
  url: capabilities/shopmonkey-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shopmonkey/agentic-access/shopmonkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopmonkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shopmonkey/security/shopmonkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopmonkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shopmonkey/authentication/shopmonkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopmonkey-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shopmonkeyus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shopmonkey
- group: company
  title: ''
  type: Website
  url: https://www.shopmonkey.io/
- group: docs
  title: ''
  type: Documentation
  url: https://shopmonkey.dev/overview
- group: commercial
  href: https://artifacts.apis.io/shopmonkey/plans/shopmonkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopmonkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shopmonkey/rate-limits/shopmonkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopmonkey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopmonkey/finops/shopmonkey-finops.yml
  title: ''
  type: FinOps
  url: finops/shopmonkey-finops.yml
created: '2026-07-04'
description: Shopmonkey is a cloud-based shop management platform for auto repair, tire, and powersports shops, covering estimates, work orders, customer communication, parts/inventory, scheduling, invoicing, and payments. Shopmonkey publishes a documented public API at developer.shopmonkey.io / shopmonkey.dev (base https://api.shopmonkey.cloud/v3). Despite being commonly assumed to be GraphQL, the confirmed public API is REST/JSON (v3), authenticated with a Bearer API key, covering 50+ resources - Work Orders, Customers, Vehicles, Parts/Inventory, Invoices/Payments, Appointments, Employees (Users), Locations, and Webhooks. No GraphQL endpoint, schema, or query/mutation language is documented anywhere on Shopmonkey's developer site. Enterprise accounts can also run the open-source Enterprise Data Streaming (EDS) server for near-real-time change data capture into a customer-controlled destination.
finops:
- has_sources: true
  method: generated
  name: Shopmonkey Finops
  primary_unit: ''
  service_category: Vertical SaaS - Auto Repair Shop Management
  slug: shopmonkey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopmonkey.png
json_schemas:
- name: AppointmentInput
  property_count: 6
  slug: shopmonkey-appointment-input
- name: Appointment
  property_count: 9
  slug: shopmonkey-appointment
- name: CustomerInput
  property_count: 4
  slug: shopmonkey-customer-input
- name: Customer
  property_count: 5
  slug: shopmonkey-customer
- name: LocationInput
  property_count: 3
  slug: shopmonkey-location-input
- name: Location
  property_count: 4
  slug: shopmonkey-location
- name: OrderInput
  property_count: 3
  slug: shopmonkey-order-input
- name: Order
  property_count: 9
  slug: shopmonkey-order
- name: Part
  property_count: 6
  slug: shopmonkey-part
- name: PaymentInput
  property_count: 3
  slug: shopmonkey-payment-input
- name: Payment
  property_count: 5
  slug: shopmonkey-payment
- name: SignedInvoice
  property_count: 4
  slug: shopmonkey-signed-invoice
- name: UserInput
  property_count: 4
  slug: shopmonkey-user-input
- name: User
  property_count: 5
  slug: shopmonkey-user
- name: VehicleInput
  property_count: 5
  slug: shopmonkey-vehicle-input
- name: Vehicle
  property_count: 7
  slug: shopmonkey-vehicle
- name: WebhookInput
  property_count: 6
  slug: shopmonkey-webhook-input
- name: Webhook
  property_count: 10
  slug: shopmonkey-webhook
jsonld:
- class_count: 19
  name: Shopmonkey Context
  property_count: 52
  slug: shopmonkey-context
layout: provider
modified: '2026-10-06'
name: Shopmonkey
nav: Providers
network: true
overview: 'Shopmonkey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Appointments API, Customers API, Employees API, and 6 more. Tagged areas include Auto Repair, Shop Management, Field Service Management, REST, and Not GraphQL.


  The Shopmonkey catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shopmonkey''s developer surface includes support, pricing, getting-started guide, engineering blog, authentication, documentation, and 25 more developer resources.'
plans:
- name: Shopmonkey Plans Pricing
  plan_count: 4
  slug: shopmonkey-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Shopmonkey Rate Limits
  slug: shopmonkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Shopmonkey API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 4
  slug: shopmonkey-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.0
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 49.0
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shopmonkey/shopmonkey-2026-09-02T155302.png
security:
- kind: authentication
  name: Shopmonkey Authentication
  slug: shopmonkey-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shopmonkey Domain Security
  slug: shopmonkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: shopmonkey-create-customer-with-contact
  slug: shopmonkey-create-customer-with-contact
  url: https://artifacts.apis.io/shopmonkey/skills/shopmonkey-create-customer-with-contact.md
- name: shopmonkey-record-manual-payment
  slug: shopmonkey-record-manual-payment
  url: https://artifacts.apis.io/shopmonkey/skills/shopmonkey-record-manual-payment.md
slug: shopmonkey
tags:
- Auto Repair
- Shop Management
- Field Service Management
- REST
- Not GraphQL
website: https://www.shopmonkey.io/
---
