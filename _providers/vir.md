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
  href: https://artifacts.apis.io/vir/security/vir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vir.bio
- group: operate
  title: ''
  type: Support
  url: https://www.vir.bio/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vir.bio/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vir.bio/privacy-notice/
- group: company
  title: ''
  type: Website
  url: http://vir.bio
- group: commercial
  href: https://artifacts.apis.io/vir/terms/vir-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vir-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vir/privacy/vir-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vir-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vir/eligibility/vir-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vir-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vir/ai-preferences/vir-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vir-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vir/data-license/vir-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vir-data-license.yml
created: '2026-07-17'
description: 'Vir Biotechnology, Inc. (NASDAQ: VIR) is a clinical-stage immunology company headquartered in San Francisco that combines immunologic insights with modern technology platforms to treat and prevent serious infectious diseases and, increasingly, cancer. Its pipeline spans chronic hepatitis B and D, respiratory infections, and dual-masked T-cell engagers for solid tumors, built on antibody, T-cell, innate-immunity, and small interfering RNA (siRNA) platforms. Vir is a research and corporate organization surfaced as a portfolio company of SoftBank Vision Fund; as of this enrichment pass it publishes no public developer API, SDK, MCP server, or developer portal — only its corporate and investor websites.'
image: https://www.vir.bio/themes/default/images/ogimage.jpg
layout: provider
modified: '2026-07-21'
name: Vir
nav: Providers
network: true
overview: 'Vir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Biotechnology, Immunology, and Infectious Disease.


  Vir''s developer surface includes support and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/vir/vir-2026-09-02T165948.png
security:
- kind: domain-security
  name: Vir Domain Security
  slug: vir-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vir
tags:
- Company
- Health Tech
- Biotechnology
- Immunology
- Infectious Disease
- Oncology
- Pharmaceuticals
- Clinical Research
website: https://www.vir.bio
---
