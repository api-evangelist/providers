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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Home Chef meal kit service
  name: Home Chef API
  slug: home-chef-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/home-chef/well-known/home-chef-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/home-chef-well-known.yml
- group: other
  href: https://artifacts.apis.io/home-chef/hosts/home-chef-hosts.yml
  title: ''
  type: Hosts
  url: hosts/home-chef-hosts.yml
- group: other
  href: https://artifacts.apis.io/home-chef/vendors/home-chef-vendors.yml
  title: ''
  type: Vendors
  url: vendors/home-chef-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.homechef.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.homechef.com/signup/intro/standard
- group: company
  title: ''
  type: Newsroom
  url: https://www.homechef.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homechef
- group: auth
  href: https://artifacts.apis.io/home-chef/security/home-chef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/home-chef-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.homechef.com
- group: company
  title: ''
  type: About
  url: https://www.homechef.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homechef.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homechef.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.homechef.com/hc
- group: company
  title: ''
  type: Blog
  url: https://www.homechef.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.homechef.com/careers
created: '2026-12-03'
description: Home Chef is a meal‑kit delivery service that provides fresh, pre‑portioned ingredients and easy‑to‑follow recipes, enabling home cooks to prepare restaurant‑quality meals in about 30 minutes. Founded in 2013, the company offers a rotating weekly menu with a variety of dishes, catering to different dietary preferences and skill levels. Customers select meals online, receive them at their doorstep, and can customize servings. Home Chef also supplies kitchen tools, offers a “Fresh and Easy” line of pre‑prepared meals, and provides a subscription model with flexible plans and free shipping on the first box.
image: https://asset.homechef.com/cards/fb.jpg
layout: provider
modified: '2026-12-03'
name: Home Chef
nav: Providers
network: true
overview: 'Home Chef is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Meal Kit Delivery, Home Cooking, Subscription Food, Fresh Ingredients, and Convenient Meals.


  Home Chef''s developer surface includes signup flow, support, engineering blog, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/home-chef/home-chef-2026-12-08T214855.png
security:
- kind: domain-security
  name: Home Chef Domain Security
  slug: home-chef-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: home-chef
tags:
- Meal Kit Delivery
- Home Cooking
- Subscription Food
- Fresh Ingredients
- Convenient Meals
website: https://www.homechef.com
---
