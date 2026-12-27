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
  href: https://artifacts.apis.io/butternut-box/security/butternut-box-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/butternut-box-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://butternutbox.com/
- group: company
  title: ''
  type: Blog
  url: https://butternutbox.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.butternutbox.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://butternutbox.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.butternutbox.com/wizard/new
- group: start
  title: ''
  type: Login
  url: https://app.butternutbox.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://butternutbox.com/terms-and-conditions/2025
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://butternutbox.com/privacy-policy/2025
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ButternutBox
- group: company
  title: ''
  type: Careers
  url: https://butternutbox.com/careers
- group: other
  title: ''
  type: Sustainability
  url: https://butternutbox.com/sustainability
- group: auth
  title: ''
  type: Certification
  url: https://www.bcorporation.net/en-us/find-a-b-corp/company/butternut-box/
- group: agent
  href: https://artifacts.apis.io/butternut-box/llms/butternut-box-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/butternut-box-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/butternut-box-stock
- group: commercial
  href: https://artifacts.apis.io/butternut-box/terms/butternut-box-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/butternut-box-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/butternut-box/privacy/butternut-box-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/butternut-box-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/butternut-box/eligibility/butternut-box-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/butternut-box-eligibility.yml
created: '2026-08-02'
description: Butternut Box is a London-headquartered direct-to-consumer pet nutrition company that cooks and delivers fresh, gently-steamed dog food on a personalised subscription. Customers complete an online profiling wizard covering their dog's breed, age, weight, activity level and health needs, and Butternut Box calculates a portioned meal plan from human-quality meat and vegetables, batch-cooks it at low temperature, freezes it, and ships it on a recurring schedule. Founded in 2016 and certified as a B Corporation, the company operates nine locale storefronts covering the United Kingdom, Ireland, the Netherlands, Belgium (Dutch and French), Germany, Italy, Sweden and Denmark, and runs its own production facility alongside a React / React Native / Ruby on Rails engineering stack. Butternut Box publishes no public developer API, developer portal or machine-readable specification; its customer-facing surfaces are the marketing site, the subscription web app and the iOS/Android apps.
image: https://a.storyblok.com/f/339951/1200x630/18d721bbbe/butternut-box-open-graph-image.png
layout: provider
modified: '2026-08-02'
name: Butternut Box
nav: Providers
network: true
overview: 'Butternut Box is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Care, Pet Food, Direct to Consumer, and Subscription.


  Butternut Box''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.4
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
screenshot: https://apis.io/screenshots/butternut-box/butternut-box-2026-08-07T162848.png
security:
- kind: domain-security
  name: Butternut Box Domain Security
  slug: butternut-box-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: butternut-box
tags:
- Company
- Pet Care
- Pet Food
- Direct to Consumer
- Subscription
- E-Commerce
- Food and Beverage
- Consumer Goods
- United Kingdom
website: https://butternutbox.com/
---
