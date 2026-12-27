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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cardurion-pharmaceuticals/security/cardurion-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardurion-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardurion.com
- group: company
  title: ''
  type: About
  url: https://cardurion.com/about-cardurion/
- group: company
  title: ''
  type: Blog
  url: https://cardurion.com/news/
- group: operate
  title: ''
  type: Support
  url: https://cardurion.com/#contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardurion.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardurion.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/cardurion-pharmaceuticals/terms/cardurion-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardurion-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardurion-pharmaceuticals/privacy/cardurion-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardurion-pharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardurion-pharmaceuticals/eligibility/cardurion-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardurion-pharmaceuticals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardurion-pharmaceuticals/ai-preferences/cardurion-pharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardurion-pharmaceuticals-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cardurion-pharmaceuticals/data-license/cardurion-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cardurion-pharmaceuticals-data-license.yml
created: '2026-07-17'
description: Cardurion Pharmaceuticals is a clinical-stage biopharmaceutical company focused on transforming the treatment of cardiovascular disease and heart failure. Its research and development pipeline centers on novel small-molecule programs including PDE9 inhibition for chronic heart failure (HFrEF and HFpEF) and CaMKII inhibition for cardiac diseases such as catecholaminergic polymorphic ventricular tachycardia (CPVT). Cardurion combines target discovery, adaptive clinical trial design, and precision-medicine approaches, and was surfaced as a portfolio company of GV (Google Ventures). The company publishes a corporate and R&D website but does not expose a public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cardurion-pharmaceuticals.png
layout: provider
modified: '2026-07-18'
name: Cardurion Pharmaceuticals
nav: Providers
network: true
overview: 'Cardurion Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Pharmaceuticals, Biotechnology, and Cardiovascular.


  Cardurion Pharmaceuticals'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/cardurion-pharmaceuticals/cardurion-pharmaceuticals-2026-07-25T204525.png
security:
- kind: domain-security
  name: Cardurion Pharmaceuticals Domain Security
  slug: cardurion-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardurion-pharmaceuticals
tags:
- Company
- Life Sciences
- Pharmaceuticals
- Biotechnology
- Cardiovascular
- Heart Failure
- Drug Development
- Clinical Trials
website: https://cardurion.com
---
