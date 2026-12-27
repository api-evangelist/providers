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
  url: https://www.editasmedicine.com
- group: company
  title: ''
  type: Blog
  url: https://ir.editasmedicine.com/news-releases
- group: operate
  title: ''
  type: Support
  url: https://www.editasmedicine.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.editasmedicine.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.editasmedicine.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/editas-medicine/security/editas-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/editas-medicine-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/editas-medicine/terms/editas-medicine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/editas-medicine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/editas-medicine/privacy/editas-medicine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/editas-medicine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/editas-medicine/eligibility/editas-medicine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/editas-medicine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/editas-medicine/data-license/editas-medicine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/editas-medicine-data-license.yml
created: '2026-07-17'
description: Editas Medicine is a clinical-stage genome editing company headquartered in Cambridge, Massachusetts, developing durable, precision CRISPR-based gene editing medicines for people with serious diseases. The company works across in vivo and ex vivo approaches and holds foundational CRISPR/Cas9 and Cas12a intellectual property, advancing a pipeline that has included programs in sickle cell disease, beta-thalassemia and inherited retinal disorders. Editas Medicine trades on Nasdaq under the ticker EDIT and was surfaced in the API Evangelist network as a portfolio company of GV (Google Ventures). As a life-sciences research and therapeutics organization it publishes a corporate and investor-relations web presence rather than a public developer API, so this profile captures its identity, web properties, and probed domain-security posture.
image: https://www.editasmedicine.com/wp-content/themes/sage/dist/images/logo-editas-gray_f449d648.svg
layout: provider
modified: '2026-07-19'
name: Editas Medicine
nav: Providers
network: true
overview: 'Editas Medicine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Gene Editing, and CRISPR.


  Editas Medicine''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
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
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/editas-medicine/editas-medicine-2026-07-25T212848.png
security:
- kind: domain-security
  name: Editas Medicine Domain Security
  slug: editas-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: editas-medicine
tags:
- Company
- Life Sciences
- Biotechnology
- Gene Editing
- CRISPR
- Genomics
- Therapeutics
- Pharmaceuticals
website: https://www.editasmedicine.com
---
