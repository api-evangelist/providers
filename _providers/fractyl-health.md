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
  href: https://artifacts.apis.io/fractyl-health/security/fractyl-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fractyl-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fractyl.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fractyl.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fractyl.com/privacy-cookie-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.fractyl.com/contact/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.fractyl.com/
- group: commercial
  href: https://artifacts.apis.io/fractyl-health/terms/fractyl-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fractyl-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fractyl-health/privacy/fractyl-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fractyl-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fractyl-health/eligibility/fractyl-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fractyl-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fractyl-health/ai-preferences/fractyl-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fractyl-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fractyl-health/data-license/fractyl-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fractyl-health-data-license.yml
created: '2026-07-17'
description: 'Fractyl Health, Inc. (Nasdaq: GUTS) is a clinical-stage metabolic therapeutics company developing treatments that target the root causes of type 2 diabetes and obesity rather than managing symptoms. Its lead product, Revita, is an outpatient endoscopic procedure that resurfaces the duodenal lining to address a driver of metabolic disease, and Rejuva is an early-stage pancreatic islet-cell gene therapy platform designed for durable, one-time metabolic remission. The company is headquartered in Massachusetts and backed by Bessemer Venture Partners and General Catalyst. Fractyl publishes no public developer API, SDK, or developer portal; this API Evangelist profile tracks its corporate, product, and investor web presence.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fractyl-health.png
layout: provider
modified: '2026-07-19'
name: Fractyl Health
nav: Providers
network: true
overview: 'Fractyl Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Metabolic Therapeutics, and Type 2 Diabetes.


  Fractyl Health''s developer surface includes support and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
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
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/fractyl-health/fractyl-health-2026-07-25T215102.png
security:
- kind: domain-security
  name: Fractyl Health Domain Security
  slug: fractyl-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fractyl-health
tags:
- Company
- Healthcare
- Biotechnology
- Metabolic Therapeutics
- Type 2 Diabetes
- Obesity
- Gene Therapy
- Medical Devices
website: https://www.fractyl.com/
---
