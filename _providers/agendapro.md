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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Query available booking slots for a service at a location
  name: AgendaPro Available Slots API
  phrasing_intents:
  - id: listAvailableSlots
    intent: List booking slots for a date
    question: What time slots are free for a service at a location on a given date?
  phrasing_ops: 1
  slug: agendapro-available-slots-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Booking management (list, show, create, update, cancel)
  name: AgendaPro Bookings API
  phrasing_intents:
  - id: listBookings
    intent: List a company's bookings
    question: Which appointments has my company taken on?
  - id: createBooking
    intent: Book an appointment
    question: How do I book a client in for a service through the API?
  - id: getBooking
    intent: Get one booking
    question: What are the details of a specific booking?
  - id: updateBooking
    intent: Change an existing booking
    question: Can I reschedule an appointment I already booked?
  - id: cancelBooking
    intent: Cancel a booking
    question: How do I cancel a client's appointment?
  phrasing_ops: 5
  slug: agendapro-bookings-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Shopping carts for the online payment flow
  name: AgendaPro Carts API
  phrasing_intents:
  - id: createCart
    intent: Create a shopping cart
    question: How do I start a checkout flow by creating a cart?
  - id: getCart
    intent: Get a shopping cart
    question: Can I look up a cart by its ID?
  - id: updateCart
    intent: Update a shopping cart
    question: Can I change the items in an existing cart?
  phrasing_ops: 3
  slug: agendapro-carts-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Client management (list, show, create, update) and custom attributes
  name: AgendaPro Clients API
  phrasing_intents:
  - id: listClients
    intent: List company clients
    question: Who are all the clients in my company?
  - id: createClient
    intent: Create a client
    question: How do I add a new client to the company?
  - id: quickSearchClients
    intent: Autocomplete a client by text
    question: How do I find a client's name, email or phone as I type?
  - id: getClient
    intent: Get a client
    question: Can I look up one client by ID?
  - id: updateClient
    intent: Update a client
    question: How do I change an existing client's phone number?
  - id: deactivateClient
    intent: Deactivate a client
    question: How do I deactivate a client without deleting them?
  - id: listClientCustomAttributes
    intent: List a client's custom attributes
    question: What custom attribute values are set on a client?
  phrasing_ops: 7
  slug: agendapro-clients-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Custom attribute templates (company-level definitions)
  name: AgendaPro Custom Attributes API
  phrasing_intents:
  - id: listCustomAttributeTemplates
    intent: List custom attribute templates
    question: Which custom attributes can I set on clients?
  phrasing_ops: 1
  slug: agendapro-custom-attributes-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Location listing and details
  name: AgendaPro Locations API
  phrasing_intents:
  - id: listLocations
    intent: List company locations
    question: Which locations does my company have in AgendaPro?
  - id: getLocation
    intent: Get a location
    question: What are the details of one location?
  phrasing_ops: 2
  slug: agendapro-locations-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Online payment requests (checkout URL) on a cart
  name: AgendaPro Payment Requests API
  phrasing_intents:
  - id: createPaymentRequest
    intent: Create an online payment request for a cart
    question: How do I get a customer to pay for a cart online?
  - id: cancelPaymentRequest
    intent: Cancel a pending payment request
    question: Can I release the bookings reserved by a payment request I no longer need?
  phrasing_ops: 2
  slug: agendapro-payment-requests-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Service provider listing and details
  name: AgendaPro Providers API
  phrasing_intents:
  - id: listProviders
    intent: List service providers
    question: Which service providers does my company have?
  - id: getProvider
    intent: Get a service provider
    question: What details are stored for one provider?
  phrasing_ops: 2
  slug: agendapro-providers-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Sales records (read-only)
  name: AgendaPro Sales API
  phrasing_intents:
  - id: listSales
    intent: List sales
    question: Which sales has my company made?
  - id: getSale
    intent: Get a sale
    question: What are the details of one sale?
  phrasing_ops: 2
  slug: agendapro-sales-api
- baseURL: https://connect.agendapro.com
  baseurl_source: declared
  description: Service catalog listing and details
  name: AgendaPro Services API
  phrasing_intents:
  - id: listServices
    intent: List the company's services
    question: Which services does my company offer?
  - id: getService
    intent: Get one service
    question: What are the details of a single service?
  - id: listCategories
    intent: List service categories
    question: What categories are the services grouped into?
  phrasing_ops: 3
  slug: agendapro-services-api
artifact_total: 22
asyncapis:
- description: ''
  name: Agendapro Webhooks
  slug: agendapro-webhooks
common:
- group: other
  href: https://artifacts.apis.io/agendapro/capabilities/agendapro-capability-edges.yml
  title: AgendaPro Business Capability Map
  type: CapabilityMap
  url: capabilities/agendapro-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://agendapro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.agendapro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.agendapro.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.agendapro.com/reference/getting-started-v3
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.agendapro.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://ayuda.agendapro.com/
- group: company
  title: ''
  type: Blog
  url: https://agendapro.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://agendapro.com/en/planes
- group: start
  title: ''
  type: SignUp
  url: https://agendapro.com/lead/registro
- group: start
  title: ''
  type: Login
  url: https://app.agendapro.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agendapro.com/en/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agendapro.com/en/politica-de-privacidad
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agendapro.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agendapro
- group: agent
  href: https://artifacts.apis.io/agendapro/llms/agendapro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agendapro-llms.txt
- group: auth
  href: https://artifacts.apis.io/agendapro/authentication/agendapro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agendapro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agendapro/scopes/agendapro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agendapro-scopes.yml
- group: design
  href: https://artifacts.apis.io/agendapro/conventions/agendapro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agendapro-conventions.yml
- group: design
  href: https://artifacts.apis.io/agendapro/errors/agendapro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agendapro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agendapro/data-model/agendapro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agendapro-data-model.yml
- group: design
  href: https://artifacts.apis.io/agendapro/lifecycle/agendapro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agendapro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agendapro/conformance/agendapro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agendapro-conformance.yml
- group: operate
  href: https://artifacts.apis.io/agendapro/rate-limits/agendapro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agendapro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agendapro/plans/agendapro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agendapro-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/agendapro/packages/agendapro-packages.yml
  title: ''
  type: Packages
  url: packages/agendapro-packages.yml
- group: design
  href: https://artifacts.apis.io/agendapro/asyncapi/agendapro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agendapro-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/agendapro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/agendapro/security/agendapro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agendapro-domain-security.yml
- group: other
  href: https://artifacts.apis.io/agendapro/overlays/agendapro-connect-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agendapro-connect-v3-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/agendapro/terms/agendapro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agendapro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agendapro/privacy/agendapro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agendapro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agendapro/eligibility/agendapro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agendapro-eligibility.yml
created: '2026-09-12'
description: AgendaPro is a Latin American vertical SaaS platform for appointment-based service businesses — salons, barbershops, spas, aesthetic and medical clinics, gyms, veterinarians and wellness studios — combining online booking, calendar and staff scheduling, client CRM and treatment records, point of sale, inventory, commissions, marketing campaigns and WhatsApp/SMS/email reminders, plus online payments and gift cards. Founded in Chile and operating across Chile, Mexico, Colombia, Peru, Argentina, Brazil and Spain, it serves multi-location merchants from a single account. Its public developer surface is the Connect v3 API, an OpenAPI 3.0.3-described REST gateway at connect.agendapro.com that exposes bookings, availability slots, clients, custom attributes, locations, services, categories, service providers, sales, carts and online payment requests, with Bearer API-key auth, scoped keys, per-minute and per-day rate limiting, and HMAC-signed webhooks. API access requires an active
  Pro plan.
finops:
- has_sources: true
  method: derived
  name: AgendaPro Finops
  primary_unit: 50 monthly messages
  service_category: ''
  slug: agendapro-finops
  template: false
image: https://files.readme.io/6f50a41-small-Recurso_12x.png
layout: provider
modified: '2026-09-12'
name: AgendaPro
nav: Providers
network: true
overview: 'AgendaPro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Available Slots API, Bookings API, Carts API, and 7 more. Tagged areas include Appointment Scheduling, Booking, Salon Software, Spa and Wellness, and Point-of-Sale.


  The AgendaPro catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AgendaPro''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: AgendaPro Plans Pricing
  plan_count: 8
  slug: agendapro-plans-pricing
- name: AgendaPro Price Estimates
  plan_count: 0
  slug: agendapro-price-estimates
random_paper: 25
rate_limits:
- limit_count: 2
  name: AgendaPro Rate Limits
  slug: agendapro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AgendaPro API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 5
  slug: agendapro-rules
scopes:
- name: AgendaPro Scopes
  scope_count: 11
  slug: agendapro-scopes
  summary_line: 11 scopes
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.8
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 58.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 56.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agendapro/agendapro-2026-10-11T093041.png
security:
- kind: authentication
  name: AgendaPro Authentication
  slug: agendapro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AgendaPro Domain Security
  slug: agendapro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: agendapro-book-appointment
  slug: agendapro-book-appointment
  url: https://artifacts.apis.io/agendapro/skills/agendapro-book-appointment.md
- name: agendapro-cart-checkout
  slug: agendapro-cart-checkout
  url: https://artifacts.apis.io/agendapro/skills/agendapro-cart-checkout.md
- name: agendapro-modify-or-cancel-booking
  slug: agendapro-modify-or-cancel-booking
  url: https://artifacts.apis.io/agendapro/skills/agendapro-modify-or-cancel-booking.md
slug: agendapro
tags:
- Appointment Scheduling
- Booking
- Salon Software
- Spa and Wellness
- Point-of-Sale
- Clinic Management
- CRM
- Payments
- Webhook
- Vertical SaaS
- Latin America
- Small Business
- Scheduling
website: https://agendapro.com/
---
