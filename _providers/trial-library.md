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
  href: https://artifacts.apis.io/trial-library/security/trial-library-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trial-library-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.triallibrary.com/
- group: company
  title: ''
  type: About
  url: https://www.triallibrary.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.triallibrary.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.triallibrary.com/terms
- group: commercial
  href: https://artifacts.apis.io/trial-library/terms/trial-library-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trial-library-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trial-library/eligibility/trial-library-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trial-library-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trial-library/ai-preferences/trial-library-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trial-library-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trial-library/data-license/trial-library-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trial-library-data-license.yml
created: '2026-07-17'
description: Trial Library is an AI-native oncology clinical trials technology company that integrates clinical trials into routine cancer care. Its provider-facing decision-support platform helps community oncology practices and health systems identify eligible patients and match them to open trials at the point of care, while a navigation layer supports patients through enrollment and completion by proactively addressing transportation, food, language, and scheduling barriers. Trial Library works across health systems, biopharma sponsors, and research sites to expand equitable access to cancer clinical trials. The company was added to the API Evangelist network as a portfolio company of lux-capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trial-library.png
layout: provider
modified: '2026-07-21'
name: Trial Library
nav: Providers
network: true
overview: 'Trial Library is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Clinical Trials, Oncology, and Healthcare.


  Trial Library''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trial-library/trial-library-2026-09-02T164219.png
security:
- kind: domain-security
  name: Trial Library Domain Security
  slug: trial-library-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trial-library
tags:
- Company
- Health Tech
- Clinical Trials
- Oncology
- Healthcare
- Patient Access
- Artificial Intelligence
website: https://www.triallibrary.com/
---
