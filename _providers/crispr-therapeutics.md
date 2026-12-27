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
  href: https://artifacts.apis.io/crispr-therapeutics/security/crispr-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crispr-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crisprtx.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crisprtx.com/about-us/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crisprtx.com/about-us/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://crisprtx.com/about-us/contact
- group: commercial
  href: https://artifacts.apis.io/crispr-therapeutics/terms/crispr-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crispr-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crispr-therapeutics/privacy/crispr-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crispr-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crispr-therapeutics/eligibility/crispr-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crispr-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crispr-therapeutics/data-license/crispr-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crispr-therapeutics-data-license.yml
created: '2026-07-17'
description: 'CRISPR Therapeutics (NASDAQ: CRSP) is a clinical-stage biotechnology company founded in 2013 and headquartered in Zug, Switzerland, with US operations in Boston, Massachusetts. Co-founded by CRISPR/Cas9 pioneer Emmanuelle Charpentier, the company develops transformative gene-based medicines for serious human diseases. Its programs span hemoglobinopathies, immuno-oncology, regenerative medicine, and in-vivo editing; its lead therapy CASGEVY (exagamglogene autotemcel), developed with Vertex Pharmaceuticals, is the first approved CRISPR/Cas9 gene-editing treatment for sickle cell disease and transfusion-dependent beta thalassemia. This is a corporate/investor web presence with no public developer program or API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crispr-therapeutics.png
layout: provider
modified: '2026-07-18'
name: CRISPR Therapeutics
nav: Providers
network: true
overview: 'CRISPR Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Gene Editing, and CRISPR.


  CRISPR Therapeutics'' developer surface includes support and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/crispr-therapeutics/crispr-therapeutics-2026-07-25T210738.png
security:
- kind: domain-security
  name: CRISPR Therapeutics Domain Security
  slug: crispr-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: crispr-therapeutics
tags:
- Company
- Life Sciences
- Biotechnology
- Gene Editing
- CRISPR
- Genomics
- Pharmaceuticals
website: https://www.crisprtx.com
---
