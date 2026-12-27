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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Air Canada Agentic Access
  operation_count: 10
  slug: air-canada-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 10
apis:
- description: IATA NDC 17.2 AirShopping message pair (AirShoppingRQ / AirShoppingRS). Shops one-way, round-trip and North America multicity itineraries and returns branded fare-family offers with per-passenger pric
  name: Air Canada NDC AirShopping API
  slug: air-canada-ndc-airshopping-api
- description: IATA NDC 17.2 OfferPrice message pair (OfferPriceRQ / OfferPriceRS). Returns detailed and comprehensive pricing for a selected offer, including base fare, tax breakdown, surcharges and fare rules, for
  name: Air Canada NDC OfferPrice API
  slug: air-canada-ndc-offerprice-api
- description: IATA NDC 17.2 ServiceList message pair (ServiceListRQ / ServiceListRS). Returns the optional and ancillary services purchasable against an offer or order, such as Maple Leaf Lounge access and Air Cana
  name: Air Canada NDC ServiceList API
  slug: air-canada-ndc-servicelist-api
- description: IATA NDC 17.2 SeatAvailability message pair (SeatAvailabilityRQ / SeatAvailabilityRS). Returns seat maps with advance and preferred seat pricing, either during a booking flow against an OfferID or aft
  name: Air Canada NDC SeatAvailability API
  slug: air-canada-ndc-seatavailability-api
- description: IATA NDC 17.2 OrderCreate message pair (OrderCreateRQ / OrderViewRS). Creates an actual reservation and returns an airline-assigned OrderID plus an Air Canada record locator and associated reservation
  name: Air Canada NDC OrderCreate API
  slug: air-canada-ndc-ordercreate-api
- description: IATA NDC 17.2 OrderRetrieve message pair (OrderRetrieveRQ / OrderViewRS). Retrieves a single Order by mandatory OrderID and Owner. Air Canada documents that retrieving a cancelled Order, a GDS booking
  name: Air Canada NDC OrderRetrieve API
  slug: air-canada-ndc-orderretrieve-api
- description: IATA NDC 17.2 OrderChange message pair (OrderChangeRQ / OrderViewRS). Applies servicing changes to an existing Order, including seat and ancillary servicing with or without itinerary change, passenger
  name: Air Canada NDC OrderChange API
  slug: air-canada-ndc-orderchange-api
- description: IATA NDC 17.2 OrderReshop message pair (OrderReshopRQ / OrderReshopRS). Reshops an existing Order to produce change offers, including partially flown itineraries and origin/destination replacement.
  name: Air Canada NDC OrderReshop API
  slug: air-canada-ndc-orderreshop-api
- description: IATA NDC 17.2 OrderCancel message pair (OrderCancelRQ / OrderCancelRS). Cancels an existing Order held by Air Canada, referenced by OrderID and Owner.
  name: Air Canada NDC OrderCancel API
  slug: air-canada-ndc-ordercancel-api
- description: IATA NDC 17.2 OrderChangeNotif message. Air Canada-initiated notification of changes made to an Order outside the seller's own request, such as schedule change or involuntary disruption handling.
  name: Air Canada NDC OrderChangeNotification API
  slug: air-canada-ndc-orderchangenotification-api
artifact_total: 17
asyncapis:
- description: ''
  name: Air Canada Ocn Webhooks
  slug: air-canada-ocn-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/air-canada/lifecycle/air-canada-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/air-canada-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/air-canada/hosts/air-canada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/air-canada-hosts.yml
- group: build
  href: https://artifacts.apis.io/air-canada/integrations/air-canada-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/air-canada-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/air-canada/vendors/air-canada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/air-canada-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.aircanada.com/ca/en/aco/home/about/media/awards.html
- group: auth
  href: https://artifacts.apis.io/air-canada/security/air-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-canada-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/air-canada/authentication/air-canada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/air-canada-authentication.yml
- group: design
  href: https://artifacts.apis.io/air-canada/conventions/air-canada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/air-canada-conventions.yml
- group: design
  href: https://artifacts.apis.io/air-canada/errors/air-canada-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/air-canada-error-codes.yml
- group: build
  href: https://artifacts.apis.io/air-canada/errors/air-canada-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/air-canada-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/air-canada/asyncapi/air-canada-ocn-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/air-canada-ocn-webhooks.yml
- group: start
  href: https://artifacts.apis.io/air-canada/sandbox/air-canada-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/air-canada-sandbox.yml
- group: design
  href: https://artifacts.apis.io/air-canada/lifecycle/air-canada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/air-canada-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/air-canada/changelog/air-canada-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/air-canada-changelog.yml
- group: design
  href: https://artifacts.apis.io/air-canada/conformance/air-canada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/air-canada-conformance.yml
- group: design
  href: https://artifacts.apis.io/air-canada/data-model/air-canada-data-model.yml
  title: ''
  type: DataModel
  url: data-model/air-canada-data-model.yml
- group: design
  href: https://artifacts.apis.io/air-canada/vocabulary/air-canada-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/air-canada-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/air-canada/agentic-access/air-canada-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/air-canada-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/air-canada/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/air-canada/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.aircanada.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ndc.aircanada.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/api/documentation/ndcapis
- group: docs
  title: ''
  type: APIReference
  url: https://ndc.aircanada.com/api/documentation/ndcapis
- group: start
  title: ''
  type: GettingStarted
  url: https://ndc.aircanada.com/api/gettingstarted/gettingstarted
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/api/gettingstarted/apisetup
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/api/gettingstarted/sellersetup
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/api/gettingstarted/apisorchestration
- group: build
  title: ''
  type: Examples
  url: https://ndc.aircanada.com/api/gettingstarted/testdata
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/api/documentation/scenario
- group: start
  title: ''
  type: SignUp
  url: https://ndc.aircanada.com/seller-registration-form
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/ndc-program/registration
- group: company
  title: ''
  type: Partners
  url: https://ndc.aircanada.com/ndc-program/connection-options
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/ndc-program/ndc-capabilities
- group: start
  title: ''
  type: Sandbox
  url: https://gold-ndc-sandbox.aircanada.com/login
- group: operate
  title: ''
  type: Support
  url: https://ndc.aircanada.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://ndc.aircanada.com/support/faq
- group: docs
  title: ''
  type: Documentation
  url: https://ndc.aircanada.com/support/knownissues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aircanada
- group: operate
  title: ''
  type: StatusPage
  url: https://ndc.aircanada.com/support/statusMonitoring
- group: operate
  title: ''
  type: ChangeLog
  url: https://ndc.aircanada.com/api/releasenotes/latestrelease
- group: operate
  title: ''
  type: Roadmap
  url: https://ndc.aircanada.com/api/roadmap
- group: docs
  title: ''
  type: Documentation
  url: https://www.aircanada.com/ca/en/aco/home/ndc.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.aircanada.com/content/dam/aircanada/portal/documents/PDF/ndc-displayRequirements-en.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aircanada.com/ca/en/aco/home/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aircanada.com/ca/en/aco/home/legal/privacy-policy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/air-canada
- group: commercial
  href: https://artifacts.apis.io/air-canada/terms/air-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/air-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/air-canada/eligibility/air-canada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/air-canada-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/air-canada/ai-preferences/air-canada-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/air-canada-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/air-canada/data-license/air-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/air-canada-data-license.yml
coverage:
  checked: '2026-12-06'
  detail: OpenAPI endpoint returns HTML shell instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://ndc.aircanada.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-28'
description: 'Air Canada is Canada''s flag carrier and largest airline, headquartered in Montreal, operating scheduled passenger service under the AC designator along with Air Canada Rouge, Air Canada Express and the Aeroplan loyalty programme. Its home market is Canada, where it forms a duopoly with WestJet. Air Canada sits at the supply end of the travel distribution chain: it is the sole source of its own seat inventory, reached either through the legacy GDS EDIFACT channel (Amadeus, Sabre, Travelport), through certified NDC aggregators, or directly through its own NDC API. Its API posture is unusual for a carrier in that the distribution surface is genuinely well documented in public: the ndc.aircanada.com developer portal publishes complete IATA NDC 17.2 (EDIST) message documentation, request/response element tables, error catalogues, use cases and downloadable sample XML with no login. What is not public is access itself - production credentials require a commercial agreement with
  Air Canada''s distribution team, accredited IATA/ARC codes passed on every request, and passing Air Canada display certification test cases. There is no consumer API (no public flight status, booking or Aeroplan endpoint), no OpenAPI or machine-readable contract, no bulk export operation, and Air Canada publishes that it may revoke NDC programme access at its sole discretion. Public docs, gated access, no exit path.'
image: https://www.aircanada.com/favicon.ico
layout: provider
modified: '2026-07-28'
name: Air Canada
nav: Providers
network: true
overview: 'Air Canada is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Canada, Aviation, Airlines, and NDC.


  The Air Canada catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Air Canada''s developer surface includes authentication, sandbox, changelog, code examples, documentation, API reference, getting-started guide, and 44 more developer resources.'
random_paper: 1
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.54
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.3
    catalog_earned_first_party: 0.0
    catalog_gap: 73.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 45.3
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/air-canada/air-canada-2026-12-08T092418.png
security:
- kind: authentication
  name: Air Canada Authentication
  slug: air-canada-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Air Canada Domain Security
  slug: air-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: cancel-an-air-canada-ndc-order-and-choose-the-refund-method
  slug: air-canada-cancel-and-refund
  url: https://artifacts.apis.io/air-canada/skills/air-canada-cancel-and-refund.md
- name: receive-and-handle-air-canada-orderchangenotification-ocn-disrup
  slug: air-canada-handle-disruption-notifications
  url: https://artifacts.apis.io/air-canada/skills/air-canada-handle-disruption-notifications.md
- name: shop-price-and-book-an-air-canada-flight-over-ndc
  slug: air-canada-shop-and-book
  url: https://artifacts.apis.io/air-canada/skills/air-canada-shop-and-book.md
slug: air-canada
tags:
- Travel
- Canada
- Aviation
- Airlines
- NDC
- Distribution
- Booking
- Loyalty
website: https://www.aircanada.com/
---
