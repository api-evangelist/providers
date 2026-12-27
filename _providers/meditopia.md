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
  href: https://artifacts.apis.io/meditopia/security/meditopia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meditopia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meditopia.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://meditopia.com/en/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meditopia.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meditopia.com/en/terms-and-conditions
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.meditopia.com/en
- group: company
  title: ''
  type: Blog
  url: https://meditopia.com/en/blog
- group: start
  title: ''
  type: Login
  url: https://webapp.meditopia.com/en/
- group: commercial
  href: https://artifacts.apis.io/meditopia/terms/meditopia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meditopia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meditopia/privacy/meditopia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meditopia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meditopia/eligibility/meditopia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meditopia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meditopia/ai-preferences/meditopia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meditopia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meditopia/data-license/meditopia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meditopia-data-license.yml
created: '2026-07-17'
description: 'Meditopia is a holistic mental-wellbeing platform founded in 2017 that blends psychology, technology, and wellness to support the mental, emotional, and physical health of individuals and organizations. For consumers it ships a meditation and mindfulness mobile app (sleep programs, guided meditations, personalized assessments, self-guided content) available in nine-plus languages and used by 40+ million people across 60 countries. For organizations it offers Meditopia for Work: a modern Employee Assistance Program (EAP), 1-on-1 expert sessions, a WellnessPass benefits platform, online trainings, and Soul, an AI wellbeing coach. Meditopia is backed by Creandum. The company operates a consumer mobile app and a B2B web platform; it does not currently publish a public developer API, OpenAPI, developer portal, or /.well-known discovery surface. This profile was surfaced as a Creandum portfolio company and enriched by the API Evangelist pipeline.'
image: https://cdn.prod.website-files.com/5e69e7d533b1136fa45de350/670539f9c90efd6465013b0c_white_logo.png
layout: provider
modified: '2026-07-20'
name: Meditopia
nav: Providers
network: true
overview: 'Meditopia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Mental Health, Wellbeing, and Meditation.


  Meditopia''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.9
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
screenshot: https://apis.io/screenshots/meditopia/meditopia-2026-10-11T190936.png
security:
- kind: domain-security
  name: Meditopia Domain Security
  slug: meditopia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meditopia
tags:
- Company
- Consumer
- Mental Health
- Wellbeing
- Meditation
- Wellness
- Employee Assistance Program
- Digital Health
- Mobile App
website: https://meditopia.com/en/
---
