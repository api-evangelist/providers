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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://calo.app
- group: commercial
  title: ''
  type: Pricing
  url: https://calo.app/en/plans-and-packages
- group: company
  title: ''
  type: Blog
  url: https://calo.app/en/blog
- group: start
  title: ''
  type: Login
  url: https://my.calo.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calo.app/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calo.app/privacy-policy
- group: build
  href: https://artifacts.apis.io/calo/packages/calo-packages.yml
  title: ''
  type: Packages
  url: packages/calo-packages.yml
- group: auth
  href: https://artifacts.apis.io/calo/security/calo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/calo/terms/calo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calo/privacy/calo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calo/eligibility/calo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calo/ai-preferences/calo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calo/data-license/calo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calo-data-license.yml
created: '2026-07-17'
description: Calo is a food-tech company founded in Bahrain in 2019 that operates a personalized meal-subscription and delivery service. Nutritionist-designed, chef-prepared meals are portioned to each customer's health goals and lifestyle, with 80+ new meal options rotated weekly and flexible pause/cancel anytime. Built by chefs, nutritionists, and software engineers around proprietary nutritional algorithms, Calo has expanded to seven markets across the GCC and beyond (Saudi Arabia, United Arab Emirates, Kuwait, Qatar, Bahrain, and Oman), ordered through its consumer apps. Calo is backed by 500 Global. It is a consumer-facing product with no public developer API or documented client SDKs.
image: https://api-blog.calo.app/wp-content/uploads/2023/11/calo-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.calo.app over HTTP.
  name: Calo MCP Server
  slug: calo
modified: '2026-07-18'
name: Calo
nav: Providers
network: true
overview: 'Calo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Meal Delivery, Meal Plans, and Nutrition.


  Calo''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calo/calo-2026-07-25T204244.png
security:
- kind: domain-security
  name: Calo Domain Security
  slug: calo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: calo
tags:
- Company
- Food
- Meal Delivery
- Meal Plans
- Nutrition
- Health
- Subscription
- Food Tech
website: https://calo.app
---
