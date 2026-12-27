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
  href: https://artifacts.apis.io/vera-therapeutics/security/vera-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vera-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veratx.com
- group: company
  title: ''
  type: About
  url: https://veratx.com/our-company/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veratx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veratx.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/vera-therapeutics/terms/vera-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vera-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vera-therapeutics/privacy/vera-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vera-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vera-therapeutics/eligibility/vera-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vera-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vera-therapeutics/ai-preferences/vera-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vera-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vera-therapeutics/data-license/vera-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vera-therapeutics-data-license.yml
created: '2026-07-17'
description: 'Vera Therapeutics is a clinical- and commercial-stage biopharmaceutical company based in Brisbane, California, developing treatments for serious immunological and inflammatory diseases of the kidney. Its lead program, atacicept (marketed as TRUTAKNA), is a dual BAFF/APRIL inhibitor for IgA nephropathy (IgAN). Surfaced as a portfolio company of GV and added to the API Evangelist network for enrichment, Vera Therapeutics publishes a corporate and patient-facing website (veratx.com) but exposes no public developer portal, API, SDKs, or machine-readable API surface. Sector: life-sciences.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vera-therapeutics.png
layout: provider
modified: '2026-07-21'
name: Vera Therapeutics
nav: Providers
network: true
overview: Vera Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biopharmaceutical, Pharmaceuticals, and Nephrology.
random_paper: 12
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/vera-therapeutics/vera-therapeutics-2026-09-02T165656.png
security:
- kind: domain-security
  name: Vera Therapeutics Domain Security
  slug: vera-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vera-therapeutics
tags:
- Company
- Life Sciences
- Biopharmaceutical
- Pharmaceuticals
- Nephrology
- Immunology
- Healthcare
website: https://veratx.com
---
