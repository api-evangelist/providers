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
  href: https://artifacts.apis.io/cubesmart/security/cubesmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubesmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cubesmart.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.cubesmart.com/about-us
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.cubesmart.com/
- group: other
  title: ''
  type: Locations
  url: https://www.cubesmart.com/self-storage-locations.html
- group: company
  title: ''
  type: Blog
  url: https://www.cubesmart.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cubesmart.com/blog/feed/
- group: company
  title: ''
  type: Careers
  url: https://careers.cubesmart.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cubesmart
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CubeSmart
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/CubeSmart
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cubesmart
- group: other
  title: ''
  type: MobileAppIOS
  url: https://apps.apple.com/us/app/cubesmart/id1041206894
- group: other
  title: ''
  type: MobileAppAndroid
  url: https://play.google.com/store/apps/details?id=com.cubesmart.android
- group: other
  title: ''
  type: ThirdPartyManagement
  url: https://www.cubesmart.com/self-storage-management.html
- group: operate
  title: ''
  type: Support
  url: https://www.cubesmart.com/customer-service.html
- group: operate
  title: ''
  type: ContactUs
  url: https://www.cubesmart.com/contact-us.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cubesmart.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cubesmart.com/terms-of-service.html
- group: other
  title: ''
  type: AccessibilityStatement
  url: https://www.cubesmart.com/accessibility.html
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/CubeSmart
created: '2026-05-23'
description: CubeSmart (NYSE CUBE) is a self-administered and self-managed real estate investment trust (REIT) and the third-largest owner and operator of self-storage properties in the United States. As of December 31, 2024 the company owns 631 self-storage properties across 25 states and Washington DC, containing approximately 45.8 million rentable square feet, and operates a third-party management platform that pushes the total managed network well past 1,300 properties. Headquartered in Malvern, Pennsylvania, CubeSmart originated as U-Store-It Trust (founded July 2004, IPO October 2004) and rebranded to CubeSmart on September 14, 2011. The company is a component of the S&P 400. CubeSmart does not publish a public developer API, OpenAPI specification, SDK, or developer portal — its public technology footprint is limited to the consumer cubesmart.com booking/account site and the CubeSmart mobile apps for iOS and Android.
image: https://www.cubesmart.com/favicon.ico
layout: provider
modified: '2026-05-23'
name: CubeSmart
nav: Providers
network: true
overview: 'CubeSmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Self Storage, Real Estate, REIT, Storage, and Third-Party Management.


  CubeSmart''s developer surface includes engineering blog, GitHub presence, support, and 18 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cubesmart/cubesmart-2026-10-11T184700.png
security:
- kind: domain-security
  name: CubeSmart Domain Security
  slug: cubesmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cubesmart
tags:
- Self Storage
- Real Estate
- REIT
- Storage
- Third-Party Management
website: https://www.cubesmart.com
---
