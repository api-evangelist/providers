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
  url: https://outschool.com
- group: start
  title: ''
  type: SignUp
  url: https://outschool.com/users/signup
- group: start
  title: ''
  type: Login
  url: https://outschool.com/users/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outschool.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outschool.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.outschool.com/
- group: company
  title: ''
  type: Blog
  url: https://outschool.com/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://outschool.com/trust
- group: auth
  href: https://artifacts.apis.io/outschool/security/outschool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outschool-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/outschool/terms/outschool-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outschool-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outschool/privacy/outschool-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outschool-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outschool/eligibility/outschool-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outschool-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/outschool/ai-preferences/outschool-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/outschool-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/outschool/data-license/outschool-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outschool-data-license.yml
created: '2026-07-17'
description: Outschool is an education-technology marketplace for live, small-group online classes for learners ages 3-18. It connects families and independent teachers across 140,000+ subjects — from math and coding to art, music, and hobbies — offered as one-time sessions, ongoing courses, camps, and social clubs delivered over live video. Outschool also serves schools and districts through its for-organizations program. Backed by Bond Capital, Lightspeed Venture Partners, Union Square Ventures, and Y Combinator, the platform is a consumer web application; it exposes no publicly documented developer API. The site is powered by an internal, undocumented GraphQL endpoint (outschool.com/graphql) used only by its own front end and largely blocked to crawlers. This profile is an API Evangelist network company record enriched from the provider's public web surface.
image: https://static2.outschool.com/master/public/images/OS_Favicon_32px.75e56fd0248e0ab17d2405baba9a49df.svg
layout: provider
modified: '2026-07-20'
name: Outschool
nav: Providers
network: true
overview: 'Outschool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, E-Learning, Education, and Marketplace.


  Outschool''s developer surface includes signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outschool/outschool-2026-08-07T191104.png
security:
- kind: domain-security
  name: Outschool Domain Security
  slug: outschool-domain-security
  summary_line: TLSv1.3 · DMARC
slug: outschool
tags:
- Company
- EdTech
- E-Learning
- Education
- Marketplace
- Kids
- K-12
- Homeschool
website: https://outschool.com
---
