---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Zippin Gateway is Zippin's integration/API framework for its checkout-free store platform — the surface retailers and partners use to connect payment gateways, loyalty and gift providers, campus c
  name: Zippin Gateway
  slug: zippin-gateway
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/zippin/security/zippin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zippin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getzippin.com/
- group: company
  title: ''
  type: About
  url: https://www.getzippin.com/about
- group: operate
  title: ''
  type: Support
  url: https://support.getzippin.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.getzippin.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.getzippin.com/blog/rss.xml
- group: start
  title: ''
  type: Login
  url: https://dashboard.getzippin.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getzippin.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getzippin.com/en/retailer-terms
- group: company
  title: ''
  type: Partners
  url: https://www.getzippin.com/partners
- group: company
  title: ''
  type: Careers
  url: https://www.getzippin.com/careers
- group: other
  title: ''
  type: CaseStudies
  url: https://www.getzippin.com/whitepapers
- group: company
  title: ''
  type: Newsroom
  url: https://www.getzippin.com/press-and-resources
- group: commercial
  href: https://artifacts.apis.io/zippin/plans/zippin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zippin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zippin/rate-limits/zippin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zippin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zippin/lifecycle/zippin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zippin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zippin/conventions/zippin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zippin-conventions.yml
- group: build
  href: https://artifacts.apis.io/zippin/packages/zippin-packages.yml
  title: ''
  type: Packages
  url: packages/zippin-packages.yml
- group: agent
  href: https://artifacts.apis.io/zippin/llms/zippin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zippin-llms.txt
- group: commercial
  href: https://artifacts.apis.io/zippin/terms/zippin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zippin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zippin/privacy/zippin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zippin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zippin/eligibility/zippin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zippin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zippin/data-license/zippin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zippin-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: Zippin markets the "Zippin Gateway" API framework but publishes no developer portal, no API reference and no machine-readable contract anywhere; the live host api.getzippin.com answers every path under /v1 — including paths that cannot exist — with an HTTP 401 authentication_error, and the only public description of the API is a single retailer help-center article saying it is "a standard rest API with a nested JSON payload".
  evidence:
  - status: 401
    url: https://api.getzippin.com/v1
  - status: 404
    url: https://api.getzippin.com/openapi.json
  - status: 401
    url: https://api.getzippin.com/v1/zippin-negative-control-7f3ab91c
  - status: 403
    url: https://support.getzippin.com/hc/en-us/articles/14978971623828-Reports-Dashboard-and-API-pulls
  - status: 200
    url: https://support.getzippin.com/api/v2/help_center/en-us/articles/14978971623828.json
  reason: customer-only-docs
  state: gated
created: '2026-09-05'
description: Zippin (vCognition Technologies Inc.) builds a checkout-free, cashierless retail platform that uses computer vision, sensor fusion and machine learning to let shoppers enter a store with an app, credit card or campus credential, take what they want and leave without a checkout line. The company sells store formats including the Zippin Retrofit, Zippin Lane, Zippin Walk-Up, Micromarket Lite and Zippin Outdoors, and operates in stadiums, arenas, airports, hotels, theme parks, college campuses and convenience retail. Its integration surface is the Zippin Gateway, an API framework the company says connects the platform to more than 25 third-party systems — payment gateways, loyalty and gift programs, campus card providers, inventory systems, POS and self-service beverage hardware — alongside a Store Dashboard whose Reports Dashboard data can also be pulled through a REST API with nested JSON payloads. Founded by veterans of Amazon and SRI, Zippin is headquartered in San Francisco.
image: https://www.getzippin.com/hs-fs/hubfs/zippinlogocolor-266x68.png
layout: provider
modified: '2026-09-05'
name: Zippin
nav: Providers
network: true
overview: 'Zippin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Retail Technology, Checkout-Free, and Cashierless.


  Zippin''s developer surface includes support, engineering blog, and 21 more developer resources.'
plans:
- name: Zippin Plans Pricing
  plan_count: 0
  slug: zippin-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Zippin Rate Limits
  slug: zippin-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 19.5
      score: 8.3
      weight: 0.15
    base: 18.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zippin/zippin-2026-10-11T195129.png
security:
- kind: domain-security
  name: Zippin Domain Security
  slug: zippin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zippin
tags:
- Company
- Retail
- Retail Technology
- Checkout-Free
- Cashierless
- Computer Vision
- Artificial Intelligence
- Machine Learning
- Point-of-Sale
- Payments
- Loyalty
- Inventory
- Sports Venues
- Airports
- Higher Education
website: https://www.getzippin.com/
---
