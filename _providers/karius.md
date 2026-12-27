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
  href: https://artifacts.apis.io/karius/security/karius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kariusdx.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kariusdx.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kariusdx.com/terms-and-conditions
- group: company
  title: ''
  type: Blog
  url: https://kariusdx.com/about-us/news
- group: commercial
  href: https://artifacts.apis.io/karius/terms/karius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/karius/privacy/karius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/karius/eligibility/karius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/karius-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/karius/ai-preferences/karius-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/karius-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/karius/data-license/karius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karius-data-license.yml
created: '2026-07-17'
description: Karius is an infectious disease diagnostics company that applies clinical metagenomics and machine learning to microbial cell-free DNA (mcfDNA) circulating in the bloodstream, detecting pathogens that conventional culture-based testing misses. Its CLIA-certified and CAP-accredited laboratory runs the Karius Spectrum blood test, which screens a single blood draw for more than 1,000 bacteria, fungi, DNA viruses, and parasites, and the Karius Focus BAL test, which detects more than 500 pathogens in bronchoalveolar lavage fluid for lung infections. Results are returned to clinicians managing complex, immunocompromised, and difficult-to-diagnose patients.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/karius.png
layout: provider
modified: '2026-07-19'
name: Karius
nav: Providers
network: true
overview: 'Karius is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagnostics, Genomics, Infectious Disease, and Healthcare.


  Karius'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/karius/karius-2026-07-25T223506.png
security:
- kind: domain-security
  name: Karius Domain Security
  slug: karius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: karius
tags:
- Company
- Diagnostics
- Genomics
- Infectious Disease
- Healthcare
- Metagenomics
- Laboratory
- Precision Medicine
website: https://kariusdx.com
---
