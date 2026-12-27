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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Cabify Agentic Access
  operation_count: 46
  slug: cabify-agentic-access
  summary_line: 46 operations · 20 acting
api_count: 2
apis:
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: Operations for managing the delivery lifecycle. Use these endpoints to trigger a shipment, cancel an active delivery, or check whether a pickup location falls within an operating area.
  name: Cabify Delivery API
  phrasing_intents:
  - id: cancelParcels
    intent: Cancel deliveries in progress
    question: Can I cancel a delivery that is already being picked up?
  - id: deliverPickup
    intent: Check pickup coverage
    question: Is a given pickup address within the delivery operating area?
  phrasing_ops: 2
  slug: cabify-delivery-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: This method returns prices, Id's and all the information for products that are available at the origin point. Before requesting a journey as a first step it is necessary to obtain the different produc
  name: Cabify Estimates API
  phrasing_intents:
  - id: getEstimation
    intent: Estimate ride prices at an origin
    question: What prices and product IDs are available for rides from my pickup point?
  phrasing_ops: 1
  slug: cabify-estimates-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: A hub is a physical location (such as a warehouse or store) where parcels are stored until they are ready to be picked up by a driver. You can reference a hub in pickup or drop-off information using i
  name: Cabify Hubs API
  phrasing_intents:
  - id: getV1Hubs
    intent: List my client hubs
    question: Which pickup and drop-off hubs are set up on my account?
  - id: postV1Hubs
    intent: Create a client hub
    question: How do I add a new pickup or drop-off hub to my account?
  - id: getV1HubsNoneByHubExternalId
    intent: Get a client hub by external ID
    question: What address and contact are on file for a hub I created?
  - id: putV1HubsNoneByHubExternalId
    intent: Update a client hub by external ID
    question: How do I change the address or instructions on a hub?
  - id: getHub
    intent: Look up a hub by coordinates
    question: Is this location inside a hub with meeting points?
  phrasing_ops: 5
  slug: cabify-hubs-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: This section covers the mobility solution for all companies looking to transport their employees in a simple, safe and comfortable way. We offer different types of vehicles with private drivers and pr
  name: Cabify Journeys API
  phrasing_intents:
  - id: cancelJourney
    intent: Cancel an active journey
    question: Can I cancel a ride before a driver is assigned?
  - id: getJourneyState
    intent: Get a journey's live state
    question: Where is the driver assigned to my ride and what vehicle is it?
  - id: createJourney
    intent: Request a ride
    question: How do I book a ride for an employee?
  - id: getJourney
    intent: Get a journey's booking details
    question: Has my journey finished and what was the final price?
  - id: keepSearching
    intent: Keep searching for drivers
    question: What if no drivers are available after I create a journey?
  phrasing_ops: 5
  slug: cabify-journeys-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: The label API from Cabify — 1 operation(s) for label.
  name: Cabify Label API
  phrasing_intents:
  - id: warehouseLabelParcel
    intent: Get a warehouse label for a parcel (deprecated)
    question: Can I still get a warehouse label for a parcel with the older endpoint?
  phrasing_ops: 1
  slug: cabify-label-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: Cabify offers to its clients a feature where the client’s employees have to input a journey motive or a project or a dynamic cost center associated with the new journey before requesting it. This is u
  name: Cabify Labels API
  phrasing_intents:
  - id: createLabel
    intent: Create a journey label
    question: How do I add a new journey label for employees to select?
  - id: getLabels
    intent: List journey labels
    question: What journey labels are available for employees to choose from?
  - id: updateLabel
    intent: Update a journey label
    question: How do I rename or deactivate an existing journey label?
  - id: getLabelById
    intent: Get a journey label
    question: What name and description does a specific journey label have?
  phrasing_ops: 4
  slug: cabify-labels-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: A parcel is the package you need to ship. Each parcel is identified by a unique ID and contains a pickup point (where the driver collects the package) and a drop-off point (the destination). Parcels m
  name: Cabify Parcels API
  phrasing_intents:
  - id: addParcels
    intent: Create parcels to ship
    question: How do I create parcels to be shipped later?
  - id: getParcels
    intent: List parcels by state
    question: Which parcels are still in transit or delivered?
  - id: createProofConfigurationParcel
    intent: Set a parcel's proof of delivery methods
    question: How do I require a photo when a parcel is delivered?
  - id: proofConfigurationParcel
    intent: Get a parcel's proof of delivery settings
    question: Which proof of delivery methods are set up for a parcel?
  - id: deleteParcels
    intent: Delete parcels that haven't shipped
    question: Can I delete parcels that haven't been shipped yet?
  - id: getParcel
    intent: Get a parcel's full details
    question: What are the full details of a parcel?
  - id: updateParcel
    intent: Update a parcel's details
    question: Can I change a parcel's pickup or drop-off location?
  - id: getTipParcel
    intent: Get a parcel's tip
    question: Has a tip been added to a parcel?
  phrasing_ops: 11
  slug: cabify-parcels-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: Sales objects are created once a journey transitions into the terminated state and they are associated with the user who requested the journey (which not necessarily is the rider). <br> <br>The transi
  name: Cabify Sales API
  phrasing_intents:
  - id: getJourneySales
    intent: Get the sales of a journey
    question: What was the fare and tax for a completed journey?
  - id: getSales
    intent: List the client's sales for a date range
    question: How much has my business made in a given currency over a period?
  - id: getUserSales
    intent: List one user's sales for a date range
    question: What has a particular rider paid me over a period?
  phrasing_ops: 3
  slug: cabify-sales-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: The shipment API from Cabify — 2 operation(s) for shipment.
  name: Cabify Shipment API
  phrasing_intents:
  - id: EstimateShipParcels
    intent: Estimate the cost and timing of a shipment
    question: How much will it cost to ship these parcels and when will they be delivered?
  - id: shipParcels
    intent: Ship parcels
    question: How do I mark parcels as ready to ship?
  phrasing_ops: 2
  slug: cabify-shipment-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: The shipping_types API from Cabify — 1 operation(s) for shipping_types.
  name: Cabify Shipping Types API
  phrasing_intents:
  - id: shippingTypesAvailable
    intent: List shipping types available for a location
    question: Which shipping types can I offer for a pickup location?
  phrasing_ops: 1
  slug: cabify-shipping-types-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: Track the real-time status and location of your parcels at any point during their delivery.
  name: Cabify Status API
  phrasing_intents:
  - id: statusParcel
    intent: Get a parcel's current status
    question: Where is my parcel right now?
  - id: timelineParcel
    intent: Get a parcel's state history
    question: What has happened to my parcel over time?
  phrasing_ops: 2
  slug: cabify-status-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: The users API from Cabify — 4 operation(s) for users.
  name: Cabify Users API
  phrasing_intents:
  - id: getUsers
    intent: List users on my account
    question: Which users belong to my Cabify account?
  - id: createUsers
    intent: Create users in bulk
    question: How do I add several new users to my account at once?
  - id: getApiV4Users
    intent: List users with filters
    question: Can I list only active users?
  - id: updateUsers
    intent: Update users in bulk
    question: Can I update several users' details in one call?
  - id: getUserByEmail
    intent: Look up a user by email
    question: How do I find a user by their email address?
  - id: getUserById
    intent: Get a user by ID
    question: How do I fetch one user when I know their ID?
  phrasing_ops: 6
  slug: cabify-users-api
- baseURL: https://cabify.com/api/v4
  baseurl_source: declared
  description: Subscribe to event-driven notifications to receive live updates about parcel status changes, location updates, and proof of delivery codes.
  name: Cabify Webhooks API
  phrasing_intents:
  - id: deleteWebhook
    intent: Unsubscribe from a webhook
    question: How do I stop receiving parcel update notifications?
  - id: getWebhook
    intent: List active webhook subscriptions
    question: Which webhook subscriptions are active on my account?
  - id: subscribeWebhook
    intent: Subscribe to parcel update notifications
    question: How do I get real-time notifications when parcels change status?
  phrasing_ops: 3
  slug: cabify-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Cabify Webhooks
  slug: cabify-webhooks
collections:
- collection_type: open
  name: Cabify Logistics delivery API
  slug: open-cabify-delivery-api
- collection_type: open
  name: Cabify Logistics delivery Estimates API
  slug: open-cabify-estimates-api
- collection_type: open
  name: Cabify Logistics delivery hubs API
  slug: open-cabify-hubs-api
- collection_type: open
  name: Cabify Logistics delivery Journeys API
  slug: open-cabify-journeys-api
- collection_type: open
  name: Cabify Logistics delivery label API
  slug: open-cabify-label-api
- collection_type: open
  name: Cabify Logistics delivery Labels API
  slug: open-cabify-labels-api
- collection_type: open
  name: Cabify Logistics delivery parcels API
  slug: open-cabify-parcels-api
- collection_type: open
  name: Cabify Logistics delivery Sales API
  slug: open-cabify-sales-api
- collection_type: open
  name: Cabify Logistics delivery shipment API
  slug: open-cabify-shipment-api
- collection_type: open
  name: Cabify Logistics delivery shipping_types API
  slug: open-cabify-shipping-types-api
- collection_type: open
  name: Cabify Logistics delivery status API
  slug: open-cabify-status-api
- collection_type: open
  name: Cabify Logistics delivery users API
  slug: open-cabify-users-api
- collection_type: open
  name: Cabify Logistics delivery webhooks API
  slug: open-cabify-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://cabify.com/es/empresas/blog
- group: other
  href: https://artifacts.apis.io/cabify/capabilities/cabify-capability-edges.yml
  title: Cabify Business Capability Map
  type: CapabilityMap
  url: capabilities/cabify-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cabify/overlays/cabify-logistics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cabify-logistics-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cabify.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cabify.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cabify.com/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cabify.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cabify.com/reference/createjourney
- group: auth
  href: https://artifacts.apis.io/cabify/authentication/cabify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cabify-authentication.yml
- group: start
  href: https://artifacts.apis.io/cabify/sandbox/cabify-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cabify-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cabify/asyncapi/cabify-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cabify-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/cabify/changelog/cabify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cabify-changelog.yml
- group: design
  href: https://artifacts.apis.io/cabify/lifecycle/cabify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cabify-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://cabify.statuspage.io
- group: agent
  href: https://artifacts.apis.io/cabify/mcp/cabify-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cabify-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cabify/llms/cabify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cabify-llms.txt
- group: agent
  href: https://artifacts.apis.io/cabify/well-known/cabify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cabify-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cabify/well-known/cabify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cabify-security.txt
- group: design
  href: https://artifacts.apis.io/cabify/conventions/cabify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cabify-conventions.yml
- group: design
  href: https://artifacts.apis.io/cabify/errors/cabify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cabify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cabify/errors/cabify-operation-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/cabify-operation-errors.yml
- group: design
  href: https://artifacts.apis.io/cabify/conformance/cabify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cabify-conformance.yml
- group: design
  href: https://artifacts.apis.io/cabify/data-model/cabify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cabify-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cabify/agentic-access/cabify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cabify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cabify/security/cabify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cabify/security/cabify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cabify-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cabify.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/cabify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cabify
- group: operate
  title: ''
  type: Support
  url: https://developers.cabify.com/page/cabify-api-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cabify.com/en/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cabify.com/en/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://cabify.com/app
created: '2026-07-17'
description: 'Cabify is a Spanish multi-mobility company founded in 2011 and headquartered in Madrid, operating ride-hailing, corporate mobility, and last-mile logistics across Spain and Latin America (6+ countries and 40+ cities). Its public developer platform exposes two authenticated REST APIs: a Ride-Hailing API (v4) for price estimation, journey booking, real-time state tracking, rider and label management, and sales reporting; and a Logistics API (v1) for creating, shipping, tracking, and configuring proof of delivery for parcels, including ecommerce integrations with Shopify, Tiendanube, and VTEX. Both APIs authenticate with OAuth2 client-credentials access tokens (Bearer), publish independent sandbox environments, and deliver asynchronous updates via webhooks.'
image: https://cabify.com/static/head/cover.png
layout: provider
modified: '2026-10-06'
name: Cabify
nav: Providers
network: true
overview: 'Cabify publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Delivery API, Estimates API, Hubs API, and 10 more. Tagged areas include Company, Transportation, Ride Hailing, Mobility, and Logistics.


  The Cabify catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cabify''s developer surface includes engineering blog, documentation, getting-started guide, API reference, authentication, sandbox, changelog, and 26 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Cabify API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 13
  slug: cabify-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.35
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 60.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cabify/cabify-2026-07-25T204159.png
security:
- kind: authentication
  name: Cabify Authentication
  slug: cabify-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Cabify Domain Security
  slug: cabify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cabify Vulnerability Disclosure
  slug: cabify-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Book and track a Cabify journey
  slug: cabify-book-and-track-journey
  url: https://artifacts.apis.io/cabify/skills/cabify-book-and-track-journey.md
- name: Create and ship a Cabify parcel
  slug: cabify-create-and-ship-parcel
  url: https://artifacts.apis.io/cabify/skills/cabify-create-and-ship-parcel.md
slug: cabify
tags:
- Company
- Transportation
- Ride Hailing
- Mobility
- Logistics
- Delivery
- Last Mile Delivery
- Webhook
- OAuth
- Authentication
website: https://cabify.com
---
