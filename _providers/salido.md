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
  url: https://salido.com
- group: company
  title: ''
  type: Blog
  url: https://www.salido.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.salido.com/support
- group: start
  title: ''
  type: Login
  url: https://bridge.salido.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salido.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salido.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/salido/security/salido-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salido-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/salido/terms/salido-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salido-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salido/privacy/salido-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salido-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salido/eligibility/salido-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salido-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/salido/ai-preferences/salido-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/salido-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/salido/data-license/salido-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/salido-data-license.yml
created: '2026-07-17'
description: SALIDO is a hospitality technology company providing a unified restaurant point-of-sale (POS) and payment processing platform for full-service, casual, upscale, and fine-dining operators. The system combines front-of-house and back-of-house operations, table and floor-plan management, menu and inventory tools, real-time analytics and multi-location reporting, and a mobile manager app, with an in-house payment processor (EPX). Originally a 500 Global / 500 Startups portfolio company, SALIDO was acquired by First Data and is now backed by North American Bancard (NAB). No public developer API or documentation surface is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salido.png
layout: provider
modified: '2026-07-21'
name: Salido
nav: Providers
network: true
overview: 'Salido is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Restaurant, Hospitality, and Payments.


  Salido''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salido/salido-2026-10-11T192525.png
security:
- kind: domain-security
  name: Salido Domain Security
  slug: salido-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salido
tags:
- Company
- Point-of-Sale
- Restaurant
- Hospitality
- Payments
- Payment Processing
- Food and Beverage
website: https://salido.com
---
