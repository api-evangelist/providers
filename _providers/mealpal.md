---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/mealpal/security/mealpal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mealpal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mealpal.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mealpal.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mealpal.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.mealpal.com/faq
- group: commercial
  href: https://artifacts.apis.io/mealpal/terms/mealpal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mealpal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mealpal/privacy/mealpal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mealpal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mealpal/eligibility/mealpal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mealpal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mealpal/ai-preferences/mealpal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mealpal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mealpal/data-license/mealpal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mealpal-data-license.yml
created: '2026-07-17'
description: MealPal is a consumer meal subscription service that lets members reserve lunch or dinner from a rotating selection of local restaurants at a discounted, fixed membership price, ordering ahead through its iOS and Android apps to skip the line at pickup. The service is organized around its MealPass lunch/dinner subscription and MealFix offering, alongside a partner program that restaurants join to reach members. MealPal operates as a business-to-consumer mobile application and website and does not publish a public developer API, developer portal, or API documentation. This record was surfaced as a portfolio company of Bessemer Venture Partners and Menlo Ventures and is tracked in the API Evangelist network.
image: https://www.mealpal.com/icons/icon-512x512.png
layout: provider
modified: '2026-07-20'
name: MealPal
nav: Providers
network: true
overview: 'MealPal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food, Meal Subscription, and Restaurant.


  MealPal''s developer surface includes support and 9 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mealpal/mealpal-2026-08-07T172258.png
security:
- kind: domain-security
  name: MealPal Domain Security
  slug: mealpal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mealpal
tags:
- Company
- Consumer
- Food
- Meal Subscription
- Restaurant
- Mobile App
website: https://mealpal.com/
---
