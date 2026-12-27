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
  url: https://pelagepharma.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pelagepharma.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pelagepharma.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/pelage-pharmaceuticals/security/pelage-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pelage-pharmaceuticals-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pelage-pharmaceuticals/terms/pelage-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pelage-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pelage-pharmaceuticals/privacy/pelage-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pelage-pharmaceuticals-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/pelage-pharmaceuticals/ai-preferences/pelage-pharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pelage-pharmaceuticals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pelage-pharmaceuticals/data-license/pelage-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pelage-pharmaceuticals-data-license.yml
created: '2026-07-17'
description: Pelage Pharmaceuticals is a clinical-stage biotechnology company developing regenerative medicines for hair loss based on hair follicle stem cell biology discovered by UCLA researchers. Its lead candidate, PP405, is a topically-applied small molecule that reactivates dormant hair follicle stem cells via a metabolic switch to stimulate regrowth, targeting androgenetic alopecia, drug-induced alopecia, and telogen effluvium; it is non-hormonal, non-invasive, and in Phase 2 clinical trials. The company was surfaced as a portfolio company of GV (Google Ventures). It publishes a corporate site and a clinical-trials site but no public developer, API, or technical surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pelage-pharmaceuticals.png
layout: provider
modified: '2026-07-20'
name: Pelage Pharmaceuticals
nav: Providers
network: true
overview: Pelage Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Pharmaceuticals, Biotechnology, and Regenerative Medicine.
random_paper: 17
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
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
screenshot: https://apis.io/screenshots/pelage-pharmaceuticals/pelage-pharmaceuticals-2026-09-02T150944.png
security:
- kind: domain-security
  name: Pelage Pharmaceuticals Domain Security
  slug: pelage-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pelage-pharmaceuticals
tags:
- Company
- Life Sciences
- Pharmaceuticals
- Biotechnology
- Regenerative Medicine
- Clinical Trials
- Dermatology
website: https://pelagepharma.com
---
