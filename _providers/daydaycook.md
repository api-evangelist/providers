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
  href: https://artifacts.apis.io/daydaycook/security/daydaycook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daydaycook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.daydaycook.com/en
- group: company
  title: ''
  type: Blog
  url: https://www.daydaycook.com/en/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daydaycook.com/en/privacy-and-terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daydaycook.com/en/privacy-and-terms
- group: commercial
  href: https://artifacts.apis.io/daydaycook/terms/daydaycook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daydaycook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daydaycook/privacy/daydaycook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daydaycook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daydaycook/eligibility/daydaycook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daydaycook-eligibility.yml
created: '2026-07-17'
description: DayDayCook is a home-cooking content-to-commerce platform founded in Hong Kong that publishes recipes, cooking videos, and food storytelling (its "Taste & Tales" blog) alongside a direct-to-consumer shop selling its own branded sauces, ingredients, and prepared foods under the tagline "Easy Cooking, Festive Flavours." The business pairs a culinary media audience with a consumer-packaged-goods and e-commerce operation. It is a portfolio company of 500 Global and is tracked in the API Evangelist network. As of this enrichment pass DayDayCook publishes a consumer web presence and online shop but exposes no public developer API, developer portal, or machine-readable API specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/daydaycook.png
layout: provider
modified: '2026-07-18'
name: DayDayCook
nav: Providers
network: true
overview: 'DayDayCook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Recipes, Cooking, and Media.


  DayDayCook''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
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
screenshot: https://apis.io/screenshots/daydaycook/daydaycook-2026-07-25T211440.png
security:
- kind: domain-security
  name: DayDayCook Domain Security
  slug: daydaycook-domain-security
  summary_line: TLSv1.3 · HSTS
slug: daydaycook
tags:
- Company
- Food
- Recipes
- Cooking
- Media
- Content
- Consumer
- E-Commerce
website: https://www.daydaycook.com/en
---
