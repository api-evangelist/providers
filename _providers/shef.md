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
  url: https://shef.com
- group: operate
  title: ''
  type: Support
  url: https://help.shef.com
- group: start
  title: ''
  type: SignUp
  url: https://shef.com/become-a-shef
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shef.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shef.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://shef.com/careers
- group: auth
  href: https://artifacts.apis.io/shef/security/shef-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shef-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shef/terms/shef-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shef-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shef/privacy/shef-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shef-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shef/eligibility/shef-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shef-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shef/ai-preferences/shef-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shef-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shef/data-license/shef-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shef-data-license.yml
created: '2026-07-17'
description: Shef is a consumer marketplace for homemade food, connecting home cooks and chefs with nearby customers who order freshly prepared, culturally diverse meals delivered to their door. Cooks build a menu, take orders, and ship weekly; eaters browse local shefs, order meals, and reheat at home. The company operates a business-to-consumer web and mobile ordering experience and does not publish a public developer API, documentation portal, SDKs, or webhook surface. This API Evangelist profile was created as a lead from venture-capital portfolio data and enriched via live web and DNS/TLS probing; the honest result of that pass is that Shef exposes no public API artifacts, only a consumer storefront and standard company pages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shef.png
layout: provider
modified: '2026-07-21'
name: Shef
nav: Providers
network: true
overview: 'Shef is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Marketplace, Homemade Food, and Consumer.


  Shef''s developer surface includes support, signup flow, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.8
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shef Domain Security
  slug: shef-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: shef
tags:
- Company
- Food Delivery
- Marketplace
- Homemade Food
- Consumer
- Food Tech
- Local Commerce
website: https://shef.com
---
