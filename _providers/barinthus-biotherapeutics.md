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
  href: https://artifacts.apis.io/barinthus-biotherapeutics/security/barinthus-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barinthus-biotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.barinthusbio.com/
- group: company
  title: ''
  type: About
  url: https://www.barinthusbio.com/about/
- group: other
  title: ''
  type: Pipeline
  url: https://www.barinthusbio.com/pipeline/
- group: operate
  title: ''
  type: Support
  url: https://www.barinthusbio.com/contact/
- group: company
  title: ''
  type: News
  url: https://investors.barinthusbio.com/news-filings/press-releases
- group: company
  title: ''
  type: Investors
  url: https://investors.barinthusbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.barinthusbio.com/data-protection-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/barinthusbiotherapeutics
- group: other
  href: https://artifacts.apis.io/barinthus-biotherapeutics/privacy/barinthus-biotherapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barinthus-biotherapeutics-privacy-policy.yml
created: '2026-07-17'
description: 'Barinthus Biotherapeutics plc (Nasdaq: BRNS) is a clinical-stage biopharmaceutical company developing novel immunotherapies designed to guide and reprogram T cells to overcome autoimmunity, inflammatory disease, chronic viral infection, and cancer. Its lead SNAP-TI and SNAP-CI antigen-specific platforms and ChAdOx/MVA immunotherapeutic candidates power a five-program pipeline including VTP-1000 (celiac disease), VTP-300 (chronic hepatitis B), VTP-200 (high-risk HPV), VTP-850 (recurrent prostate cancer), and VTP-1100 (HPV-related cancer). The company was formed in 2021 through the merger of Oxford University spinout Vaccitech plc and NIH/Johns Hopkins spinout Avidea Technologies, and is headquartered in Germantown, Maryland with research facilities in the UK. It was surfaced as a portfolio company of Hongshan and added to the API Evangelist network. As a therapeutics company it publishes no public developer API, SDK, or agent surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/barinthus-biotherapeutics.png
layout: provider
modified: '2026-07-18'
name: Barinthus Biotherapeutics
nav: Providers
network: true
overview: 'Barinthus Biotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Biopharmaceutical, and Immunotherapy.


  Barinthus Biotherapeutics'' developer surface includes support, product news, and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/barinthus-biotherapeutics/barinthus-biotherapeutics-2026-07-25T202405.png
security:
- kind: domain-security
  name: Barinthus Biotherapeutics Domain Security
  slug: barinthus-biotherapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: barinthus-biotherapeutics
tags:
- Company
- Healthcare
- Biotechnology
- Biopharmaceutical
- Immunotherapy
- Autoimmune
- Oncology
- Clinical Stage
- Life Sciences
website: https://www.barinthusbio.com/
---
