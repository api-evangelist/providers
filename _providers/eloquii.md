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
- group: other
  title: Walmart
  type: ParentCompany
  url: https://apis.io/providers/walmart/
- group: company
  title: ''
  type: Website
  url: https://eloquii.com
- group: operate
  title: ''
  type: Support
  url: https://www.eloquii.com/help-page
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eloquii.com/c/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eloquii.com/c/terms-of-use-ca.html
- group: start
  title: ''
  type: SignUp
  url: https://www.eloquii.com/my-account
- group: auth
  href: https://artifacts.apis.io/eloquii/security/eloquii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eloquii-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/eloquii/terms/eloquii-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eloquii-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eloquii/privacy/eloquii-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eloquii-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eloquii/eligibility/eloquii-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eloquii-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eloquii/data-license/eloquii-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eloquii-data-license.yml
created: '2026-07-17'
description: ELOQUII is a plus-size women's fashion retailer offering trend-driven, fashion-forward apparel and accessories in sizes 14 through 32, including dresses, workwear, outerwear, denim, and occasion wear with frequent seasonal collection refreshes. Known for its fit-obsessed design and inclusive sizing, the brand operates a direct-to-consumer ecommerce storefront at eloquii.com alongside select retail locations. ELOQUII was founded as a plus-size line, acquired by Walmart in 2018, and is now part of FullBeauty Brands. It was surfaced as a 500 Global portfolio company and added to the API Evangelist network; it publishes a consumer ecommerce experience but no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eloquii.png
layout: provider
modified: '2026-07-19'
name: Eloquii
nav: Providers
network: true
overview: 'Eloquii is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Fashion, and Apparel.


  Eloquii''s developer surface includes support, signup flow, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eloquii/eloquii-2026-07-25T213209.png
security:
- kind: domain-security
  name: Eloquii Domain Security
  slug: eloquii-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: eloquii
tags:
- Company
- Retail
- E-Commerce
- Fashion
- Apparel
- Plus-Size
- Direct to Consumer
- Consumer
website: https://eloquii.com
---
