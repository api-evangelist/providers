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
  href: https://artifacts.apis.io/solu-therapeutics/security/solu-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solu-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solutherapeutics.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/669551ccc7908830b842dc2b/66a95195f579f49a0115e1db_Solu%20terms%20of%20use%20%26%20privacy%20policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/669551ccc7908830b842dc2b/66a95195f579f49a0115e1db_Solu%20terms%20of%20use%20%26%20privacy%20policy.pdf
- group: commercial
  href: https://artifacts.apis.io/solu-therapeutics/terms/solu-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solu-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solu-therapeutics/privacy/solu-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solu-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solu-therapeutics/eligibility/solu-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solu-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solu-therapeutics/ai-preferences/solu-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solu-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solu-therapeutics/data-license/solu-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solu-therapeutics-data-license.yml
created: '2026-07-17'
description: Solu Therapeutics is a clinical-stage biotechnology company headquartered in Boston, Massachusetts, pioneering a novel class of antibody therapeutics that unlock cell-surface targets by combining small molecules with effector antibodies through proprietary linker technology. Its two platform technologies are CyTAC (Cytotoxicity Targeting Chimera), which links cell-surface targets to antibodies that kill pathogenic cells, and TicTAC (Therapeutic Index Control Targeting Chimera), which gives long-acting small-molecule agonists and antagonists antibody-like pharmacokinetics. Its lead program, STX-0712, is a CyTAC targeting the GPCR CCR2 in Phase 1 trials for chronic myelomonocytic leukemia, with additional oncology and immunology programs advancing. Solu is a portfolio company of the venture firm DCVC. The company operates as a drug-discovery and clinical-development organization and publishes no public developer API, developer portal, or programmatic surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solu-therapeutics.png
layout: provider
modified: '2026-07-21'
name: Solu Therapeutics
nav: Providers
network: true
overview: Solu Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Therapeutics, and Oncology.
random_paper: 33
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/solu-therapeutics/solu-therapeutics-2026-09-02T160138.png
security:
- kind: domain-security
  name: Solu Therapeutics Domain Security
  slug: solu-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solu-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Therapeutics
- Oncology
- Immunology
- Antibodies
- Drug Discovery
- Clinical Stage
website: https://solutherapeutics.com
---
