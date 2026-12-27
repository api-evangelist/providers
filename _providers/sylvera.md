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
  href: https://artifacts.apis.io/sylvera/security/sylvera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sylvera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sylvera.com
- group: other
  title: ''
  type: Product
  url: https://www.sylvera.com/products/ratings
- group: other
  title: ''
  type: MarketIntelligence
  url: https://www.sylvera.com/products/market-intelligence
- group: other
  title: ''
  type: EarthAnalytics
  url: https://www.sylvera.com/products/earth-analytics
- group: other
  title: ''
  type: BiomassAtlas
  url: https://www.sylvera.com/products/biomass-atlas
- group: other
  title: ''
  type: MarketGateway
  url: https://www.sylvera.com/products/market-gateway
- group: other
  title: ''
  type: Article6CORSIAHub
  url: https://www.sylvera.com/products/article-6-corsia-hub
- group: other
  title: ''
  type: Commodities
  url: https://www.sylvera.com/solutions/commodities
- group: other
  title: ''
  type: Solutions
  url: https://www.sylvera.com/solutions
- group: other
  title: ''
  type: Resources
  url: https://www.sylvera.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.sylvera.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sylvera.com/pricing
- group: other
  title: ''
  type: APIOverview
  url: https://www.sylvera.com/blog/the-carbon-credit-analytics-api
- group: other
  title: ''
  type: APIBrochure
  url: https://info.sylvera.com/hubfs/Sylvera%20CCA%20API.pdf
- group: operate
  title: ''
  type: Status
  url: https://status.sylvera.com
- group: start
  title: ''
  type: Signup
  url: https://platform.sylvera.com/signup
- group: start
  title: ''
  type: Login
  url: https://platform.sylvera.com/login
- group: other
  title: ''
  type: Company
  url: https://www.sylvera.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.sylvera.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.sylvera.com/contact
- group: other
  title: ''
  type: Email
  url: mailto:info@sylvera.io
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sylvera_
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sylvera
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@sylvera
created: '2026-05-24'
description: Sylvera is a London-headquartered carbon data and climate intelligence platform — often described as the "Moody's for the voluntary carbon market" — providing independent ratings, market data, and geospatial analytics that help corporate buyers, investors, project developers, governments, and standards bodies make informed decisions across carbon and commodities markets. Founded in 2020 by Allister Furey and Samuel Gill, Sylvera combines remote sensing, machine learning over satellite imagery and LiDAR-derived biomass data, and on-the-ground project assessment to produce letter-graded ratings (e.g., AA, A, B) for carbon credit projects across nature-based (REDD+, ARR, IFM), engineered removals, renewable energy, and cookstove methodologies. The platform's product surface spans Ratings, Market Intelligence (supply, demand, and pricing signals), an Article 6 & CORSIA Hub for compliance risk, a Market Gateway to roughly 400 million tonnes of project inventory, Earth Analytics and
  a Biomass Atlas for geospatial MRV, and Commodity Insights covering CORSIA, LCFS, CFR, and FuelEU Maritime mechanism eligibility and carbon intensity assessments. Sylvera distributes its data through a web platform, downloadable reports, and a gated Carbon Credit Analytics API (base URL https://api.sylvera.com/v1, JSON API style, API-key auth) used to syndicate ratings and pricing into ESG and sustainability reporting tools such as Workiva, Persefoni, and Watershed. Commercial packaging runs Freemium, Essentials, and Enterprise tiers, with Accelerated Ratings, Market Forecasts, and Geospatial add-ons all sold via contact-sales; there is no public OpenAPI specification, no published SDK, and no Sylvera GitHub organization — the API and full ratings catalog are available only to authenticated enterprise customers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sylvera.png
layout: provider
modified: '2026-05-24'
name: Sylvera
nav: Providers
network: true
overview: 'Sylvera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Markets, Voluntary Carbon Market, Carbon Credits, Carbon Credit Ratings, and Climate Intelligence.


  Sylvera''s developer surface includes engineering blog, pricing, status page, signup flow, YouTube channel, and 20 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sylvera/sylvera-2026-06-20T194817.png
security:
- kind: domain-security
  name: Sylvera Domain Security
  slug: sylvera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: sylvera
tags:
- Carbon Markets
- Voluntary Carbon Market
- Carbon Credits
- Carbon Credit Ratings
- Climate Intelligence
- Climate Tech
- ESG
- Sustainability
- MRV
- Geospatial
- Remote Sensing
- Biomass
- REDD Plus
- Nature-Based Solutions
- Carbon Removals
- CORSIA
- Article 6
- LCFS
- FuelEU Maritime
- Commodities
- Ratings Agency
- Decarbonization
- Net Zero
- Climate
website: https://www.sylvera.com
---
