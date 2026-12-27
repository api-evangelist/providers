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
  url: https://shopcuup.com/
- group: auth
  href: https://artifacts.apis.io/cuup-inc/security/cuup-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuup-inc-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://shopcuup.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopcuup.com/c/terms-of-use-ca.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopcuup.com/c/privacy-policy.html
- group: start
  title: ''
  type: Login
  url: https://shopcuup.com/my-account
- group: commercial
  href: https://artifacts.apis.io/cuup-inc/terms/cuup-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuup-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuup-inc/privacy/cuup-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuup-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuup-inc/eligibility/cuup-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuup-inc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cuup-inc/data-license/cuup-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuup-inc-data-license.yml
created: '2026-07-17'
description: CUUP, Inc. is a New York City-based direct-to-consumer intimates brand founded in 2018 by Abby Morgan and Kearnon O'Molony, offering precision-fit bras, underwear, loungewear, apparel, and swim across an extended range of cup and band sizes sold through its shopcuup.com online store. Backed by Insight Partners and Forerunner Ventures, CUUP was acquired by FULLBEAUTY Brands in July 2023 and now runs on the FULLBEAUTY commerce platform. As a consumer retail company it exposes no public developer API; this API Evangelist profile captures its public web presence, domain security posture, and commercial policy pages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cuup-inc.png
layout: provider
modified: '2026-07-18'
name: CUUP
nav: Providers
network: true
overview: 'CUUP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Apparel.


  CUUP''s developer surface includes support and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/cuup-inc/cuup-inc-2026-07-25T211014.png
security:
- kind: domain-security
  name: CUUP Domain Security
  slug: cuup-inc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cuup-inc
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Apparel
- Intimates
- Direct to Consumer
- Fashion
website: https://shopcuup.com/
---
