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
  url: https://comanchebiopharma.com
- group: company
  title: ''
  type: About
  url: https://comanchebiopharma.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://comanchebiopharma.com/news-and-events/
- group: company
  title: ''
  type: BlogRSS
  url: https://comanchebiopharma.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://comanchebiopharma.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comanchebiopharma.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comanche-biopharma/
- group: auth
  href: https://artifacts.apis.io/comanche-biopharma/security/comanche-biopharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comanche-biopharma-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/comanche-biopharma/terms/comanche-biopharma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comanche-biopharma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comanche-biopharma/eligibility/comanche-biopharma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comanche-biopharma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comanche-biopharma/ai-preferences/comanche-biopharma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comanche-biopharma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comanche-biopharma/data-license/comanche-biopharma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comanche-biopharma-data-license.yml
created: '2026-07-17'
description: Comanche Biopharma is a clinical-stage biopharmaceutical company based in Concord, Massachusetts, developing investigational siRNA (small interfering RNA) medicines for maternal health. Its lead candidate, CBP-4888, is a subcutaneously administered siRNA therapy targeting sFlt1-mediated preterm preeclampsia, a leading and potentially life-threatening complication of pregnancy. The company's mission is to develop and make globally available the first therapy targeting a root cause of preeclampsia. In April 2025, CBP-4888 received Orphan Drug Designation from the European Medicines Agency. Comanche Biopharma is a portfolio company of GV (Google Ventures). As a therapeutics company it publishes a corporate and scientific web presence rather than a public developer API surface.
image: https://comanchebiopharma.com/wp-content/uploads/2023/07/comanchebiopharma-logo-preeclampsia-treatment-prevention-CBP4888-mikeyoung-scottjohnson-biopharmaceutical-siRNAtherapy.png
layout: provider
modified: '2026-07-18'
name: Comanche Biopharma
nav: Providers
network: true
overview: 'Comanche Biopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biopharmaceutical, Biotechnology, and Maternal Health.


  Comanche Biopharma''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 10.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comanche-biopharma/comanche-biopharma-2026-07-25T210105.png
security:
- kind: domain-security
  name: Comanche Biopharma Domain Security
  slug: comanche-biopharma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comanche-biopharma
tags:
- Company
- Life Sciences
- Biopharmaceutical
- Biotechnology
- Maternal Health
- Preeclampsia
- siRNA Therapeutics
- Drug Development
website: https://comanchebiopharma.com
---
