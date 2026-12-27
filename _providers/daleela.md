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
  href: https://artifacts.apis.io/daleela/security/daleela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daleela-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motherbeing.com
- group: operate
  title: ''
  type: Support
  url: https://motherbeing.com/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motherbeing.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motherbeing.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/daleela/terms/daleela-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daleela-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daleela/privacy/daleela-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daleela-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daleela/eligibility/daleela-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daleela-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/daleela/data-license/daleela-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daleela-data-license.yml
created: '2026-07-17'
description: Daleela, by MotherBeing, is an AI-powered women's health application for the MENA region that combines medically-verified guidance with clinical services. The app offers a privacy-first AI health assistant whose answers are reviewed and approved by women's-health specialists, period and cycle tracking that monitors menstrual cycles and hormonal phases with personalized lifestyle recommendations, on-demand doctor consultations connecting users with specialists in gynecology, dermatology, nutrition, and sexual health within 24 hours, and expert-led educational programs covering hormones, fertility, and fitness. Daleela is distributed as a consumer mobile application on iOS (App Store) and Android (Google Play). It is a portfolio company of 500 Global and profiled in the API Evangelist network; as a consumer mobile product it publishes no public developer API, SDK, or API documentation surface.
image: https://motherbeing.com/images/open-graph.webp
layout: provider
modified: '2026-07-18'
name: Daleela
nav: Providers
network: true
overview: 'Daleela is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Women''s Health, Femtech, Health, and Telehealth.


  Daleela''s developer surface includes support and 8 more developer resources.'
random_paper: 32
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
    artifact_dirs: 8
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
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
screenshot: https://apis.io/screenshots/daleela/daleela-2026-07-25T211146.png
security:
- kind: domain-security
  name: Daleela Domain Security
  slug: daleela-domain-security
  summary_line: TLSv1.3 · HSTS
slug: daleela
tags:
- Company
- Women's Health
- Femtech
- Health
- Telehealth
- Mobile App
- AI Assistant
- MENA
website: https://motherbeing.com
---
