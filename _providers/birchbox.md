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
  url: https://www.birchbox.com
- group: company
  title: ''
  type: Blog
  url: https://www.birchbox.com/magazine
- group: start
  title: ''
  type: SignUp
  url: https://www.birchbox.com/subscriptions/monthly-box
- group: start
  title: ''
  type: Login
  url: https://www.birchbox.com/profile/subscriptions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.birchbox.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.birchbox.com/terms-conditions
- group: auth
  href: https://artifacts.apis.io/birchbox/security/birchbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birchbox-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/birchbox/terms/birchbox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/birchbox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/birchbox/privacy/birchbox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/birchbox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/birchbox/eligibility/birchbox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/birchbox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/birchbox/ai-preferences/birchbox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/birchbox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/birchbox/data-license/birchbox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/birchbox-data-license.yml
created: '2026-07-17'
description: Birchbox is a beauty and grooming subscription-box retailer that sends members a monthly assortment of personalized deluxe samples across skincare, makeup, haircare, and fragrance, then lets them purchase full-size versions of what they like in its online shop. Originally a New York startup and later acquired, the brand today runs a direct-to-consumer subscription and e-commerce storefront at birchbox.com. It was surfaced as a portfolio company of Slow Ventures and added to the API Evangelist network. No public developer program, API, or documentation surface was found during enrichment.
image: https://cdn.raster.app/birchbox/51LU9DtGI8?ixlib=js-3.6.0&height=630&width=1200&fm=jpg&q=100
layout: provider
modified: '2026-07-18'
name: birchbox
nav: Providers
network: true
overview: 'birchbox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Subscription, E-Commerce, and Retail.


  birchbox''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.1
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
screenshot: https://apis.io/screenshots/birchbox/birchbox-2026-07-25T203108.png
security:
- kind: domain-security
  name: birchbox Domain Security
  slug: birchbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: birchbox
tags:
- Company
- Beauty
- Subscription
- E-Commerce
- Retail
- Consumer
- Cosmetics
website: https://www.birchbox.com
---
