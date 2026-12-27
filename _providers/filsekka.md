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
  href: https://artifacts.apis.io/filsekka/security/filsekka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filsekka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mammy.app
- group: other
  title: ''
  type: Store
  url: https://shop.mammy.app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.mammy.app/en/privacy-policy
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.felsekka
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/mammy.app.official/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/mammy.app/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mammyapp
created: '2026-07-17'
description: FilSekka (also styled Felsekka, Android package com.felsekka) is the company behind MammyApp (Mammy.app), an Arabic-language pregnancy calculator and week-by-week pregnancy tracking mobile app for Arab mothers. The app computes a due date and current pregnancy week from a start date, then serves daily, weekly-updated medical content covering fetal development, symptoms, nutrition, exercise, and childbirth, plus an integrated e-commerce shop (shop.mammy.app) selling maternity and baby products with delivery. FilSekka is a consumer B2C mobile product surfaced as a 500 Global portfolio company; it publishes no public developer API, developer portal, SDKs, or machine-readable API surface, so this profile is identity-only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/filsekka.png
layout: provider
modified: '2026-07-19'
name: FilSekka
nav: Providers
network: true
overview: FilSekka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pregnancy, Maternal Health, Health, and Mobile App.
random_paper: 2
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 12.1
      score: 3.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.16
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/filsekka/filsekka-2026-07-25T214451.png
security:
- kind: domain-security
  name: FilSekka Domain Security
  slug: filsekka-domain-security
  summary_line: TLSv1.3 · DMARC
slug: filsekka
tags:
- Company
- Pregnancy
- Maternal Health
- Health
- Mobile App
- E-Commerce
- Consumer
- Arabic
- Femtech
website: https://mammy.app
---
