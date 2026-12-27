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
  href: https://artifacts.apis.io/rondo-therapeutics/security/rondo-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rondo-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rondotx.com/news
- group: company
  title: ''
  type: Website
  url: https://www.rondotx.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rondotx.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rondotx.com/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rondotx/
- group: commercial
  href: https://artifacts.apis.io/rondo-therapeutics/terms/rondo-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rondo-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rondo-therapeutics/privacy/rondo-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rondo-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rondo-therapeutics/eligibility/rondo-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rondo-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rondo-therapeutics/data-license/rondo-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rondo-therapeutics-data-license.yml
created: '2026-07-17'
description: Rondo Therapeutics is a clinical-stage biotechnology company based in Hayward, California, developing immune-cell engaging bispecific antibodies designed to treat solid tumors by unleashing the immune system while maximizing efficacy and minimizing side effects. Founded in 2019 by Shelley Force Aldred and Nathan Trinklein, its pipeline includes RNDO-564 (Phase 1 for bladder cancer) plus programs targeting ovarian, endometrial, and renal cancers, backed by a Series A led by Canaan and Red Tree Venture Capital and a collaboration with Eli Lilly. Rondo publishes a corporate and pipeline website but exposes no public developer program, API, or machine-readable API surface; it was surfaced as a portfolio company of canaan-partners and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rondo-therapeutics.png
layout: provider
modified: '2026-10-06'
name: Rondo Therapeutics
nav: Providers
network: true
overview: 'Rondo Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Oncology, and Antibodies.


  Rondo Therapeutics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rondo-therapeutics/rondo-therapeutics-2026-09-02T154111.png
security:
- kind: domain-security
  name: Rondo Therapeutics Domain Security
  slug: rondo-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rondo-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Oncology
- Antibodies
- Immunotherapy
- Pharmaceuticals
website: https://www.rondotx.com
---
