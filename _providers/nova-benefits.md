---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Blog
  url: https://www.novabenefits.com/blog
- group: auth
  href: https://artifacts.apis.io/nova-benefits/security/nova-benefits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nova-benefits-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nova-benefits/conformance/nova-benefits-conformance.yml
  title: ''
  type: Compliance
  url: conformance/nova-benefits-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://novabenefits.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.getnovaapp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novabenefits.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novabenefits.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.novabenefits.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/nova-benefits/terms/nova-benefits-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nova-benefits-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nova-benefits/privacy/nova-benefits-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nova-benefits-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nova-benefits/eligibility/nova-benefits-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nova-benefits-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nova-benefits/data-license/nova-benefits-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nova-benefits-data-license.yml
created: '2026-07-17'
description: Nova Benefits is an India-based employee health and benefits platform that provides group health insurance, super top-up plans, and COVID-19 cover alongside wellness services such as telehealth consultations, mental-wellness support, fitness programs, maternity benefits, and annual health, dental and vision checkups. It gives HR teams an employer dashboard for administering benefits and managing claims, and gives employees web and mobile (iOS/Android) apps to view coverage, book consultations, and file and track claims. The company reports serving 500+ companies covering 200,000+ employees, is ISO 27001:2022 certified and SOC 2 Type II compliant, and operates as an IRDAI-regulated insurance broker. Nova Benefits publishes no public API or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nova-benefits.png
layout: provider
modified: '2026-10-06'
name: Nova Benefits
nav: Providers
network: true
overview: 'Nova Benefits is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Insurance, Employee Benefits, and Health Insurance.


  Nova Benefits'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 13.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nova-benefits/nova-benefits-2026-08-07T185602.png
security:
- kind: domain-security
  name: Nova Benefits Domain Security
  slug: nova-benefits-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nova-benefits
tags:
- Company
- Healthcare
- Insurance
- Employee Benefits
- Health Insurance
- Wellness
- Insurtech
- India
website: https://novabenefits.com/
---
