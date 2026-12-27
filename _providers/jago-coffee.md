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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/jago-coffee/security/jago-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jago-coffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jagocoffee.com
- group: company
  title: ''
  type: Blog
  url: https://jagocoffee.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jagocoffee.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jagocoffee.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@jagocoffee.com
- group: commercial
  href: https://artifacts.apis.io/jago-coffee/terms/jago-coffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jago-coffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jago-coffee/privacy/jago-coffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jago-coffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jago-coffee/eligibility/jago-coffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jago-coffee-eligibility.yml
created: '2026-07-17'
description: Jago Coffee is an Indonesian mobile coffee company operating a fleet of electric-vehicle coffee carts ("Jagoans") that bring freshly brewed specialty coffee, tea, and seasonal drinks directly to neighborhoods across Indonesia. Billing itself as the "#1 Cafe on Wheels," Jago lets customers order through its mobile app with no delivery fees or order minimums, paying with GoPay or OVO digital wallets, using Arabica beans sourced directly from local Indonesian farmers. Backed by 500 Global, the company is tracked in the API Evangelist network as a consumer coffee-delivery business; as of this enrichment pass it publishes no public API, developer portal, or SDK.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jago-coffee.png
layout: provider
modified: '2026-07-19'
name: Jago Coffee
nav: Providers
network: true
overview: 'Jago Coffee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Food and Beverage, Delivery, and Mobile App.


  Jago Coffee''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jago-coffee/jago-coffee-2026-07-25T223038.png
security:
- kind: domain-security
  name: Jago Coffee Domain Security
  slug: jago-coffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jago-coffee
tags:
- Company
- Coffee
- Food and Beverage
- Delivery
- Mobile App
- Indonesia
- Consumer
- Retail
website: https://jagocoffee.com
---
