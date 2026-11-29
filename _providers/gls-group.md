---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-11-28'
api_count: 4
apis:
- description: Group-wide shipping integration web service (version 3.4.19) exposed by the GLS ShipIT backend, documented publicly as Doxygen reference pages. Resource groups cover shipment processing (POST /backend
  name: GLS ShipIT REST API
  slug: gls-shipit-rest-api
- baseURL: https://api.gls.nl/v1
  baseurl_source: declared
  description: The Authentication API from GLS Group — 1 operation(s) for authentication.
  name: GLS Group Authentication API
  phrasing_intents:
  - id: ValidateLogin
    intent: Log in to the GLS Label API
    question: How do I authenticate with the GLS Label API to print labels?
  phrasing_ops: 1
  slug: gls-group-authentication-api
- baseURL: https://api.gls.nl/v1
  baseurl_source: declared
  description: The Delivery API from GLS Group — 4 operation(s) for delivery.
  name: GLS Group Delivery API
  phrasing_intents:
  - id: CreateLabel
    intent: Create a shipping label
    question: How do I generate a shipping label for a customer order?
  - id: DeleteLabel
    intent: Delete a shipping label
    question: How do I remove a label I no longer need?
  - id: ConfirmLabel
    intent: Confirm a shipping label
    question: How do I confirm a label so it can be processed?
  - id: ConfirmMultiple
    intent: Confirm several shipping labels
    question: How do I confirm multiple labels at once?
  phrasing_ops: 4
  slug: gls-group-delivery-api
- baseURL: https://api.gls.nl/v1
  baseurl_source: declared
  description: The DeliveryOptions API from GLS Group — 1 operation(s) for deliveryoptions.
  name: GLS Group Delivery Options API
  phrasing_intents:
  - id: GetDeliveryOptions
    intent: Get delivery options for a postcode
    question: What delivery options are available for a postcode in the Netherlands?
  phrasing_ops: 1
  slug: gls-group-deliveryoptions-api
- baseURL: https://api.gls.nl/tt/V1
  baseurl_source: contract
  description: The Home API from GLS Group — 1 operation(s) for home.
  name: GLS Group Home API
  phrasing_intents:
  - id: get
    intent: Get the home page of the API
    question: What does the root of the GLS Track & Trace API return?
  phrasing_ops: 1
  slug: gls-group-home-api
- baseURL: https://api.gls.nl/v1
  baseurl_source: declared
  description: The Monitor API from GLS Group — 1 operation(s) for monitor.
  name: GLS Group Monitor API
  phrasing_intents:
  - id: HealthProbe
    intent: Check the API health probe
    question: Is the GLS Label API up and responding?
  phrasing_ops: 1
  slug: gls-group-monitor-api
- baseURL: https://api.gls.nl/tt/V1
  baseurl_source: contract
  description: The Parcel API from GLS Group — 2 operation(s) for parcel.
  name: GLS Group Parcel API
  phrasing_intents:
  - id: post-api-parcel-v1-details
    intent: Get tracking details for parcels
    question: How do I get the tracking history for a list of parcels?
  - id: post-api-parcel-v1-search
    intent: Search parcels by reference or date
    question: Can I find parcels for a customer reference number?
  phrasing_ops: 2
  slug: gls-group-parcel-api
- baseURL: https://api.gls.nl/v1
  baseurl_source: declared
  description: The ParcelShop API from GLS Group — 1 operation(s) for parcelshop.
  name: GLS Group Parcel Shop API
  phrasing_intents:
  - id: GetParcelShops
    intent: Find parcel shops near a postcode
    question: Which parcel shops are near my zip code?
  phrasing_ops: 1
  slug: gls-group-parcelshop-api
- baseURL: https://api.gls.nl/v1
  baseurl_source: declared
  description: The Pickup API from GLS Group — 2 operation(s) for pickup.
  name: GLS Group Pickup API
  phrasing_intents:
  - id: CreatePickup
    intent: Request a pickup for parcels
    question: How do I schedule a pickup for my parcels?
  - id: DeletePickup
    intent: Cancel a scheduled pickup
    question: How do I cancel a pickup I scheduled?
  phrasing_ops: 2
  slug: gls-group-pickup-api
- baseURL: https://api.gls.nl/tt/V1
  baseurl_source: contract
  description: The Pod API from GLS Group — 1 operation(s) for pod.
  name: GLS Group Pod API
  phrasing_intents:
  - id: post-api-pod-v1
    intent: Track parcels with POD
    question: Can I get proof of delivery for several parcels at once?
  phrasing_ops: 1
  slug: gls-group-pod-api
- baseURL: https://api.gls.nl/v1
  baseurl_source: declared
  description: The ShopReturn API from GLS Group — 1 operation(s) for shopreturn.
  name: GLS Group Shop Return API
  phrasing_intents:
  - id: CreateShopReturn
    intent: Create a shop return label
    question: How do I create a return label for a customer's return?
  phrasing_ops: 1
  slug: gls-group-shopreturn-api
artifact_total: 16
collections:
- collection_type: open
  name: GLS.API (Version 1.0)
  slug: open-gls-netherlands-label-api-test
- collection_type: open
  name: GLS Netherlands LabelApi - Production
  slug: open-gls-netherlands-label-api
- collection_type: open
  name: GLS T&T Api - Test
  slug: open-gls-track-and-trace-api-test
- collection_type: open
  name: GLS T&T Api - Production
  slug: open-gls-track-and-trace-api
common:
- group: other
  href: https://artifacts.apis.io/gls-group/capabilities/gls-group-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/gls-group-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://gls-group.com/
- group: start
  title: ''
  type: PortalHome
  url: https://dev-portal.gls-group.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev-portal.gls-group.net/get-started
- group: operate
  title: ''
  type: FAQ
  url: https://dev-portal.gls-group.net/faq
- group: start
  title: ''
  type: SignUp
  url: https://dev-portal.gls-group.net/accounts/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev-portal.gls-group.net/general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev-portal.gls-group.net/privacy-policy
- group: auth
  title: ''
  type: SecurityDisclosure
  url: https://gls-group.com/.well-known/security.txt
- group: start
  title: ''
  type: PortalHome
  url: https://api-portal.gls.nl/
- group: docs
  title: ''
  type: APIReference
  url: https://shipit.gls-group.eu/webservices/3_4_19/doxygen/WS-REST-API/index.html
- group: commercial
  href: https://artifacts.apis.io/gls-group/terms/gls-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gls-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gls-group/privacy/gls-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gls-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gls-group/eligibility/gls-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gls-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gls-group/ai-preferences/gls-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gls-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gls-group/data-license/gls-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gls-group-data-license.yml
created: '2026-07-30'
description: 'GLS Group (General Logistics Systems B.V.) is a European ground-based parcel and freight carrier headquartered in Amsterdam-Duivendrecht, Netherlands, and owned by International Distributions Services plc. It operates a road network of more than 120 hubs and roughly 1,600 depots across some 50 countries in Europe, the United States and Canada, moving B2B and B2C parcels up to about 32 kg plus a freight/LTL and express line, with an out-of-home ParcelShop and locker network. In the supply chain it is a last-mile and middle-mile parcel integrator: the party a shipper, e-commerce platform or shipping-API aggregator hands a consignment to for pickup, linehaul, customs clearance and delivery. Its API posture is federated and contract-bound rather than unified. The GLS Group developer portal (dev-portal.gls-group.net, run by GLS IT Services GmbH on Apigee) allows self-serve account and app registration with API keys or OAuth 2.0, but its API catalog is only visible after sign-in
  and "restricted" APIs additionally require approval by a local GLS representative. National units run their own portals — GLS Netherlands publishes an Azure API Management portal at api-portal.gls.nl whose OpenAPI 3.0.1 definitions for the Label API and the Track & Trace API are anonymously readable, but calling them still requires MyGLS credentials issued to a contracted shipper. The group-wide GLS ShipIT REST/SOAP web services are fully documented in public Doxygen reference pages, yet the base URL itself is handed out only with credentials by a customer''s primary GLS contact. No industry data standard — GS1/EPCIS, UPU, DCSA, IATA ONE Record, UN/EDIFACT or ANSI X12 — is referenced anywhere in the artifacts GLS publishes; every identifier and event vocabulary is GLS-proprietary.'
layout: provider
modified: '2026-07-30'
name: GLS Group
nav: Providers
network: true
overview: 'GLS Group publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Authentication API, Delivery API, Delivery Options API, and 8 more. Tagged areas include Logistics, Supply Chain, Netherlands, Parcel, and Shipping.


  The GLS Group catalog on APIs.io includes 1 Spectral governance ruleset.


  GLS Group''s developer surface includes getting-started guide, FAQ, signup flow, API reference, and 12 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: GLS Group API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: gls-group-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.83
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 42.0
    developer_ergonomics: 23.8
    discoverability: 58.9
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gls-group/gls-group-2026-08-07T165749.png
slug: gls-group
tags:
- Logistics
- Supply Chain
- Netherlands
- Parcel
- Shipping
- Track and Trace
- Freight
- Last Mile Delivery
- Europe
- Customs
website: https://gls-group.com/
---
