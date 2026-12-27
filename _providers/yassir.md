---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/yassir/security/yassir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yassir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yassir.com
- group: company
  title: ''
  type: AboutUs
  url: https://yassir.com/en/about-us
- group: other
  title: ''
  type: Ride
  url: https://yassir.com/en/ride-hailing
- group: other
  title: ''
  type: Food
  url: https://yassir.com/en/food-delivery
- group: other
  title: ''
  type: Market
  url: https://yassir.com/en/grocery-delivery
- group: other
  title: ''
  type: Business
  url: https://yassir.com/en/business
- group: start
  title: ''
  type: BusinessPortal
  url: https://go-business.yassir.com
- group: other
  title: ''
  type: Drivers
  url: https://yassir.com/en/drivers
- group: other
  title: ''
  type: Couriers
  url: https://yassir.com/en/delivery-men
- group: other
  title: ''
  type: Restaurants
  url: https://yassir.com/en/restaurant
- group: other
  title: ''
  type: Stores
  url: https://yassir.com/en/stores
- group: start
  title: ''
  type: MerchantSignUp
  url: https://express.yassir.io/restaurant/registration
- group: other
  title: ''
  type: Hub
  url: https://yassir.com/hub
- group: company
  title: ''
  type: Blog
  url: https://yassir.com/en/blog
- group: company
  title: ''
  type: Newsroom
  url: https://yassir.com/en/news
- group: company
  title: ''
  type: Careers
  url: https://yassir.com/en/career
- group: company
  title: ''
  type: Jobs
  url: https://yassir.com/en/career/jobs
- group: operate
  title: ''
  type: ContactUs
  url: https://yassir.com/en/algeria/contact-us
- group: operate
  title: ''
  type: Support
  url: mailto:support@yassir.com
- group: operate
  title: ''
  type: BusinessContact
  url: mailto:business@yassir.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yassir-tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yassir
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/yassir.algerie
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/yassir.algerie
created: '2026-05-24'
description: 'Yassir is an Algerian-founded super app providing on-demand and financial services across the Maghreb, sub-Saharan Africa, Canada, and France. Founded in 2017 by Noureddine Tayebi and headquartered in Palo Alto, California with operations centered in Algiers, the company bundles ride-hailing (Yassir Ride), food delivery (Yassir Food), grocery delivery (Yassir Market), and digital financial services (Yassir Cash) into a single consumer mobile app, alongside a Yassir B2B suite covering corporate mobility, meal benefits, procurement, parcel delivery, and digital gift cards. Yassir reports more than six million users, 130,000+ driver and merchant partners, and 4,500 employees operating across cities in Algeria, Morocco, Tunisia, South Africa, Senegal, Canada, and France. The company has raised roughly $193M to date, including a $150M Series B led by BOND with participation from Y Combinator and DN Capital, and a global sponsorship partnership with Paris Saint-Germain. Yassir is
  a consumer and merchant-facing super app: it operates iOS and Android apps and a business portal (go-business.yassir.com) but does not publish a public developer API, SDK, OpenAPI specification, or open-source project. Driver, courier, restaurant, and store onboarding flow through partner sign-up forms rather than a developer program, and the yassir-tech GitHub organization currently has no public repositories.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yassir.png
layout: provider
modified: '2026-05-24'
name: Yassir
nav: Providers
network: true
overview: 'Yassir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Super App, Ride Hailing, Food Delivery, Grocery Delivery, and Fintech.


  Yassir''s developer surface includes engineering blog, support, and 23 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 7.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - algeria
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
    - north-america
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yassir/yassir-2026-06-20T201734.png
security:
- kind: domain-security
  name: Yassir Domain Security
  slug: yassir-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: yassir
tags:
- Super App
- Ride Hailing
- Food Delivery
- Grocery Delivery
- Fintech
- Mobile Payments
- Last Mile Delivery
- Fleet Management
- B2B Mobility
- Africa
- Maghreb
- Algeria
- Consumer Mobile App
website: https://yassir.com
---
