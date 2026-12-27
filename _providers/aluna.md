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
- group: company
  title: ''
  type: Website
  url: https://alunacare.com
- group: operate
  title: ''
  type: Support
  url: https://aluna.zendesk.com/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://aluna.zendesk.com/hc/en-us/sections/360005477113-Get-Started
- group: company
  title: ''
  type: Blog
  url: https://aluna.blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alunacare.com/pages/our-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alunacare.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: Pricing
  url: https://alunacare.com/pages/get-aluna
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alunacare
- group: company
  title: ''
  type: Twitter
  url: https://x.com/alunacare
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/aluna-lung-health-management/id1418673244
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.aluna.app
- group: agent
  href: https://artifacts.apis.io/aluna/well-known/aluna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aluna-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aluna/security/aluna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aluna-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aluna/terms/aluna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aluna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aluna/privacy/aluna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aluna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aluna/eligibility/aluna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aluna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aluna/ai-preferences/aluna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aluna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aluna/data-license/aluna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aluna-data-license.yml
created: '2026-07-17'
description: Aluna is a digital respiratory health company behind an FDA-cleared, portable Bluetooth spirometer and companion mobile app that let people with asthma, COPD, and cystic fibrosis measure lung function (FEV1) at home and share the results with their care teams. The platform pairs a hospital-grade sensor with a gamified app and machine-learning analytics to encourage proper technique, track symptoms, triggers, and medications, and surface trends that help clinicians intervene before an exacerbation. Founded by Charvi Shetty and Inderjit Jutla out of UC Berkeley's bioengineering program, Aluna raised a $15.3M Series B and is a Matrix Partners portfolio company; the product is now operated under Huma Therapeutics. Aluna publishes consumer, clinical-provider, and clinical-trial surfaces but no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aluna.png
layout: provider
modified: '2026-07-17'
name: Aluna
nav: Providers
network: true
overview: 'Aluna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Respiratory, Spirometry, and Remote Patient Monitoring.


  Aluna''s developer surface includes support, getting-started guide, engineering blog, pricing, and 14 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aluna/aluna-2026-07-25T195851.png
security:
- kind: domain-security
  name: Aluna Domain Security
  slug: aluna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aluna
tags:
- Company
- Health Tech
- Respiratory
- Spirometry
- Remote Patient Monitoring
- Digital Health
- Medical Devices
- Asthma
- COPD
website: https://alunacare.com
---
