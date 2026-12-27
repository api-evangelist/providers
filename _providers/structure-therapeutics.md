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
  href: https://artifacts.apis.io/structure-therapeutics/security/structure-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/structure-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://structuretx.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://structuretx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://structuretx.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/structure-therapeutics/terms/structure-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/structure-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/structure-therapeutics/privacy/structure-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/structure-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/structure-therapeutics/eligibility/structure-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/structure-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/structure-therapeutics/ai-preferences/structure-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/structure-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/structure-therapeutics/data-license/structure-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/structure-therapeutics-data-license.yml
created: '2026-07-17'
description: 'Structure Therapeutics (NASDAQ: GPCR) is a clinical-stage biopharmaceutical company headquartered in South San Francisco, California, developing novel oral small-molecule medicines for chronic diseases with significant unmet medical need. The company applies a structure-based drug discovery platform focused on G protein-coupled receptors (GPCRs) to design once-daily oral therapies, with lead programs centered on oral small-molecule GLP-1 receptor agonists for obesity and metabolic disease. This is a company profile in the API Evangelist network; Structure Therapeutics maintains a corporate and investor web presence, but no public developer API surface was found during enrichment.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/structure-therapeutics.png
layout: provider
modified: '2026-07-21'
name: Structure Therapeutics
nav: Providers
network: true
overview: Structure Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Biotechnology, Pharmaceuticals, and Drug Discovery.
random_paper: 31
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
screenshot: https://apis.io/screenshots/structure-therapeutics/structure-therapeutics-2026-09-02T161028.png
security:
- kind: domain-security
  name: Structure Therapeutics Domain Security
  slug: structure-therapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: structure-therapeutics
tags:
- Company
- Healthcare
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Clinical Trials
- Obesity
- Metabolic Disease
- GLP-1
- GPCR
website: https://structuretx.com
---
