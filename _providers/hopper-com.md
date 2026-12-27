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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Hopper Agentic Access
  operation_count: 23
  slug: hopper-com-agentic-access
  summary_line: 23 operations · 18 acting
api_count: 2
apis:
- baseURL: https://airlines-api.hopper.com/airline/v1.1
  baseurl_source: declared
  description: In order to measure and continuously improve HTS Ancillaries performance, specific events occurring during a customer session can be sent by the partner airlines using some dedicated endpoints.
  name: Hopper Analytics API
  slug: hopper-com-analytics-api
- baseURL: https://airlines-api.hopper.com/airline/v1.1
  baseurl_source: declared
  description: This API is authenticated with OAuth 2, Client Credentials grant.\ Clients should use their `client_id` and `client_secret` to obtain an `access_token`.\ The `access_token` should be included in every
  name: Hopper Authentication API
  slug: hopper-com-authentication-api
- baseURL: https://airlines-api.hopper.com/airline/v1.1
  baseurl_source: declared
  description: '**What is Cancel For Any Reason?** Cancel For Any Reason (CFAR) enables airlines to offer refundability as an ancillary with HTS powering the dynamic pricing and supporting the refund cost. **** **How'
  name: Hopper Cancel For Any Reason (CFAR) API
  slug: hopper-com-cancel-for-any-reason-cfar-api
- baseURL: https://airlines-api.hopper.com/airline/v1.1
  baseurl_source: declared
  description: '**What is Disruption Guarantee?** Disruption Guarantee (DG) offers a premium disruption assistance service to customers in case of flight disruption, including rebooking options on any airline or a re'
  name: Hopper Disruption Guarantee (DG) API
  slug: hopper-com-disruption-guarantee-dg-api
- baseURL: https://airlines-api.hopper.com/airline/v1.1
  baseurl_source: declared
  description: Hopper uses a unique ID to correlate API calls and events produced by a user's interaction with an airline application. The duration of the user's interactions is called a "session", and the correlati
  name: Hopper Sessions API
  slug: hopper-com-sessions-api
- description: Consumer mobile and web app for booking flights, hotels, homes, and cars. Pioneered price prediction, Price Freeze, and flexible cancellation for end travelers. No public API.
  name: Hopper Consumer App
  provenance: unpublished
  slug: consumer-app
- description: Hopper Technology Solutions lodging e-commerce platform that gives partners access to global hotel inventory with conversion-optimized UX and merchandising. Partner-gated; integration via HTS sales.
  name: HTS Stays
  slug: hts-stays
- description: Car rental e-commerce platform from HTS that partners embed for global car rental inventory and booking. Partner-gated.
  name: HTS Cars
  slug: hts-cars
- description: Bundled flight + hotel package product from HTS. Partner-gated.
  name: HTS Packages
  slug: hts-packages
- description: 'Proprietary fintech ancillaries that partners attach to their bookings — Cancel for Any Reason (airlines and hotels), Disruption Assistance for Any Reason, and HTS Seat Upgrades. Marketed as Hopper''s '
  name: HTS Fintech Ancillaries (Cancel for Any Reason, Disruption Assistance, Seat Upgrades)
  slug: hts-fintech-ancillaries
- description: Travel loyalty portals powering bank travel programs, used by partners such as Capital One Travel and RBC. Partner-gated.
  name: HTS Travel Loyalty Portals (Banks)
  slug: hts-loyalty-portals
- description: Agentic AI built specifically for airline and travel customer service, delivering end-to-end autonomous resolutions via voice and chat. Sold to airlines and travel partners; integration is sales-led.
  name: HTS Assist (Agentic AI Customer Service)
  slug: hts-assist
- description: Developer documentation and reference for Hopper's B2B APIs, including authentication and API reference pages.
  name: Hopper Developer Portal
  slug: hopper-com-developer-portal
artifact_total: 38
collections:
- collection_type: open
  name: Airline API
  slug: open-hopper-airlines
- collection_type: open
  name: Airline Analytics API
  slug: open-hopper-com-analytics-api
- collection_type: open
  name: Airline Analytics Authentication API
  slug: open-hopper-com-authentication-api
- collection_type: open
  name: Airline Analytics Cancel For Any Reason (CFAR) API
  slug: open-hopper-com-cancel-for-any-reason-cfar-api
- collection_type: open
  name: Airline Analytics Disruption Guarantee (DG) API
  slug: open-hopper-com-disruption-guarantee-dg-api
- collection_type: open
  name: Airline Analytics Sessions API
  slug: open-hopper-com-sessions-api
common:
- group: build
  href: https://artifacts.apis.io/hopper-com/packages/hopper-com-packages.yml
  title: ''
  type: Packages
  url: packages/hopper-com-packages.yml
- group: design
  href: https://artifacts.apis.io/hopper-com/rules/hopper-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hopper-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hopper-com/json-ld/hopper-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hopper-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hopper-com/vocabulary/hopper-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hopper-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hopper-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hopper-com/data-model/hopper-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hopper-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hopper-com/errors/hopper-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hopper-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hopper-com/conformance/hopper-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hopper-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hopper-com/llms/hopper-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hopper-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hopper-com/hosts/hopper-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hopper-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/hopper-com/integrations/hopper-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hopper-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hopper-com/vendors/hopper-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hopper-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hopper.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hopper.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hopper.com/legal/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://help.hopper.com/
- group: other
  href: https://artifacts.apis.io/hopper-com/capabilities/hopper-com-capability-edges.yml
  title: Hopper Business Capability Map
  type: CapabilityMap
  url: capabilities/hopper-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hopper-com/agentic-access/hopper-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hopper-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hopper-com/security/hopper-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hopper-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hopper-com/authentication/hopper-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hopper-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hopper.com
- group: other
  title: ''
  type: B2B
  url: https://hts.hopper.com
- group: other
  title: ''
  type: Product
  url: https://hts.hopper.com/cancel-for-any-reason
- group: other
  title: ''
  type: Product
  url: https://hts.hopper.com/disruption-assistance-for-any-reason
- group: other
  title: ''
  type: Product
  url: https://hts.hopper.com/hts-stays
- group: other
  title: ''
  type: Product
  url: https://hts.hopper.com/hts-cars
- group: other
  title: ''
  type: Product
  url: https://hts.hopper.com/hts-packages
- group: other
  title: ''
  type: Product
  url: https://hts.hopper.com/travel-loyalty-portals
- group: other
  title: ''
  type: Product
  url: https://hts.hopper.com/hts-assist
- group: other
  title: ''
  type: Company
  url: https://www.hopper.com/about
- group: company
  title: ''
  type: Press
  url: https://www.hopper.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.hopper.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://hts.hopper.com/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/hopper
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hopper
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hopper
- group: company
  title: ''
  type: Blog
  url: https://hts.hopper.com/newsroom
coverage:
  checked: '2026-12-10'
  detail: Developer portal renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.hopper.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: Hopper is a Boston- and Montreal-based travel booking platform and B2B travel fintech provider serving more than 120 million travelers globally. Its consumer app aggregates flights, hotels, rental cars, and homes alongside proprietary price prediction and a family of "for any reason" fintech ancillaries — Price Freeze, Cancel For Any Reason (CFAR), Change For Any Reason, Leave For Any Reason, and Disruption Guarantee. Through its B2B division, Hopper Technology Solutions (HTS), the company licenses those same fintech ancillaries, agentic AI customer service (HTS Assist), white-label travel agency products (HTS Stays, HTS Cars, HTS Packages), and travel loyalty portals to airlines, banks, and travel providers. HTS exposes a documented OAuth2-secured REST API — the HTS Airline API v1.1 — for embedding CFAR and Disruption Guarantee contracts in airline booking flows, with OpenAPI-generated SDKs for Java, .NET, Angular, and iOS, plus a JavaScript SDK for hotel price-freeze integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hopper-com.png
json_schemas:
- name: airline_session
  property_count: 1
  slug: hopper-com-airline-session
- name: cfar_contract
  property_count: 16
  slug: hopper-com-cfar-contract
- name: cfar_offer
  property_count: 20
  slug: hopper-com-cfar-offer
- name: create_airline_session_request
  property_count: 7
  slug: hopper-com-create-airline-session-request
- name: create_dg_contract_exercise_request
  property_count: 7
  slug: hopper-com-create-dg-contract-exercise-request
- name: create_dg_offer_item_response
  property_count: 23
  slug: hopper-com-create-dg-offer-item-response
- name: create_external_cfar_offer_request
  property_count: 14
  slug: hopper-com-create-external-cfar-offer-request
- name: dg_contract
  property_count: 19
  slug: hopper-com-dg-contract
- name: dg_itinerary_slice
  property_count: 3
  slug: hopper-com-dg-itinerary-slice
- name: process_dg_payment_request
  property_count: 12
  slug: hopper-com-process-dg-payment-request
- name: update_cfar_contract_request
  property_count: 18
  slug: hopper-com-update-cfar-contract-request
- name: update_dg_contract_status_request
  property_count: 17
  slug: hopper-com-update-dg-contract-status-request
jsonld:
- class_count: 101
  name: Hopper Com Context
  property_count: 164
  slug: hopper-com-context
layout: provider
modified: '2026-05-25'
name: Hopper
nav: Providers
network: true
overview: 'Hopper publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Analytics API, Authentication API, and Cancel For Any Reason (CFAR) API. Tagged areas include Travel, Travel Fintech, Price Prediction, Cancel For Any Reason, and Disruption Guarantee.


  The Hopper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hopper''s developer surface includes documentation, authentication, GitHub presence, engineering blog, and 33 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Hopper API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 11
  slug: hopper-com-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 45.8
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hopper-com/hopper-com-2026-06-20T182832.png
security:
- kind: authentication
  name: Hopper Authentication
  slug: hopper-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hopper Domain Security
  slug: hopper-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: hopper-com-create-cfar-contract
  slug: hopper-com-create-cfar-contract
  url: https://artifacts.apis.io/hopper-com/skills/hopper-com-create-cfar-contract.md
- name: hopper-com-create-dg-contract
  slug: hopper-com-create-dg-contract
  url: https://artifacts.apis.io/hopper-com/skills/hopper-com-create-dg-contract.md
slug: hopper-com
tags:
- Travel
- Travel Fintech
- Price Prediction
- Cancel For Any Reason
- Disruption Guarantee
- Price Freeze
- Airlines
- Hotels
- Car Rental
- Vacation Rentals
- Ancillary Revenue
- B2B
- Loyalty
- AI Agents
website: https://www.hopper.com
---
