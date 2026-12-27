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
  href: https://artifacts.apis.io/mozi/security/mozi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mozi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mozi.app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mozi.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mozi.app/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://mozi.app/faqs
- group: start
  title: ''
  type: SignUp
  url: https://tinyurl.com/mozi-home-page
- group: commercial
  href: https://artifacts.apis.io/mozi/terms/mozi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mozi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mozi/privacy/mozi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mozi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mozi/eligibility/mozi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mozi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mozi/ai-preferences/mozi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mozi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mozi/data-license/mozi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mozi-data-license.yml
created: '2026-07-17'
description: Mozi is a private social network mobile app founded by Twitter and Medium co-founder Ev Williams and Molly DeWolf Swenson, and backed by Obvious Ventures. Rather than public profiles or follower counts, Mozi privately matches your phone contacts so you learn when friends are in the same city, attending the same events, or checking in nearby — designed to spark in-person "social serendipity" and get people off their screens. Launched in December 2024 and available in 135+ countries, Mozi is a consumer iOS/Android application with no public developer program, API, or SDK surface at this time.
image: https://mozi.app/favicon.ico
layout: provider
modified: '2026-07-20'
name: Mozi
nav: Providers
network: true
overview: 'Mozi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Network, Consumer App, Mobile, and Privacy.


  Mozi''s developer surface includes support, signup flow, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mozi/mozi-2026-08-07T184410.png
security:
- kind: domain-security
  name: Mozi Domain Security
  slug: mozi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mozi
tags:
- Company
- Social Network
- Consumer App
- Mobile
- Privacy
- Contacts
- Event
- Location
website: https://mozi.app
---
