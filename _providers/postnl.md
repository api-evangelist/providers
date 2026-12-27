---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: PostNL Agentic Access
  operation_count: 34
  slug: postnl-agentic-access
  summary_line: 34 operations · 9 acting
api_count: 21
apis:
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: 'The future-proof (v4) PostNL Shipment API: create barcodes, labels, label-and-confirm shipments, confirm shipments, generate return shipments, and look up delivery timeframes and pickup locations unde'
  name: PostNL Shipment API v4
  slug: shipment-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Generate a unique barcode to use on a shipping label (v1_1).
  name: PostNL Barcode API
  slug: barcode-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Confirm (pre-announce) shipments to PostNL (v2).
  name: PostNL Confirming API
  slug: confirming-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Generate shipping labels for parcels, optionally confirming them in the same call (v2_2).
  name: PostNL Labelling API
  slug: labelling-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Retrieve shipment status by barcode or reference, signatures, and updated shipments per customer number (v2).
  name: PostNL Shipping Status API
  slug: shippingstatus-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Return the delivery and pickup options to show in a webshop checkout (v1).
  name: PostNL Checkout API
  slug: checkout-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Check a Dutch postal code and house number and return the address (v1).
  name: PostNL Checkout Postalcode Check API
  slug: postalcode-check-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Calculate delivery and shipping dates (v2_2).
  name: PostNL Deliverydate API
  slug: deliverydate-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Find PostNL pickup locations near an address or coordinates, within an area, or by location code (v2_1).
  name: PostNL Locations API
  slug: locations-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: Retrieve available delivery timeframes for an address (v2_1).
  name: PostNL Timeframes API
  slug: timeframes-api
- baseURL: https://api.postnl.nl
  baseurl_source: declared
  description: The Consigments API from PostNL — 4 operation(s) for consigments.
  name: PostNL Consigments API
  slug: postnl-consigments-api
- baseURL: https://api.postnl.nl/
  baseurl_source: declared
  description: The Address API from PostNL — 4 operation(s) for address.
  name: PostNL Address API
  slug: postnl-address-api
artifact_total: 64
collections:
- collection_type: open
  name: Barcode API
  slug: open-postnl-barcode-v1_1
- collection_type: open
  name: PostNL Barcode API
  slug: open-postnl-barcode-v4
- collection_type: open
  name: PostCIF-CheckoutService
  slug: open-postnl-checkout-v1
- collection_type: open
  name: PostNL Confirming API
  slug: open-postnl-confirm-v4
- collection_type: open
  name: PostCIF-Confirming
  slug: open-postnl-confirming-v2
- collection_type: open
  name: Deliverydate API
  slug: open-postnl-deliverydate-v2_2
- collection_type: open
  name: Labelling API
  slug: open-postnl-labelling-v2_2
- collection_type: open
  name: PostNL Labelling API
  slug: open-postnl-labelling-v4
- collection_type: open
  name: Locations API
  slug: open-postnl-locations-v2_1
- collection_type: open
  name: Locations API
  slug: open-postnl-locations-v4
- collection_type: open
  name: Checkout Postalcode Check API
  slug: open-postnl-postalcodecheck-v1
- collection_type: open
  name: PostNL Return API
  slug: open-postnl-return-v4
- collection_type: open
  name: PostNL Shipment API
  slug: open-postnl-shipment-v4
- collection_type: open
  name: ShippingStatus API
  slug: open-postnl-shippingstatus-v2
- collection_type: open
  name: Timeframe API
  slug: open-postnl-timeframe-v2_1
- collection_type: open
  name: Timeframe API
  slug: open-postnl-timeframe-v4
common:
- group: other
  href: https://artifacts.apis.io/postnl/capabilities/postnl-capability-edges.yml
  title: PostNL Business Capability Map
  type: CapabilityMap
  url: capabilities/postnl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/postnl/agentic-access/postnl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postnl-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/postnl/rate-limits/postnl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postnl-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/postnl/rules/postnl-rules.yml
  title: ''
  type: Spectral
  url: rules/postnl-rules.yml
- group: design
  href: https://artifacts.apis.io/postnl/json-ld/postnl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postnl-context.jsonld
- group: design
  href: https://artifacts.apis.io/postnl/vocabulary/postnl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postnl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/postnl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/postnl/data-model/postnl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postnl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postnl/changelog/postnl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postnl-changelog.yml
- group: design
  href: https://artifacts.apis.io/postnl/conventions/postnl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postnl-conventions.yml
- group: start
  href: https://artifacts.apis.io/postnl/sandbox/postnl-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/postnl-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.postnl.nl/operational-status/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://api-status.postnl.nl/
- group: design
  href: https://artifacts.apis.io/postnl/lifecycle/postnl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postnl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/postnl/errors/postnl-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/postnl-error-codes.yml
- group: design
  href: https://artifacts.apis.io/postnl/errors/postnl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postnl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postnl/conformance/postnl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postnl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postnl/well-known/postnl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postnl-well-known.yml
- group: other
  href: https://artifacts.apis.io/postnl/hosts/postnl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postnl-hosts.yml
- group: build
  href: https://artifacts.apis.io/postnl/integrations/postnl-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/postnl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postnl/vendors/postnl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postnl-vendors.yml
- group: build
  href: https://artifacts.apis.io/postnl/packages/postnl-packages.yml
  title: ''
  type: SDKs
  url: packages/postnl-packages.yml
- group: build
  href: https://artifacts.apis.io/postnl/packages/postnl-packages.yml
  title: ''
  type: Packages
  url: packages/postnl-packages.yml
- group: auth
  href: https://artifacts.apis.io/postnl/authentication/postnl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postnl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postnl/security/postnl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postnl-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.postnl.nl/
- group: company
  title: ''
  type: Website
  url: https://www.postnl.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.postnl.nl/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.postnl.nl/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.postnl.nl/integration-with-postnl/api-overview/future-proof-api-s/
- group: operate
  title: ''
  type: Support
  url: https://developer.postnl.nl/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postnl
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/lively-resonance-649564/postnl-developer-portal-parcels/overview
- group: start
  title: ''
  type: Login
  url: https://mijn.postnl.nl/
- group: start
  title: ''
  type: SignUp
  url: https://developer.postnl.nl/integration-with-postnl/request-api-key/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.postnl.nl/operational-status/changelog/
- group: start
  title: ''
  type: Sandbox
  url: https://developer.postnl.nl/tools/sandbox/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postnl.nl/en/terms-and-conditions/business/
- group: company
  title: ''
  type: Newsletter
  url: https://developer.postnl.nl/newsletter/
created: '2026-11-12'
description: 'PostNL is the Dutch postal and parcel delivery company. Its developer portal (developer.postnl.nl) publishes REST APIs for e-commerce shipping: barcodes, labels, shipment confirmation and returns (the stable v2 APIs and the phased-in future-proof v4 Shipment API), shipping status / track and trace, checkout delivery options, delivery dates, timeframes and pickup locations, postal code checks, Dutch, Benelux and international address validation, address insight and company check data services. Access requires a PostNL business account; keys are issued per integration in Mijn PostNL Zakelijk, with a separate sandbox at api-sandbox.postnl.nl.'
image: https://cdn.postnl.nl/images/icons/svg/logo-postnl-outline.svg
json_schemas:
- name: adresinbeeldRequest
  property_count: 0
  slug: postnl-adresinbeeld-request
- name: adresinbeeldResponse
  property_count: 0
  slug: postnl-adresinbeeld-response
- name: barcodeResponse
  property_count: 1
  slug: postnl-barcode-response
- name: checkoutRequest
  property_count: 8
  slug: postnl-checkout-request
- name: checkoutResponse
  property_count: 3
  slug: postnl-checkout-response
- name: CompanyCheckResponse
  property_count: 4
  slug: postnl-company-check-response
- name: ConfirmShipmentRequest
  property_count: 10
  slug: postnl-confirm-shipment-request
- name: confirmingRequest
  property_count: 3
  slug: postnl-confirming-request
- name: confirmingResponse
  property_count: 1
  slug: postnl-confirming-response
- name: CreateBarcodesRequest
  property_count: 5
  slug: postnl-create-barcodes-request
- name: deliverydateDeliveryResponse
  property_count: 3
  slug: postnl-deliverydate-delivery-response
- name: deliverydateShippingResponse
  property_count: 1
  slug: postnl-deliverydate-shipping-response
- name: labellingRequest
  property_count: 4
  slug: postnl-labelling-request
- name: labellingResponse
  property_count: 2
  slug: postnl-labelling-response
- name: locationResponseSingle
  property_count: 1
  slug: postnl-location-response-single
- name: locationsResponseMultiple
  property_count: 1
  slug: postnl-locations-response-multiple
- name: PickupNearAddressRequest
  property_count: 6
  slug: postnl-pickup-near-address-request
- name: PickupNearCoordinatesRequest
  property_count: 7
  slug: postnl-pickup-near-coordinates-request
- name: postalcodeCheckResponse
  property_count: 0
  slug: postnl-postalcode-check-response
- name: ServicesDeliveryDateRequest
  property_count: 7
  slug: postnl-services-delivery-date-request
- name: ShipmentRequest
  property_count: 11
  slug: postnl-shipment-request
- name: shippingstatusResponse
  property_count: 3
  slug: postnl-shippingstatus-response
- name: shippingstatusResponseSignature
  property_count: 2
  slug: postnl-shippingstatus-response-signature
- name: shippingstatusResponseUpdatedShipments
  property_count: 0
  slug: postnl-shippingstatus-response-updated-shipments
- name: timeframeResponse
  property_count: 2
  slug: postnl-timeframe-response
jsonld:
- class_count: 120
  name: Postnl Context
  property_count: 255
  slug: postnl-context
layout: provider
modified: '2026-11-12'
name: PostNL
nav: Providers
network: true
overview: 'PostNL publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Shipment API v4, Barcode API, Confirming API, and 9 more. Tagged areas include Company, Shipping, Logistics, Postal, and Netherlands.


  The PostNL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostNL''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: PostNL Plans Pricing
  plan_count: 0
  slug: postnl-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: PostNL Rate Limits
  slug: postnl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PostNL API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 7
    warn: 12
  slug: postnl-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.63
  coverage:
    artifact_dirs: 31
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PostNL Authentication
  slug: postnl-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PostNL Domain Security
  slug: postnl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: postnl-checkout-delivery-options
  slug: postnl-checkout-delivery-options
  url: https://artifacts.apis.io/postnl/skills/postnl-checkout-delivery-options.md
- name: postnl-create-and-confirm-shipment
  slug: postnl-create-and-confirm-shipment
  url: https://artifacts.apis.io/postnl/skills/postnl-create-and-confirm-shipment.md
- name: postnl-find-pickup-location
  slug: postnl-find-pickup-location
  url: https://artifacts.apis.io/postnl/skills/postnl-find-pickup-location.md
- name: postnl-track-parcel
  slug: postnl-track-parcel
  url: https://artifacts.apis.io/postnl/skills/postnl-track-parcel.md
slug: postnl
tags:
- Company
- Shipping
- Logistics
- Postal
- Netherlands
- Parcel
- Address Validation
- E-Commerce
website: https://www.postnl.nl/
---
