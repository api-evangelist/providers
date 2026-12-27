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
  - security
  - sandbox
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
    error_semantics: false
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
    pagination_ratio: na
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Duffel Agentic Access
  operation_count: 39
  slug: duffel-agentic-access
  summary_line: 39 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: The Ancillaries API from Duffel — 2 operation(s) for ancillaries.
  name: Duffel Ancillaries API
  slug: duffel-ancillaries-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Search for flights by creating offer requests.
  name: Duffel Offer Requests API
  slug: duffel-offer-requests-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Flight offers returned for an offer request.
  name: Duffel Offers API
  slug: duffel-offers-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Cancel an existing order and preview refunds.
  name: Duffel Order Cancellations API
  slug: duffel-order-cancellations-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Modify an existing order.
  name: Duffel Order Changes API
  slug: duffel-order-changes-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Create and manage flight orders (bookings).
  name: Duffel Orders API
  slug: duffel-orders-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Pay for held orders.
  name: Duffel Payments API
  slug: duffel-payments-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Seat maps for an offer.
  name: Duffel Seat Maps API
  slug: duffel-seat-maps-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Accommodation search and booking.
  name: Duffel Stays API
  slug: duffel-stays-api
- baseURL: https://api.duffel.com
  baseurl_source: declared
  description: Register endpoints to receive event notifications.
  name: Duffel Webhooks API
  slug: duffel-webhooks-api
artifact_total: 41
asyncapis:
- description: ''
  name: Duffel Webhooks
  slug: duffel-webhooks
collections:
- collection_type: open
  name: Duffel Ancillaries API
  slug: open-duffel-ancillaries-api
- collection_type: open
  name: Duffel Ancillaries Offer Requests API
  slug: open-duffel-offer-requests-api
- collection_type: open
  name: Duffel Ancillaries Offers API
  slug: open-duffel-offers-api
- collection_type: open
  name: Duffel Ancillaries Order Cancellations API
  slug: open-duffel-order-cancellations-api
- collection_type: open
  name: Duffel Ancillaries Order Changes API
  slug: open-duffel-order-changes-api
- collection_type: open
  name: Duffel Ancillaries Orders API
  slug: open-duffel-orders-api
- collection_type: open
  name: Duffel Ancillaries Payments API
  slug: open-duffel-payments-api
- collection_type: open
  name: Duffel Ancillaries Seat Maps API
  slug: open-duffel-seat-maps-api
- collection_type: open
  name: Duffel Ancillaries Stays API
  slug: open-duffel-stays-api
- collection_type: open
  name: Duffel Ancillaries Webhooks API
  slug: open-duffel-webhooks-api
- collection_type: open
  name: Duffel API
  slug: open-duffel
common:
- group: design
  href: https://artifacts.apis.io/duffel/conventions/duffel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duffel-conventions.yml
- group: start
  href: https://artifacts.apis.io/duffel/sandbox/duffel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/duffel-sandbox.yml
- group: design
  href: https://artifacts.apis.io/duffel/rules/duffel-rules.yml
  title: ''
  type: Spectral
  url: rules/duffel-rules.yml
- group: design
  href: https://artifacts.apis.io/duffel/json-ld/duffel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duffel-context.jsonld
- group: design
  href: https://artifacts.apis.io/duffel/vocabulary/duffel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duffel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/duffel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/duffel/asyncapi/duffel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/duffel-webhooks.yml
- group: design
  href: https://artifacts.apis.io/duffel/data-model/duffel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duffel-data-model.yml
- group: design
  href: https://artifacts.apis.io/duffel/conformance/duffel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duffel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/duffel/well-known/duffel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duffel-well-known.yml
- group: other
  href: https://artifacts.apis.io/duffel/hosts/duffel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duffel-hosts.yml
- group: build
  href: https://artifacts.apis.io/duffel/integrations/duffel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/duffel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/duffel/vendors/duffel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duffel-vendors.yml
- group: build
  href: https://artifacts.apis.io/duffel/packages/duffel-packages.yml
  title: ''
  type: SDKs
  url: packages/duffel-packages.yml
- group: build
  href: https://artifacts.apis.io/duffel/packages/duffel-packages.yml
  title: ''
  type: Packages
  url: packages/duffel-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.duffel.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duffel.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.duffel.com
- group: auth
  title: ''
  type: Security
  url: https://duffel.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duffel.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://duffel.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://duffel.com/docs/guides/getting-started-with-flights
- group: other
  href: https://artifacts.apis.io/duffel/capabilities/duffel-capability-edges.yml
  title: Duffel Business Capability Map
  type: CapabilityMap
  url: capabilities/duffel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/duffel/agentic-access/duffel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duffel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/duffel/security/duffel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duffel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duffel/security/duffel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duffel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/duffel/authentication/duffel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duffel-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duffelhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duffel
- group: company
  title: ''
  type: Website
  url: https://duffel.com
- group: docs
  title: ''
  type: Documentation
  url: https://duffel.com/docs
- group: commercial
  href: https://artifacts.apis.io/duffel/plans/duffel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duffel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/duffel/rate-limits/duffel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/duffel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/duffel/finops/duffel-finops.yml
  title: ''
  type: FinOps
  url: finops/duffel-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://duffel.com/blog
coverage:
  checked: '2026-12-08'
  detail: OpenAPI files (openapi.json, openapi.yaml, /v1/openapi.json) on api.duffel.com all return 404, and the docs are HTML only.
  evidence:
  - status: 404
    url: https://api.duffel.com/openapi.json
  - status: 404
    url: https://api.duffel.com/openapi.yaml
  - status: 404
    url: https://api.duffel.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-25'
description: Duffel provides a single REST API for selling travel - flights from 300+ airlines, 2M+ hotel properties (Stays), loyalty programmes, and merchant-of-record payments. The Duffel API exposes offer requests, offers, orders, seat maps, order changes and cancellations, payments, and Stays search-to-booking, with webhooks for asynchronous events.
finops:
- has_sources: true
  method: generated
  name: Duffel Finops
  primary_unit: ''
  service_category: Travel and Booking
  slug: duffel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duffel.png
json_schemas:
- name: CreateOfferRequest
  property_count: 1
  slug: duffel-create-offer-request
- name: CreateOrder
  property_count: 1
  slug: duffel-create-order
- name: CreatePayment
  property_count: 1
  slug: duffel-create-payment
- name: CreateWebhook
  property_count: 1
  slug: duffel-create-webhook
- name: OfferRequestResponse
  property_count: 1
  slug: duffel-offer-request-response
- name: OfferResponse
  property_count: 1
  slug: duffel-offer-response
- name: OrderResponse
  property_count: 1
  slug: duffel-order-response
- name: StaysSearch
  property_count: 1
  slug: duffel-stays-search
jsonld:
- class_count: 14
  name: Duffel Context
  property_count: 20
  slug: duffel-context
layout: provider
modified: '2026-06-25'
name: Duffel
nav: Providers
network: true
overview: 'Duffel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Ancillaries API, Offer Requests API, Offers API, and 7 more. Tagged areas include Travel, Flights, Hotels, Booking, and Payments.


  The Duffel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Duffel''s developer surface includes sandbox, support, pricing, getting-started guide, authentication, documentation, engineering blog, and 28 more developer resources.'
plans:
- name: Duffel Plans Pricing
  plan_count: 3
  slug: duffel-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Duffel Rate Limits
  slug: duffel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Duffel API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: duffel-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 19.5
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.22
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 62.2
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/duffel/duffel-2026-07-25T212455.png
security:
- kind: authentication
  name: Duffel Authentication
  slug: duffel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Duffel Domain Security
  slug: duffel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Duffel Vulnerability Disclosure
  slug: duffel-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: duffel-manage-webhooks
  slug: duffel-manage-webhooks
  url: https://artifacts.apis.io/duffel/skills/duffel-manage-webhooks.md
- name: duffel-order-cancellations
  slug: duffel-order-cancellations
  url: https://artifacts.apis.io/duffel/skills/duffel-order-cancellations.md
slug: duffel
tags:
- Travel
- Flights
- Hotels
- Booking
- Payments
website: https://duffel.com
---
