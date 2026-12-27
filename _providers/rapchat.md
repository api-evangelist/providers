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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://rapchat.com
- group: start
  title: ''
  type: SignUp
  url: https://rapchat.com/signup
- group: start
  title: ''
  type: Login
  url: https://rapchat.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://rapchat.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://rapchat.com/support
- group: company
  title: ''
  type: Blog
  url: https://rapchat.com/resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rapchat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rapchat.com/privacy
- group: agent
  href: https://artifacts.apis.io/rapchat/llms/rapchat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rapchat-llms.txt
- group: other
  href: https://artifacts.apis.io/rapchat/well-known/rapchat-well-known.yml
  title: ''
  type: ContentSignal
  url: well-known/rapchat-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rapchat/well-known/rapchat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rapchat-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rapchat/security/rapchat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rapchat-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rapchat/terms/rapchat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rapchat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rapchat/privacy/rapchat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rapchat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rapchat/eligibility/rapchat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rapchat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rapchat/ai-preferences/rapchat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rapchat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rapchat/data-license/rapchat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rapchat-data-license.yml
created: '2026-07-17'
description: Rapchat is a mobile-first music creation platform for artists, rappers, singers, and producers, founded in 2014. Creators use the Rapchat iOS and Android apps to find professionally-produced beats from top producers, record studio-quality vocals with effects and audio filters, write lyrics, join music challenges, collaborate, and share finished songs with a creator community. The platform reports 15M+ creators, 100M+ tracks, and over one billion plays, and offers free web-based artist tools (rap name generator, lyric generator, rhyme finder, BPM mood guide) alongside Free, Premium, and Pro subscription tiers. Rapchat is a portfolio company of 500 Global. As of this profile the company exposes no public developer API, SDK, or developer portal; its /api endpoint is an internal application backend (HTTP 403).
image: https://cdn.rapchat.me/images/logo-white-2048.jpg
layout: provider
modified: '2026-07-20'
name: Rapchat
nav: Providers
network: true
overview: 'Rapchat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Creation, Audio, and Beats.


  Rapchat''s developer surface includes signup flow, pricing, support, engineering blog, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 13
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
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rapchat/rapchat-2026-09-02T152849.png
security:
- kind: domain-security
  name: Rapchat Domain Security
  slug: rapchat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rapchat
tags:
- Company
- Music
- Music Creation
- Audio
- Beats
- Recording
- Consumer App
- Mobile App
- Creator Tools
website: https://rapchat.com
---
