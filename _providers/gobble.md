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
  href: https://artifacts.apis.io/gobble/security/gobble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gobble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gobble.com
- group: company
  title: ''
  type: Blog
  url: https://www.gobble.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.gobble.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gobble.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://app.gobble.com/signup/registrations/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gobble.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gobble.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.gobble.com/careers
- group: commercial
  href: https://artifacts.apis.io/gobble/terms/gobble-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gobble-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gobble/privacy/gobble-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gobble-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gobble/eligibility/gobble-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gobble-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gobble/ai-preferences/gobble-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gobble-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gobble/data-license/gobble-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gobble-data-license.yml
created: '2026-07-17'
description: Gobble is a meal-kit delivery service that ships chef-prepped dinner kits designed to be cooked in about fifteen minutes, marketed as "restaurant-level delicious in minutes." The company preps and portions seasonal ingredients before shipping them in refrigerated boxes to customers' doorsteps, and offers three flexible subscription plans - Classic, Lean & Clean (650 calories or less, low carb, lean proteins), and Vegetarian - with no long-term commitment. Backed by Andreessen Horowitz (a16z), Gobble operates a direct-to-consumer subscription business and does not currently publish a public developer program, API, or developer documentation. This profile captures its public web presence for the API Evangelist network.
image: https://www.gobble.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Gobble
nav: Providers
network: true
overview: 'Gobble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meal Kit, Food Delivery, Subscription, and Direct to Consumer.


  Gobble''s developer surface includes engineering blog, support, pricing, signup flow, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gobble/gobble-2026-07-25T220008.png
security:
- kind: domain-security
  name: Gobble Domain Security
  slug: gobble-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gobble
tags:
- Company
- Meal Kit
- Food Delivery
- Subscription
- Direct to Consumer
- Consumer
- E-Commerce
website: https://www.gobble.com
---
