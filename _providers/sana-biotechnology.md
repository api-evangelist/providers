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
  url: https://sana.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sana.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sana.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://sana.com/contact/
- group: auth
  href: https://artifacts.apis.io/sana-biotechnology/security/sana-biotechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sana-biotechnology-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sana-biotechnology/terms/sana-biotechnology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sana-biotechnology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sana-biotechnology/privacy/sana-biotechnology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sana-biotechnology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sana-biotechnology/eligibility/sana-biotechnology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sana-biotechnology-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sana-biotechnology/data-license/sana-biotechnology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sana-biotechnology-data-license.yml
created: '2026-07-17'
description: 'Sana Biotechnology is a clinical-stage biotechnology company (NASDAQ: SANA) focused on engineering cells as medicines. Its platforms repair or control genes inside cells and replace missing or damaged cells to address the underlying causes of disease, with drug candidates spanning type 1 diabetes, B-cell cancers, and B-cell-mediated autoimmune disorders. Surfaced as a portfolio company of gv and added to the API Evangelist network for enrichment. As of this enrichment pass Sana publishes no public API, developer portal, or technical documentation; this profile captures company identity and domain-security posture only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sana-biotechnology.png
layout: provider
modified: '2026-07-21'
name: Sana Biotechnology *
nav: Providers
network: true
overview: 'Sana Biotechnology * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Cell Therapy, and Gene Therapy.


  Sana Biotechnology *''s developer surface includes support and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sana-biotechnology/sana-biotechnology-2026-09-02T154347.png
security:
- kind: domain-security
  name: Sana Biotechnology * Domain Security
  slug: sana-biotechnology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sana-biotechnology
tags:
- Company
- Life Sciences
- Biotechnology
- Cell Therapy
- Gene Therapy
- Healthcare
website: https://sana.com
---
