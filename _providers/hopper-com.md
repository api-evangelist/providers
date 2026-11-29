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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
  score: 29.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Hopper Agentic Access
  operation_count: 23
  slug: hopper-com-agentic-access
  summary_line: 23 operations · 18 acting
api_count: 1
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
artifact_total: 22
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
- group: other
  href: https://artifacts.apis.io/hopper-com/capabilities/hopper-com-capability-edges.yml
  title: ''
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
created: '2026-05-25'
description: Hopper is a Boston- and Montreal-based travel booking platform and B2B travel fintech provider serving more than 120 million travelers globally. Its consumer app aggregates flights, hotels, rental cars, and homes alongside proprietary price prediction and a family of "for any reason" fintech ancillaries — Price Freeze, Cancel For Any Reason (CFAR), Change For Any Reason, Leave For Any Reason, and Disruption Guarantee. Through its B2B division, Hopper Technology Solutions (HTS), the company licenses those same fintech ancillaries, agentic AI customer service (HTS Assist), white-label travel agency products (HTS Stays, HTS Cars, HTS Packages), and travel loyalty portals to airlines, banks, and travel providers. HTS exposes a documented OAuth2-secured REST API — the HTS Airline API v1.1 — for embedding CFAR and Disruption Guarantee contracts in airline booking flows, with OpenAPI-generated SDKs for Java, .NET, Angular, and iOS, plus a JavaScript SDK for hotel price-freeze integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hopper-com.png
layout: provider
modified: '2026-05-25'
name: Hopper
nav: Providers
network: true
overview: 'Hopper publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Analytics API, Authentication API, and Cancel For Any Reason (CFAR) API. Tagged areas include Travel, Travel Fintech, Price Prediction, Cancel For Any Reason, and Disruption Guarantee.


  The Hopper catalog on APIs.io includes 1 Spectral governance ruleset.


  Hopper''s developer surface includes authentication, GitHub presence, engineering blog, and 18 more developer resources.'
random_paper: 4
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
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 30.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 55.5
    developer_ergonomics: 40.5
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/hopper-com/hopper-com-2026-06-20T182832.png
security:
- kind: authentication
  name: Hopper Authentication
  slug: hopper-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Hopper Domain Security
  slug: hopper-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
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
