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
  url: https://toothfairyapp.co.uk
- group: auth
  href: https://artifacts.apis.io/tooth-fairy/security/tooth-fairy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tooth-fairy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tooth-fairy/llms/tooth-fairy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tooth-fairy-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toothfairyapp.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toothfairyapp.co.uk/privacy/
- group: operate
  title: ''
  type: Support
  url: https://toothfairyapp.co.uk/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://toothfairyapp.co.uk/knowledge/
- group: start
  title: ''
  type: Login
  url: https://toothfairyapp.co.uk/members/
- group: commercial
  href: https://artifacts.apis.io/tooth-fairy/terms/tooth-fairy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tooth-fairy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tooth-fairy/privacy/tooth-fairy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tooth-fairy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tooth-fairy/eligibility/tooth-fairy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tooth-fairy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tooth-fairy/ai-preferences/tooth-fairy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tooth-fairy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tooth-fairy/data-license/tooth-fairy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tooth-fairy-data-license.yml
created: '2026-07-17'
description: Toothfairy is a UK dental telehealth platform billing itself as the world's first dentist on-demand, pairing registered dentists with a consumer mobile app to deliver teeth straightening with clear aligners, prescription teeth whitening, and same-day emergency video dental consultations 24/7, plus employer dental plans for businesses. The company is health-regulated in the UK, backed by Seedcamp, and ships its product as iOS and Android apps with no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tooth-fairy.png
layout: provider
modified: '2026-07-21'
name: Tooth Fairy
nav: Providers
network: true
overview: 'Tooth Fairy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Telehealth, Healthcare, and Orthodontics.


  Tooth Fairy''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.6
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
screenshot: https://apis.io/screenshots/tooth-fairy/tooth-fairy-2026-09-02T163915.png
security:
- kind: domain-security
  name: Tooth Fairy Domain Security
  slug: tooth-fairy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tooth-fairy
tags:
- Company
- Dental
- Telehealth
- Healthcare
- Orthodontics
- Mobile App
- United Kingdom
website: https://toothfairyapp.co.uk
---
