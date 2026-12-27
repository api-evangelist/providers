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
  href: https://artifacts.apis.io/alterome-therapeutics/security/alterome-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alterome-therapeutics-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.alterome.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.alterome.com/
- group: company
  title: ''
  type: About
  url: https://www.alterome.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.alterome.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alterome.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alterome.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alterome
- group: commercial
  href: https://artifacts.apis.io/alterome-therapeutics/terms/alterome-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alterome-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alterome-therapeutics/privacy/alterome-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alterome-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alterome-therapeutics/eligibility/alterome-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alterome-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alterome-therapeutics/data-license/alterome-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alterome-therapeutics-data-license.yml
created: '2026-07-17'
description: Alterome Therapeutics is a clinical-stage precision oncology company founded in 2021 and headquartered in San Diego, California, backed by Canaan Partners. The company designs alteration-specific cancer therapies using deep biology and chemistry expertise paired with an in-house computational chemistry platform ("The Kraken"), a custom CPU/GPU compute array for physics-based molecular simulation and drug design. Its clinical pipeline includes ALTA2618, a mutation-selective inhibitor for AKT1 E17K-driven cancers, and ALTA3263, an oral pan-KRAS ON-state inhibitor targeting more than 90% of KRAS mutations in cancer. Alterome was surfaced through the Canaan Partners portfolio and added to the API Evangelist network as a company profile; it publishes no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alterome-therapeutics.png
layout: provider
modified: '2026-10-06'
name: Alterome Therapeutics
nav: Providers
network: true
overview: 'Alterome Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Precision Medicine.


  Alterome Therapeutics'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alterome-therapeutics/alterome-therapeutics-2026-07-25T195824.png
security:
- kind: domain-security
  name: Alterome Therapeutics Domain Security
  slug: alterome-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alterome-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Precision Medicine
- Drug Discovery
- Computational Chemistry
- Life Sciences
website: https://www.alterome.com/
---
