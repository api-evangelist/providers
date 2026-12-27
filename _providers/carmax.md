---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - rate-limits
  - security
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The CarMax Store Locations API, discussed publicly on the CarMax Engineering Blog, exposes details about all CarMax store locations including addresses, hours, services offered, and geographic metadat
  name: CarMax Store Locations API
  slug: store-locations-api
- description: 'The CarMax Vehicle Inventory API exposes details about all used vehicles currently in CarMax''s nationwide inventory, including year/make/model, trim, mileage, price, exterior and interior attributes, '
  name: CarMax Vehicle Inventory API
  slug: vehicle-inventory-api
- description: The CarMax Vehicle Search Server-Driven UI API controls the search filters and list layouts presented across carmax.com and CarMax's mobile apps. It was rewritten approximately three years prior to Ma
  name: CarMax Vehicle Search Server-Driven UI API
  provenance: unpublished
  slug: vehicle-search-sdui-api
- description: On 2026-02-27 CarMax became the first U.S. auto retailer with an app in the OpenAI ChatGPT App Store, putting its nationwide inventory of more than 45,000 vehicles and its instant-offer tool inside th
  name: CarMax in ChatGPT
  slug: chatgpt-app
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/carmax/plans/carmax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carmax-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carmax/rate-limits/carmax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carmax-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carmax/finops/carmax-finops.yml
  title: ''
  type: FinOps
  url: finops/carmax-finops.yml
- group: auth
  href: https://artifacts.apis.io/carmax/security/carmax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carmax-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/carmax/security/carmax-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/carmax-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.carmax.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/carmax/well-known/carmax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carmax-security.txt
- group: agent
  href: https://artifacts.apis.io/carmax/well-known/carmax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carmax-well-known.yml
- group: build
  href: https://artifacts.apis.io/carmax/packages/carmax-packages.yml
  title: ''
  type: Packages
  url: packages/carmax-packages.yml
- group: agent
  href: https://artifacts.apis.io/carmax/llms/carmax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carmax-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CarMax
- group: company
  title: ''
  type: Website
  url: https://www.carmax.com/
- group: other
  title: ''
  type: Stores
  url: https://www.carmax.com/stores
- group: other
  title: ''
  type: Cars
  url: https://www.carmax.com/cars
- group: other
  title: ''
  type: Finance
  url: https://www.carmax.com/car-financing
- group: other
  title: ''
  type: Sell Your Car
  url: https://www.carmax.com/sell-my-car
- group: company
  title: ''
  type: Engineering Blog
  url: https://medium.com/carmax-engineering-blog
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/carmax-engineering-blog
- group: company
  title: ''
  type: Careers
  url: https://careers.carmax.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.carmax.com/
- group: operate
  title: ''
  type: Support
  url: https://www.carmax.com/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carmax.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carmax.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carmax
- group: other
  title: ''
  type: X
  url: https://x.com/CarMax
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/CarMax
created: '2026-03-21'
description: 'CarMax (NYSE: KMX) is the largest retailer of used cars in the United States, operating an omnichannel business that spans brick-and-mortar stores, carmax.com online purchasing, home delivery, financing, appraisals, and trade-ins. CarMax does not publish a public developer portal, but its engineering organization operates an extensive internal API program built around distinct API roles (Data Access Layer, Business Logic Layer, Server-Driven UI, Backend for Frontend). Public-facing APIs documented by the CarMax Engineering Blog include a Store Locations API and a Vehicle Inventory API, and CarMax has publicly discussed a Server-Driven UI API that controls vehicle search filters across web and mobile. Partner and syndication integrations are handled case by case rather than through a self-service portal.'
finops:
- has_sources: true
  method: generated
  name: CarMax Finops
  primary_unit: ''
  service_category: Auto Retail / Vehicle Inventory
  slug: carmax-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carmax.png
layout: provider
mcp_servers:
- description: On 2026-02-27 CarMax became the first U.S. auto retailer with an app in the OpenAI ChatGPT App Store, putting its nationwide inventory of 45,000+ vehicles and its instant-offer tool inside the ChatGPT
  name: CarMax in ChatGPT
  slug: carmax-in-chatgpt
modified: '2026-09-05'
name: CarMax
nav: Providers
network: true
overview: 'CarMax is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Financing, Auto Retail, Appraisal, Automotive, and Omnichannel.


  CarMax''s developer surface includes engineering blog, support, and 24 more developer resources.'
plans:
- name: CarMax Plans Pricing
  plan_count: 0
  slug: carmax-plans-pricing
press:
- date: ''
  title: CarMax Partners with AI Technology Company UVeye ...
  url: https://media.carmax.com/press-releases/news-release/2023/CarMax-Partners-with-AI-Technology-Company-UVeye-on-Vehicle-Assessment-Technology-for-Wholesale-Vehicles/default.aspx
- date: ''
  title: CarMax Launches First-of-Its-Kind Car Shopping and ...
  url: https://media.carmax.com/press-releases/news-release/2026/CarMax-Launches-First-of-Its-Kind-Car-Shopping-and-Selling-Experience-in-ChatGPT-App-Store/default.aspx
- date: ''
  title: CarMax Launches AI-Powered Used Vehicle Shopping App
  url: https://www.linkedin.com/posts/autofinancenews_carmaxlauncheschatgpt-apptoenable-nationwide-activity-7435824109525204993-An4v
- date: ''
  title: CarMax aims to up its customer experience under new CEO
  url: https://www.constellationr.com/insights/news/carmax-aims-its-customer-experience-under-new-ceo
- date: ''
  title: CarMax Partners with UVeye to Automate Inspections at ...
  url: https://uveye.com/carmax-partners-with-uveye/
random_paper: 36
rate_limits:
- limit_count: 0
  name: CarMax Rate Limits
  slug: carmax-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 70.0
    operational_transparency: 14.3
  previous_composite: 16.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carmax/carmax-2026-06-20T174010.png
security:
- kind: domain-security
  name: CarMax Domain Security
  slug: carmax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CarMax Vulnerability Disclosure
  slug: carmax-vulnerability-disclosure
  summary_line: Hackerone
slug: carmax
tags:
- Auto Financing
- Auto Retail
- Appraisal
- Automotive
- Omnichannel
- Retail
- Server-Driven UI
- Used Cars
- Vehicle Inventory
- VIN Lookup
- Fortune 500
website: https://www.carmax.com/
---
