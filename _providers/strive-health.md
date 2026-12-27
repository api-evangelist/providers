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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/strive-health/security/strive-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strive-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strivehealth.com
- group: company
  title: ''
  type: Blog
  url: https://strivehealth.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://strivehealth.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strivehealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strivehealth.com/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/strive-health/terms/strive-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/strive-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/strive-health/privacy/strive-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/strive-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/strive-health/eligibility/strive-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/strive-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/strive-health/data-license/strive-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/strive-health-data-license.yml
created: '2026-07-17'
description: Strive Health is a Denver-based value-based kidney care company that partners with health systems, nephrologists, and payors to deliver comprehensive care for patients across the kidney disease spectrum, from chronic kidney disease (CKD) and end-stage kidney disease (ESKD) through dialysis and transplant. Its model combines Population Health care teams, Strive Care Partners (nephrologist-led services), Kidney Heroes nurse-practitioner care teams, and the CareMultiplier machine-learning platform for personalized, predictive treatment planning. Strive reports outcomes including higher optimal dialysis starts, reduced hospitalizations and readmissions, and increased home dialysis adoption. The company was surfaced as a portfolio company of NEA and Redpoint Ventures. As of this enrichment pass Strive Health publishes no public developer portal, API, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strive-health.png
layout: provider
modified: '2026-07-21'
name: Strive Health
nav: Providers
network: true
overview: 'Strive Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Kidney Care, Value-Based Care, and Healthcare.


  Strive Health''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.72
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strive-health/strive-health-2026-09-02T161017.png
security:
- kind: domain-security
  name: Strive Health Domain Security
  slug: strive-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: strive-health
tags:
- Company
- Digital Health
- Kidney Care
- Value-Based Care
- Healthcare
- Machine Learning
- Population Health
website: https://strivehealth.com
---
