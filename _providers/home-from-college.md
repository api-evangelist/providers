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
  href: https://artifacts.apis.io/home-from-college/security/home-from-college-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/home-from-college-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.homefromcollege.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.homefromcollege.com/company/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.homefromcollege.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.homefromcollege.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.homefromcollege.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.homefromcollege.com/resources/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homefromcollege.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homefromcollege.com/client-terms
- group: commercial
  href: https://artifacts.apis.io/home-from-college/terms/home-from-college-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/home-from-college-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/home-from-college/privacy/home-from-college-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/home-from-college-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/home-from-college/eligibility/home-from-college-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/home-from-college-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/home-from-college/ai-preferences/home-from-college-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/home-from-college-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/home-from-college/data-license/home-from-college-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/home-from-college-data-license.yml
created: '2026-07-17'
description: Home From College (H\FC) is an AI-powered growth platform that connects college students with paid work from consumer brands. Students earn money and build professional experience through microGIGs (quick paid tasks such as app installs, surveys, product feedback, and social sharing with instant payment) and GIGs (larger, ongoing opportunities including content creation, brand-ambassador roles, product testing, and internships), while brands reach and activate Gen Z talent for marketing campaigns. Backed by GV, Home From College runs a two-sided marketplace across a student mobile app and a brand-facing web platform. No public developer program, API documentation, or SDKs were found during enrichment.
image: https://homefromcollege.com/og-images/og-image.png
layout: provider
modified: '2026-07-19'
name: Home From College
nav: Providers
network: true
overview: 'Home From College is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, Gen Z, and Creator Economy.


  Home From College''s developer surface includes pricing, signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.01
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/home-from-college/home-from-college-2026-07-25T221332.png
security:
- kind: domain-security
  name: Home From College Domain Security
  slug: home-from-college-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: home-from-college
tags:
- Company
- Consumer
- Marketplace
- Gen Z
- Creator Economy
- Gig Economy
- Students
- Marketing
- Influencer Marketing
website: https://www.homefromcollege.com
---
