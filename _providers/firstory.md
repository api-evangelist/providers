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
  href: https://artifacts.apis.io/firstory/security/firstory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstory.me
- group: commercial
  title: ''
  type: Pricing
  url: https://firstory.me/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://firstory.me/en/blog
- group: operate
  title: Help Center
  type: Support
  url: https://help.firstory.me
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstory.me/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstory.me/en/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://studio.firstory.me/signup
- group: start
  title: ''
  type: Login
  url: https://studio.firstory.me/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Firstory
- group: agent
  href: https://artifacts.apis.io/firstory/llms/firstory-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/firstory-llms.txt
- group: auth
  href: https://artifacts.apis.io/firstory/security/firstory-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/firstory-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/firstory/terms/firstory-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firstory-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firstory/privacy/firstory-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firstory-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firstory/eligibility/firstory-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firstory-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/firstory/ai-preferences/firstory-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/firstory-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/firstory/data-license/firstory-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firstory-data-license.yml
created: '2026-07-17'
description: Firstory is a podcast hosting and monetization platform for creators, holding the leading share of the Mandarin-language podcast market and a growing presence across the Asia-Pacific region with over 14,000 shows. Creators upload an episode once and distribute it to Apple Podcasts, Spotify, KKBOX, YouTube, Amazon Music, Pocket Casts, and more than ten other players, then use AI Studio to auto-generate transcripts, summaries, highlights, and newsletter drafts. Firstory layers on second-by-second analytics, dynamic ad insertion, membership subscriptions, listener donations, cross-promotion, a personal website builder, the Flink universal link, and embeddable players. It does not publish a public developer API; this profile captures the company's public surface and infrastructure signals.
image: https://avatars.githubusercontent.com/u/36988299?v=4
layout: provider
modified: '2026-07-19'
name: Firstory
nav: Providers
network: true
overview: 'Firstory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Podcasts, Podcast Hosting, Media, and Audio.


  Firstory''s developer surface includes pricing, engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firstory/firstory-2026-07-25T214625.png
security:
- kind: domain-security
  name: Firstory Domain Security
  slug: firstory-domain-security
  summary_line: TLSv1.3 · DMARC
slug: firstory
tags:
- Company
- Podcasts
- Podcast Hosting
- Media
- Audio
- Monetization
- Analytics
- Creator Tools
- Asia Pacific
website: https://firstory.me
---
