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
  href: https://artifacts.apis.io/freenome/security/freenome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freenome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.freenome.com/
- group: company
  title: ''
  type: Blog
  url: https://www.freenome.com/news-and-media/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freenome.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freenome.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.freenome.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/freenome/terms/freenome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freenome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freenome/privacy/freenome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freenome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freenome/eligibility/freenome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freenome-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freenome/ai-preferences/freenome-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freenome-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/freenome/data-license/freenome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freenome-data-license.yml
created: '2026-07-17'
description: Freenome is an early cancer detection company founded in 2014 that develops blood-based screening tests to catch cancer in its earliest, most treatable stages. It combines multiomics laboratory science with artificial intelligence and machine learning to read multiple biological signals from a single blood draw, an approach it calls Personalized Cancer Detection. Its SimpleScreen portfolio includes tests for colorectal and lung cancer, validated through clinical research programs such as the PREEMPT CRC study. Freenome is a clinical diagnostics and life-sciences company; it does not currently publish a public developer API, SDK, or partner integration surface. This profile was added to the API Evangelist network as a venture-portfolio lead (backed by a16z, CRV, DCVC, and GV) and enriched with the public identity, legal, and domain-security signals available from its website.
image: https://www.freenome.com/wp-content/uploads/2023/12/Freenome-Logo-FPO-01.svg
layout: provider
modified: '2026-07-19'
name: Freenome
nav: Providers
network: true
overview: 'Freenome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Cancer Detection, Diagnostics, and Life Sciences.


  Freenome''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.27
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freenome/freenome-2026-07-25T215140.png
security:
- kind: domain-security
  name: Freenome Domain Security
  slug: freenome-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: freenome
tags:
- Company
- Healthcare
- Cancer Detection
- Diagnostics
- Life Sciences
- Artificial Intelligence
- Machine Learning
- Multiomics
- Clinical Screening
website: https://www.freenome.com/
---
