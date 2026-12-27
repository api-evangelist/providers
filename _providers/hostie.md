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
  url: https://hostie.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://hostie.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://hostie.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://hostie.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://hostie.ai/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hostie.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hostie.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/hostie/security/hostie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostie-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hostie/terms/hostie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hostie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hostie/privacy/hostie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hostie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hostie/eligibility/hostie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hostie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hostie/ai-preferences/hostie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hostie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hostie/data-license/hostie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hostie-data-license.yml
created: '2026-07-17'
description: Hostie is an AI-powered virtual concierge for restaurants that answers every call, text, email, and message in the restaurant's own voice so operators never miss a guest and staff can stay focused on in-room service. The conversational AI platform handles phone volume, captures reservations and takeout orders, fields private-event inquiries, and unifies guest communication across calls, texts, emails, Instagram, and Google Maps, with live call transcripts, multilingual support (20 languages), guest history, and data ownership. Restaurant partners include Tonchin, Trader Vic's, Flour + Water, The Slanted Door Group, and The Stinking Rose Group. Hostie raised a $12M Series A led by Obvious Ventures (July 2026), bringing total funding to $16M. Hostie is a business SaaS product and does not currently publish a public API, SDKs, or developer documentation; this profile is maintained in the API Evangelist network for company/portfolio tracking.
image: https://cdn.prod.website-files.com/6803352d10c80e32009ee356/680335ee22d820a342762241_logo.png
layout: provider
modified: '2026-07-19'
name: Hostie
nav: Providers
network: true
overview: 'Hostie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Conversational AI, and Voice AI.


  Hostie''s developer surface includes pricing, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 17.9
      score: 9.6
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hostie/hostie-2026-07-25T221448.png
security:
- kind: domain-security
  name: Hostie Domain Security
  slug: hostie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hostie
tags:
- Company
- Restaurant
- Hospitality
- Conversational AI
- Voice AI
- Guest Communication
- Reservations
- Restaurant Technology
website: https://hostie.ai
---
