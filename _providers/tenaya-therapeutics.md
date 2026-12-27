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
  url: https://www.tenayatherapeutics.com
- group: company
  title: ''
  type: Blog
  url: https://investors.tenayatherapeutics.com/news-events/news-releases
- group: operate
  title: ''
  type: Support
  url: https://www.tenayatherapeutics.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tenayatherapeutics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tenayatherapeutics.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/tenaya-therapeutics/security/tenaya-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenaya-therapeutics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tenaya-therapeutics/terms/tenaya-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tenaya-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tenaya-therapeutics/privacy/tenaya-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenaya-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tenaya-therapeutics/eligibility/tenaya-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tenaya-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tenaya-therapeutics/data-license/tenaya-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tenaya-therapeutics-data-license.yml
created: '2026-07-17'
description: Tenaya Therapeutics is a clinical-stage biotechnology company headquartered in South San Francisco, California, focused on discovering, designing, developing, and delivering potentially curative gene therapies and precision medicines that address the underlying drivers of heart disease. Its clinical pipeline includes TN-201, an AAV-based gene therapy for MYBPC3-associated hypertrophic cardiomyopathy (HCM), and TN-401 for PKP2-associated arrhythmogenic right ventricular cardiomyopathy (ARVC), both in early clinical development. Publicly traded on Nasdaq as TNYA and backed by investors including GV, the company operates as a therapeutics developer and publishes no public developer platform or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenaya-therapeutics.png
layout: provider
modified: '2026-07-21'
name: Tenaya Therapeutics *
nav: Providers
network: true
overview: 'Tenaya Therapeutics * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Gene Therapy, and Cardiovascular.


  Tenaya Therapeutics *''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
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
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenaya-therapeutics/tenaya-therapeutics-2026-09-02T163046.png
security:
- kind: domain-security
  name: Tenaya Therapeutics * Domain Security
  slug: tenaya-therapeutics-domain-security
  summary_line: TLSv1.3
slug: tenaya-therapeutics
tags:
- Company
- Life Sciences
- Biotechnology
- Gene Therapy
- Cardiovascular
- Precision Medicine
- Clinical Stage
website: https://www.tenayatherapeutics.com
---
