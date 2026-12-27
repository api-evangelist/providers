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
- group: other
  title: Bayer
  type: ParentCompany
  url: https://apis.io/providers/bayer/
- group: auth
  href: https://artifacts.apis.io/vividion-therapeutics/security/vividion-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vividion-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vividion.com/
- group: operate
  title: ''
  type: Contact
  url: https://vividion.com/contact/
- group: operate
  title: ''
  type: Support
  url: https://vividion.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://vividion.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vividion.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vividion.com/privacy-notice/
- group: commercial
  href: https://artifacts.apis.io/vividion-therapeutics/terms/vividion-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vividion-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vividion-therapeutics/privacy/vividion-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vividion-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vividion-therapeutics/eligibility/vividion-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vividion-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vividion-therapeutics/ai-preferences/vividion-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vividion-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vividion-therapeutics/data-license/vividion-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vividion-therapeutics-data-license.yml
created: '2026-07-17'
description: Vividion Therapeutics is a San Diego-based clinical-stage biopharmaceutical company that discovers and develops precision small-molecule medicines for previously undruggable disease targets. Its proprietary chemoproteomics platform pairs covalent chemistry with proteome-wide screening to map druggable pockets across the human proteome, driving a pipeline in oncology and immunology (including VVD-214, a WRN helicase inhibitor for MSI-high cancers). Vividion was acquired by Bayer in 2021 and operates as an independent subsidiary. It was surfaced in the API Evangelist network as a portfolio company of SoftBank Vision Fund; this profile has been enriched and carries no public developer or API surface (a corporate/scientific website only).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vividion-therapeutics.png
layout: provider
modified: '2026-07-21'
name: Vividion Therapeutics
nav: Providers
network: true
overview: 'Vividion Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Biotechnology, Pharmaceuticals, and Drug Discovery.


  Vividion Therapeutics'' developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vividion-therapeutics/vividion-therapeutics-2026-09-02T170136.png
security:
- kind: domain-security
  name: Vividion Therapeutics Domain Security
  slug: vividion-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vividion-therapeutics
tags:
- Company
- Health Tech
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Oncology
- Precision Medicine
- chemoproteomics
website: https://vividion.com/
---
