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
  href: https://artifacts.apis.io/redcircle/security/redcircle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redcircle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redcircle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://redcircle.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://redcircle.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.redcircle.com/
- group: company
  title: ''
  type: Blog
  url: https://redcircle.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://redcircle.com/blog/feed
- group: operate
  title: ''
  type: Support
  url: https://support.redcircle.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.redcircle.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redcircle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redcircle.com/privacy
- group: commercial
  href: https://artifacts.apis.io/redcircle/terms/redcircle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/redcircle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/redcircle/privacy/redcircle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redcircle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/redcircle/eligibility/redcircle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/redcircle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/redcircle/ai-preferences/redcircle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/redcircle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/redcircle/data-license/redcircle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/redcircle-data-license.yml
created: '2026-07-17'
description: RedCircle is a podcast advertising, hosting, and monetization platform founded in 2018 that turns podcast host-read endorsements into measurable results for brands and creators. For podcasters it provides podcast hosting, RSS distribution to directories, dynamic ad insertion, a cross-promotions marketplace, instant payouts, automated transcript and video generation, and audience analytics. For brands it operates a fully managed host-read ad platform that pairs proprietary data with authentic creator voices to run and measure campaigns at scale. RedCircle also documents OpenRAP, its remote ad-pipeline / VAST configuration for dynamic ad insertion. The platform is offered as SaaS tiers (Growth, Pro, and Enterprise) rather than as a public developer API; there is no published developer portal, OpenAPI, or SDK.
image: https://app.redcircle.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: RedCircle
nav: Providers
network: true
overview: 'RedCircle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Podcasts, Podcast Hosting, Podcast Advertising, and Advertising.


  RedCircle''s developer surface includes pricing, signup flow, engineering blog, support, and 12 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.8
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
screenshot: https://apis.io/screenshots/redcircle/redcircle-2026-10-11T192416.png
security:
- kind: domain-security
  name: RedCircle Domain Security
  slug: redcircle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redcircle
tags:
- Company
- Podcasts
- Podcast Hosting
- Podcast Advertising
- Advertising
- Monetization
- Dynamic Ad Insertion
- Creator Economy
- Media
website: https://redcircle.com/
---
