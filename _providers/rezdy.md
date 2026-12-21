---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Rezdy Agentic Access
  operation_count: 29
  slug: rezdy-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 4
apis:
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Availability API from Rezdy — 2 operation(s) for availability.
  name: Rezdy Availability API
  slug: rezdy-availability-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Bookings API from Rezdy — 3 operation(s) for bookings.
  name: Rezdy Bookings API
  slug: rezdy-bookings-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Categories API from Rezdy — 2 operation(s) for categories.
  name: Rezdy Categories API
  slug: rezdy-categories-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Companies API from Rezdy — 1 operation(s) for companies.
  name: Rezdy Companies API
  slug: rezdy-companies-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Manifest API from Rezdy — 1 operation(s) for manifest.
  name: Rezdy Manifest API
  slug: rezdy-manifest-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Products API from Rezdy — 5 operation(s) for products.
  name: Rezdy Products API
  slug: rezdy-products-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Resources API from Rezdy — 4 operation(s) for resources.
  name: Rezdy Resources API
  slug: rezdy-resources-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Vouchers API from Rezdy — 1 operation(s) for vouchers.
  name: Rezdy Vouchers API
  slug: rezdy-vouchers-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Rezdy API for suppliers (tour, activity and attraction operators) - manage products, sessions and availability, rates, bookings and customers, and run day-of-tour operations including manifest che
  name: Rezdy Supplier API
  slug: rezdy-supplier-api
- baseURL: https://api.rezdy.com
  baseurl_source: declared
  description: The Rezdy API for agents and resellers - search marketplace products, check availability, quote and create bookings, and manage customers, categories, rates and vouchers on behalf of the suppliers the
  name: Rezdy Agent API
  slug: rezdy-agent-api
- baseURL: https://rc-stub.rezdy.com
  baseurl_source: declared
  description: RezdyConnect is the contract a supplier's own reservation system implements so Rezdy can read its products and availability and push reservations and cancellations into it in real time; Rezdy calls th
  name: RezdyConnect
  slug: rezdyconnect
- baseURL: https://YourConfiguredWebhookEndpoint.com
  baseurl_source: declared
  description: Webhook notifications Rezdy sends to an endpoint the operator configures in the Rezdy UI when bookings and other records are created, updated or cancelled.
  name: Rezdy Webhooks
  slug: rezdy-webhooks
artifact_total: 48
asyncapis:
- description: ''
  name: Rezdy Webhooks
  slug: rezdy-webhooks
common:
- group: design
  href: https://artifacts.apis.io/rezdy/errors/rezdy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rezdy-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/rezdy/agentic-access/rezdy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rezdy-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rezdy/finops/rezdy-finops.yml
  title: ''
  type: FinOps
  url: finops/rezdy-finops.yml
- group: agent
  href: https://artifacts.apis.io/rezdy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/rezdy/integrations/rezdy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rezdy-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/rezdy/well-known/rezdy-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rezdy-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/rezdy/plans/rezdy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rezdy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rezdy/rules/rezdy-rules.yml
  title: ''
  type: Spectral
  url: rules/rezdy-rules.yml
- group: design
  href: https://artifacts.apis.io/rezdy/json-ld/rezdy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rezdy-context.jsonld
- group: design
  href: https://artifacts.apis.io/rezdy/vocabulary/rezdy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rezdy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rezdy/asyncapi/rezdy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rezdy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rezdy/data-model/rezdy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rezdy-data-model.yml
- group: design
  href: https://artifacts.apis.io/rezdy/conformance/rezdy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rezdy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rezdy/llms/rezdy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rezdy-llms.txt
- group: agent
  href: https://artifacts.apis.io/rezdy/well-known/rezdy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rezdy-well-known.yml
- group: other
  href: https://artifacts.apis.io/rezdy/hosts/rezdy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rezdy-hosts.yml
- group: other
  href: https://artifacts.apis.io/rezdy/vendors/rezdy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rezdy-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rezdy.com/
- group: auth
  title: ''
  type: Security
  url: https://rezdy.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://rezdy.com/category/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rezdy
- group: auth
  href: https://artifacts.apis.io/rezdy/security/rezdy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rezdy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rezdy/security/rezdy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezdy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rezdy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rezdy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.rezdy.com/rezdyapi/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rezdy.com/rezdyapi/index-agent.html
- group: start
  title: ''
  type: GettingStarted
  url: https://rezdy.com/book-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://support.rezdy.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://rezdy.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://rezdy.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.rezdy.com/join
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rezdy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezdy.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/rezdy/terms/rezdy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rezdy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rezdy/privacy/rezdy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rezdy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rezdy/eligibility/rezdy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rezdy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rezdy/ai-preferences/rezdy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rezdy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rezdy/data-license/rezdy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rezdy-data-license.yml
created: '2026-10-12'
description: Rezdy provides a comprehensive online booking system for tour and experience providers, offering a full-featured platform that includes automated communications, live availability, reporting and analytics, channel management, and integration tools. Their API enables developers to embed booking functionality, manage inventory, process payments, and access a large distribution network, supporting businesses of all sizes in the travel and tourism industry.
finops:
- has_sources: true
  method: derived
  name: Rezdy Finops
  primary_unit: subscription
  service_category: ''
  slug: rezdy-finops
  template: false
image: https://rezdy.com/wp-content/uploads/2017/09/rezdy-og-image.png
json_schemas:
- name: AvailabilityUpdateRequest
  property_count: 6
  slug: rezdy-availability-update-request
- name: Booking create
  property_count: 26
  slug: rezdy-booking-create
- name: BookingRequest
  property_count: 38
  slug: rezdy-booking-request
- name: Booking
  property_count: 38
  slug: rezdy-booking
- name: Booking update
  property_count: 11
  slug: rezdy-booking-update
- name: CancellationRequest
  property_count: 38
  slug: rezdy-cancellation-request
- name: Customer
  property_count: 24
  slug: rezdy-customer
- name: GetCompaniesCompanyaliasResponse
  property_count: 1
  slug: rezdy-get-companies-companyalias-response
- name: GetResourcesResourceidSessionsResponse
  property_count: 1
  slug: rezdy-get-resources-resourceid-sessions-response
- name: GetResourcesResponse
  property_count: 1
  slug: rezdy-get-resources-response
- name: GetResourcesSessionResponse
  property_count: 1
  slug: rezdy-get-resources-session-response
- name: GetVouchersResponse
  property_count: 1
  slug: rezdy-get-vouchers-response
- name: PostBookingsRequest
  property_count: 3
  slug: rezdy-post-bookings-request
- name: PostProductsProductcodeImagesRequest
  property_count: 1
  slug: rezdy-post-products-productcode-images-request
- name: PostProductsProductcodeRequest
  property_count: 3
  slug: rezdy-post-products-productcode-request
- name: ProductCreateRequest
  property_count: 27
  slug: rezdy-product-create-request
- name: Product
  property_count: 50
  slug: rezdy-product
- name: ProductUpdateRequest
  property_count: 14
  slug: rezdy-product-update-request
- name: PutBookingsOrdernumberRequest
  property_count: 3
  slug: rezdy-put-bookings-ordernumber-request
- name: PutBookingsRequest
  property_count: 5
  slug: rezdy-put-bookings-request
- name: PutProductsProductcodeRequest
  property_count: 3
  slug: rezdy-put-products-productcode-request
- name: RealTimeAvailabilityUpdateRequest
  property_count: 7
  slug: rezdy-real-time-availability-update-request
- name: RealTimeProductUpdateRequest
  property_count: 3
  slug: rezdy-real-time-product-update-request
- name: ReservationRequest
  property_count: 38
  slug: rezdy-reservation-request
- name: SessionCreateRequest
  property_count: 8
  slug: rezdy-session-create-request
jsonld:
- class_count: 13
  name: Rezdy Context
  property_count: 16
  slug: rezdy-context
layout: provider
modified: '2026-12-03'
name: Rezdy
nav: Providers
network: true
overview: 'Rezdy publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Availability API, Bookings API, Categories API, and 9 more. Tagged areas include Company, Travel, Booking, Software-as-a-Service, and Tourism.


  The Rezdy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rezdy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Rezdy Plans Pricing
  plan_count: 3
  slug: rezdy-plans-pricing
- name: Rezdy Price Estimates
  plan_count: 0
  slug: rezdy-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Rezdy API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 7
  slug: rezdy-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.94
  coverage:
    artifact_dirs: 35
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 43.7
    developer_ergonomics: 36.6
    discoverability: 80.4
    operational_transparency: 35.7
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 92.3
      derived: 9
      marker_coverage: 69.2
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/rezdy/rezdy-2026-11-03T142248.png
security:
- kind: domain-security
  name: Rezdy Domain Security
  slug: rezdy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rezdy Vulnerability Disclosure
  slug: rezdy-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: rezdy-create-product
  slug: rezdy-create-product
- name: rezdy-run-tour-day-operations
  slug: rezdy-run-tour-day-operations
slug: rezdy
tags:
- Company
- Travel
- Booking
- Software-as-a-Service
- Tourism
website: https://rezdy.com/
---
