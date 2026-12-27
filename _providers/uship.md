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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: 'The core uShip marketplace API — a RESTful, hypermedia-driven JSON API over the shipment lifecycle: searching active listings, creating and retrieving listings by commodity category, bids and bid acce'
  name: uShip API v2
  slug: uship-api-v2
- description: Bookable, algorithmically priced rates published by service providers in response to shipping-customer rate requests, as an alternative to the auction/bidding flow. Covers the shipping-customer side (
  name: uShip Published Rates API
  slug: uship-published-rates-api
- description: LTL Connect is uShip's marketplace-connected less-than-truckload product, quoting and booking LTL freight against uShip's carrier network. Documented on the uShip developer portal with a dedicated imp
  name: uShip LTL Connect API
  slug: uship-ltl-connect-api
- description: LTL Direct exposes uShip's directly contracted LTL carrier rates for shipper integrations, as the counterpart to LTL Connect. Documented on the uShip developer portal with its own guide and API refere
  name: uShip LTL Direct API
  slug: uship-ltl-direct-api
- description: 'The vehicle-transport slice of the uShip API — listing creation, published rates, and booking for cars and light trucks, including year/make/model and body-type lookups used by dealers, auctions, and '
  name: uShip Cars and Light Trucks API
  slug: uship-cars-and-light-trucks-api
- description: The furniture and household-goods slice of the uShip API, used by furniture retailers and eCommerce sellers to quote, book, and track first-to-final-mile big-and-bulky home delivery through uShip's ca
  name: uShip Furniture and Home Delivery API
  slug: uship-furniture-and-home-delivery-api
- description: User-management endpoints for integration partners — provisioning and managing the uShip user accounts an integrator creates and acts on behalf of within the marketplace.
  name: uShip Integrator Users API
  slug: uship-integrator-users-api
- description: Shipment tracking and transit-status history for booked listings — retrieve the recorded location history and most recent reported location, with punctuality measured against the bid's latest pickup a
  name: uShip Tracking API
  slug: uship-tracking-api
artifact_total: 11
asyncapis:
- description: ''
  name: Uship Notifications Webhooks
  slug: uship-notifications-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/uship/security/uship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uship-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uship.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.uship.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uship.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.uship.com/resources
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.uship.com/about-our-apis/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.uship.com/register/
- group: start
  title: ''
  type: Login
  url: https://www.uship.com/signin.aspx
- group: operate
  title: ''
  type: Support
  url: https://help.uship.com/
- group: company
  title: ''
  type: Blog
  url: https://www.uship.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uShip
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.uship.com/hc/articles/360008771433-user-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.uship.com/hc/articles/360009056894-privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uship.com/cost-to-ship/
- group: operate
  title: ''
  type: StatusPage
  url: https://uship.statuspage.io/
- group: agent
  href: https://artifacts.apis.io/uship/llms/uship-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uship-llms.txt
- group: auth
  href: https://artifacts.apis.io/uship/authentication/uship-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uship-authentication.yml
- group: design
  href: https://artifacts.apis.io/uship/conventions/uship-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uship-conventions.yml
- group: design
  href: https://artifacts.apis.io/uship/errors/uship-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uship-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uship/lifecycle/uship-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uship-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uship/conformance/uship-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uship-conformance.yml
- group: design
  href: https://artifacts.apis.io/uship/data-model/uship-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uship-data-model.yml
- group: build
  href: https://artifacts.apis.io/uship/packages/uship-packages.yml
  title: ''
  type: Packages
  url: packages/uship-packages.yml
- group: design
  href: https://artifacts.apis.io/uship/asyncapi/uship-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uship-notifications-webhooks.yml
- group: start
  href: https://artifacts.apis.io/uship/sandbox/uship-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uship-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/uship/terms/uship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uship/privacy/uship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uship/eligibility/uship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uship-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uship/ai-preferences/uship-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uship-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uship/data-license/uship-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uship-data-license.yml
created: '2026-08-02'
description: uShip is an online shipping marketplace, founded in 2004 and headquartered in Austin, Texas, that connects individuals and businesses with a network of professional transport service providers to move large, heavy, and oversized freight — cars and light trucks, motorcycles and powersports, boats, furniture and household goods, heavy equipment, livestock, and LTL freight. Shippers list a shipment for free and carriers compete with bids or bookable published rates, giving shippers pricing transparency and choice. uShip exposes the marketplace to partners, affiliates, brokers, carriers, and eCommerce platforms through the uShip API (v2), a RESTful, hypermedia-driven JSON API secured with OAuth 2.0 covering shipment search, listing creation by commodity category, bidding, published/LTL rate requests and rate acceptance, booking, tracking and transit statuses, lookups, and integrator user management. API access is partner-gated — the developer portal at developer.uship.com is invitation-only
  and access is granted by the uShip API team.
image: https://www.uship.com/apple-touch-icon.png
layout: provider
modified: '2026-08-02'
name: uShip
nav: Providers
network: true
overview: 'uShip is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Logistics, Freight, Marketplace, and Transportation.


  The uShip catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  uShip''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, pricing, and 23 more developer resources.'
random_paper: 33
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 40.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 78.6
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.0
  provenance:
    conformance: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uship/uship-2026-08-17T082657.png
security:
- kind: authentication
  name: uShip Authentication
  slug: uship-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: uShip Domain Security
  slug: uship-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: uship
tags:
- Shipping
- Logistics
- Freight
- Marketplace
- Transportation
- Auto Transport
- Ltl Freight
- Last Mile Delivery
- Shipment Tracking
- E-Commerce
- Supply Chain
- Rate Quotes
website: https://www.uship.com/
---
