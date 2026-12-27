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
  href: https://artifacts.apis.io/cookunity/security/cookunity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookunity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cookunity.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cookunity.com/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://www.cookunity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.cookunity.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.cookunity.com/api/auth/login?countryCode=US
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cookunity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cookunity.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/cookunity/llms/cookunity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cookunity-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cookunity/terms/cookunity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cookunity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cookunity/privacy/cookunity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cookunity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cookunity/eligibility/cookunity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cookunity-eligibility.yml
created: '2026-07-17'
description: CookUnity is the first chef-to-consumer meal marketplace, connecting award-winning chefs with food lovers nationwide. Chefs craft restaurant-quality meals in local kitchens and deliver them fresh, ready to heat in two minutes, with more than 300 rotating dishes spanning a wide range of cuisines and dietary options (keto, vegan, paleo, high-protein, gluten-free and more). Subscribers choose four to sixteen meals per week on a flexible weekly plan. The company also runs a chef marketplace onboarding culinary entrepreneurs, a CookUnity for Business program for corporate, healthcare and education clients, and gift cards. CookUnity is a consumer brand and does not publish a public developer API; this profile tracks its public web, identity, and domain-security surface. It was surfaced as a portfolio company of General Catalyst and Insight Partners.
image: https://static.cookunity.com/growth/media/cui-default.jpg
layout: provider
modified: '2026-07-18'
name: Cookunity
nav: Providers
network: true
overview: 'Cookunity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meal Delivery, Food, Marketplace, and Subscription.


  Cookunity''s developer surface includes getting-started guide, engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/cookunity/cookunity-2026-07-25T210401.png
security:
- kind: domain-security
  name: Cookunity Domain Security
  slug: cookunity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cookunity
tags:
- Company
- Meal Delivery
- Food
- Marketplace
- Subscription
- Consumer
- Chef Marketplace
- Meal Kit
website: https://www.cookunity.com/
---
