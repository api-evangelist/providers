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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/flo-health/security/flo-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flo-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flo-health/security/flo-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flo-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flo.health/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.flo.health/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flo.health/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://flo.health/careers
- group: company
  title: ''
  type: Press
  url: https://flo.health/press-center
- group: other
  title: ''
  type: MedicalAffairs
  url: https://flo.health/medical-affairs-and-research
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flo-health-inc-
- group: other
  href: https://artifacts.apis.io/flo-health/privacy/flo-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flo-health-privacy-policy.yml
created: '2026-05-23'
description: Flo Health operates the Flo app, a leading consumer period, ovulation, pregnancy, and reproductive health tracker with hundreds of millions of downloads worldwide. The product surface includes cycle tracking, ovulation and pregnancy predictions, an AI-assisted symptom checker, Secret Chats, Flo for Partners (partner-shared mode), Anonymous Mode, and a Premium subscription tier. Flo's Medical Affairs team partners with clinicians and researchers on women's health science. Flo is a consumer mobile product; no public developer API or partner API portal has been identified at this time. This entry catalogs the company surface for the API Evangelist index.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flo-health.png
layout: provider
modified: '2026-05-23'
name: Flo Health
nav: Providers
network: true
overview: Flo Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Femtech, Women's Health, Reproductive Health, Period Tracker, and Cycle Tracking.
random_paper: 36
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 12.1
      score: 15.5
      weight: 0.15
    base: 9.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 9.5
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flo-health/flo-health-2026-06-20T181317.png
security:
- kind: domain-security
  name: Flo Health Domain Security
  slug: flo-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Flo Health Vulnerability Disclosure
  slug: flo-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flo-health
tags:
- Femtech
- Women's Health
- Reproductive Health
- Period Tracker
- Cycle Tracking
- Fertility
- Pregnancy
- Consumer App
- Mobile Health
website: https://flo.health/
---
