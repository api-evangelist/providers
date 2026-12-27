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
  url: https://www.mirvie.com
- group: company
  title: ''
  type: Blog
  url: https://www.mirvie.com/mirvie-media-releases
- group: operate
  title: ''
  type: Support
  url: https://www.mirvie.com/get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mirvie.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mirvie.com/terms-of-service
- group: auth
  href: https://artifacts.apis.io/mirvie/security/mirvie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirvie-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mirvie/terms/mirvie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mirvie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mirvie/privacy/mirvie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mirvie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mirvie/eligibility/mirvie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mirvie-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mirvie/data-license/mirvie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mirvie-data-license.yml
created: '2026-07-17'
description: Mirvie is a clinical-stage women's health company founded in 2018 and based in South San Francisco, California, pioneering the early prediction of pregnancy complications. Its proprietary RNA platform uses a simple maternal blood test and machine learning to read tens of thousands of molecular messages from mother, baby, and placenta, revealing the underlying biology of each pregnancy months before symptoms appear. Mirvie's first product, the Encompass preeclampsia test, pairs a novel blood test that predicts personalized preeclampsia risk with a preventive care plan and received FDA Breakthrough Device designation. The company is backed by General Catalyst, GV, Mayfield, Khosla Ventures, Foresite Capital, and Decheng Capital. Mirvie operates consumer and clinical web properties (mirvie.com and encompasstest.com) but publishes no public developer API; this profile captures its identity and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mirvie.png
layout: provider
modified: '2026-07-20'
name: Mirvie
nav: Providers
network: true
overview: 'Mirvie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Women''s Health, Prenatal, and Pregnancy.


  Mirvie''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 11.2
  provenance: null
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
screenshot: https://apis.io/screenshots/mirvie/mirvie-2026-08-07T183731.png
security:
- kind: domain-security
  name: Mirvie Domain Security
  slug: mirvie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mirvie
tags:
- Company
- Healthcare
- Women's Health
- Prenatal
- Pregnancy
- Diagnostics
- Biotechnology
- RNA
- Preeclampsia
website: https://www.mirvie.com
---
