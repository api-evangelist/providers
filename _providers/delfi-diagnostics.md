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
  href: https://artifacts.apis.io/delfi-diagnostics/security/delfi-diagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delfi-diagnostics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://delfidiagnostics.com
- group: company
  title: ''
  type: About
  url: https://delfidiagnostics.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://delfidiagnostics.com/about-us/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://delfidiagnostics.com/about-us/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://delfidiagnostics.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://delfidiagnostics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://delfidiagnostics.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/delfi-diagnostics/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCv7e-20ef3HAJ4urkQ3porw
- group: commercial
  href: https://artifacts.apis.io/delfi-diagnostics/terms/delfi-diagnostics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delfi-diagnostics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delfi-diagnostics/privacy/delfi-diagnostics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delfi-diagnostics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delfi-diagnostics/eligibility/delfi-diagnostics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delfi-diagnostics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/delfi-diagnostics/ai-preferences/delfi-diagnostics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/delfi-diagnostics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/delfi-diagnostics/data-license/delfi-diagnostics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/delfi-diagnostics-data-license.yml
created: '2026-07-17'
description: DELFI Diagnostics is a precision oncology company, founded in 2019 and built on research from the Johns Hopkins Kimmel Cancer Center, that combines machine learning with genome-wide analysis of cell-free DNA fragmentation patterns (an approach it calls DNA fragmentomics, or "fragmentomes") to develop accessible, blood-based cancer screening and treatment-monitoring tests. Its first commercial product, FirstLook Lung, is a laboratory-developed liquid biopsy screening test for lung cancer that runs from a simple blood draw and reports a high negative predictive value; the company also offers DELFI-TF for treatment monitoring and partners with health systems and pharmaceutical researchers. DELFI operates a CLIA laboratory and is headquartered in Palo Alto, California. This profile tracks the company in the API Evangelist network; DELFI publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/delfi-diagnostics.png
layout: provider
modified: '2026-07-18'
name: Delfi Diagnostics
nav: Providers
network: true
overview: 'Delfi Diagnostics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Precision Oncology, Liquid Biopsy, and Cancer Screening.


  Delfi Diagnostics'' developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/delfi-diagnostics/delfi-diagnostics-2026-07-25T211645.png
security:
- kind: domain-security
  name: Delfi Diagnostics Domain Security
  slug: delfi-diagnostics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: delfi-diagnostics
tags:
- Company
- Diagnostics
- Precision Oncology
- Liquid Biopsy
- Cancer Screening
- Genomics
- Machine Learning
- Healthcare
website: https://delfidiagnostics.com
---
