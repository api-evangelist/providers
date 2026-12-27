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
- group: company
  title: ''
  type: Website
  url: https://www.linasmatkasse.se/
- group: company
  title: ''
  type: Blog
  url: https://www.linasmatkasse.se/blogg
- group: operate
  title: ''
  type: Support
  url: https://www.linasmatkasse.se/kundservice
- group: start
  title: ''
  type: SignUp
  url: https://www.linasmatkasse.se/logga-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linasmatkasse.se/villkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linasmatkasse.se/integritetspolicy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cheffelo
- group: agent
  href: https://artifacts.apis.io/linas-matkasse/llms/linas-matkasse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linas-matkasse-llms.txt
- group: build
  href: https://artifacts.apis.io/linas-matkasse/packages/linas-matkasse-packages.yml
  title: ''
  type: Packages
  url: packages/linas-matkasse-packages.yml
- group: auth
  href: https://artifacts.apis.io/linas-matkasse/security/linas-matkasse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linas-matkasse-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/linas-matkasse/terms/linas-matkasse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linas-matkasse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linas-matkasse/privacy/linas-matkasse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linas-matkasse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linas-matkasse/eligibility/linas-matkasse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linas-matkasse-eligibility.yml
created: '2026-07-17'
description: Linas Matkasse is a Swedish meal-kit subscription service that delivers pre-portioned ingredients and nutritionally calculated recipes to customers' homes each week. Customers pick from more than 150 weekly recipes across concepts such as Chef's Choice, Family Favorites, Quick & Easy, Calorie-Smart, Vegetarian, Gluten-Free and Lactose-Free, and can change their selection until Tuesday night before a Saturday-to-Monday delivery. The brand is operated by Cheffelo, a Scandinavian meal-kit group listed on Nasdaq First North Growth Market that also runs Godtlevert in Norway and RetNemt in Denmark and delivers roughly 17 million meals a year. Linas Matkasse runs a consumer subscription e-commerce storefront and a "Mina Sidor" customer account area; it publishes no public developer portal, API documentation, or SDKs.
image: https://www.linasmatkasse.se/images/og-image.jpg
layout: provider
modified: '2026-07-19'
name: Linas Matkasse
nav: Providers
network: true
overview: 'Linas Matkasse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food and Beverage, E-Commerce, and Subscription.


  Linas Matkasse''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 14.6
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
screenshot: https://apis.io/screenshots/linas-matkasse/linas-matkasse-2026-07-25T225218.png
security:
- kind: domain-security
  name: Linas Matkasse Domain Security
  slug: linas-matkasse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linas-matkasse
tags:
- Company
- Consumer
- Food and Beverage
- E-Commerce
- Subscription
- Meal Kit
- Grocery Delivery
- Sweden
- Scandinavia
website: https://www.linasmatkasse.se/
---
