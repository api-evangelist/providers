---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Returns available shipping services and their rates for a given origin postal code, destination, parcel weight, and dimensions. Supports domestic, US, and international destinations. Returns base cost
  name: Canada Post Rating Web Service
  slug: rating
- description: Enables commercial customers with a Canada Post parcel agreement to create domestic and international shipments, generate shipping labels (PDF or ZPL), retrieve shipment pricing, manage shipment group
  name: Canada Post Contract Shipping Web Service
  slug: contract-shipping
- description: 'Allows general businesses and VentureOne card holders to create domestic and international shipments and generate labels without a formal Canada Post parcel agreement. Charges are applied to a credit '
  name: Canada Post Non-Contract Shipping Web Service
  slug: non-contract-shipping
- description: Provides parcel tracking capabilities using a PIN (Parcel Identification Number), DNC (Delivery Notice Card), or customer reference number. Returns tracking summary (most recent event) or full trackin
  name: Canada Post Tracking Web Service
  slug: tracking
- description: Address validation and auto-complete web service backed by Canada Post's authoritative Canadian address database. Implements a two-step Find/Retrieve flow — Find returns up to 8 candidate matches on e
  name: Canada Post AddressComplete API
  slug: address-complete
- description: 'Enables e-commerce platforms to schedule, modify, retrieve, and cancel on-demand parcel pickups. Supports checking pickup availability and cut-off times by postal code. Pickups can be booked up to 30 '
  name: Canada Post Pickup Web Service
  slug: pickup
- description: Generates return shipping labels for authorized returns (pre-approved by merchant) and open returns (customer-initiated). Supports both REST and SOAP protocols. Return labels are retrievable for up to
  name: Canada Post Returns Web Service
  slug: returns
- description: Returns a list of Canada Post retail post office locations near a given postal code or address, including hours of operation and available services. Useful for presenting drop-off locations to custome
  name: Canada Post Find a Post Office API
  slug: find-post-office
- description: Allows customers to select a post office as the delivery destination instead of a residential or commercial address at checkout. Integrates with the Find a Post Office service to present eligible pick
  name: Canada Post Deliver to Post Office API
  slug: deliver-to-post-office
- description: Provides information about scheduled outages and service disruptions to Canada Post web services, enabling applications to surface maintenance windows to developers and end users.
  name: Canada Post Service Information API
  slug: service-info
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/canada-post/plans/canada-post-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/canada-post-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/canada-post/rate-limits/canada-post-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/canada-post-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/canada-post/finops/canada-post-finops.yml
  title: ''
  type: FinOps
  url: finops/canada-post-finops.yml
- group: auth
  href: https://artifacts.apis.io/canada-post/security/canada-post-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canada-post-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.canadapost-postescanada.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.canadapost-postescanada.ca/information/app/drc/home?execution=e1s1
- group: docs
  title: ''
  type: Documentation
  url: https://www.canadapost-postescanada.ca/info/mc/business/productsservices/developers/services/fundamentals.jsf
- group: start
  title: ''
  type: GettingStarted
  url: https://www.canadapost-postescanada.ca/info/mc/business/productsservices/developers/services/gettingstarted.jsf
- group: other
  title: ''
  type: Catalog
  url: https://www.canadapost-postescanada.ca/info/mc/business/productsservices/developers/services/default.jsf
- group: start
  title: ''
  type: Signup
  url: https://sso-osu.canadapost-postescanada.ca/pfe-pap/en/registration
- group: start
  title: ''
  type: Login
  url: https://sso-osu.canadapost-postescanada.ca/lfe-cap/en/login
- group: start
  title: ''
  type: Sandbox
  url: https://ct.soa-gw.canadapost.ca
- group: operate
  title: ''
  type: Forums
  url: https://www.canadapost-postescanada.ca/info/mc/business/productsservices/developers/services/default.jsf
- group: other
  title: ''
  type: IntegratePage
  url: https://www.canadapost-postescanada.ca/cpc/en/commercial/integrate-apis.page
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/canada-post
created: '2026-06-13'
description: Canada Post is the primary postal operator in Canada, offering a developer platform with REST and SOAP web services for e-commerce merchants and solution providers. APIs cover shipping label generation, rate calculation, parcel tracking, address validation (AddressComplete), parcel pickup scheduling, returns management, post office location lookup, and service information.
features:
- Free developer program registration; API keys issued per environment (sandbox and production)
- REST and SOAP protocols supported across all services; XML request/response bodies
- Sandbox base URL https://ct.soa-gw.canadapost.ca; production base URL https://soa-gw.canadapost.ca
- Basic HTTP authentication (Base64-encoded API key) on all calls
- Rating and post office location calls are free; shipping label creation incurs standard Canada Post postage charges
- AddressComplete priced separately on a credit-based model (see plans)
- API throttle limits exist but are not publicly specified; contact Canada Post for quota details
- Code samples provided in Java, PHP, and C# for REST and SOAP
finops:
- has_sources: true
  method: generated
  name: Canada Post Finops
  primary_unit: ''
  service_category: Logistics / Shipping
  slug: canada-post-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/canada-post.png
layout: provider
modified: '2026-06-13'
name: Canada Post
nav: Providers
network: true
overview: 'Canada Post is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Address Validation, E-Commerce, Labels, Logistics, and Pickup.


  Canada Post''s developer surface includes documentation, getting-started guide, signup flow, sandbox, and 11 more developer resources.'
plans:
- name: Canada Post Plans Pricing
  plan_count: 13
  slug: canada-post-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 8
  name: Canada Post Rate Limits
  slug: canada-post-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/canada-post/canada-post-2026-06-20T173916.png
security:
- kind: domain-security
  name: Canada Post Domain Security
  slug: canada-post-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: canada-post
tags:
- Address Validation
- E-Commerce
- Labels
- Logistics
- Pickup
- Postal
- Ratings
- Returns
- Shipping
- Tracking
website: https://www.canadapost-postescanada.ca/
---
