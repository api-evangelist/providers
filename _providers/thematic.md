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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://hellothematic.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://hellothematic.com/feed/
- group: company
  title: ''
  type: Website
  url: https://hellothematic.com
- group: operate
  title: ''
  type: Support
  url: https://help.hellothematic.com/
- group: company
  title: ''
  type: Blog
  url: https://hellothematic.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hellothematic.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.hellothematic.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellothematic.com/terms-of-use-privacy-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellothematic.com/terms-of-use-privacy-policy/
- group: agent
  href: https://artifacts.apis.io/thematic/llms/thematic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thematic-llms.txt
- group: auth
  href: https://artifacts.apis.io/thematic/security/thematic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thematic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/thematic/terms/thematic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thematic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thematic/privacy/thematic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thematic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thematic/eligibility/thematic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thematic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thematic/ai-preferences/thematic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thematic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thematic/data-license/thematic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thematic-data-license.yml
created: '2026-07-17'
description: Thematic is a copyright-free music licensing platform that connects independent content creators with emerging artists. Creators get a permanent, no-cost license to use tracks in their videos in exchange for including a promotional link in the description, which activates YouTube Content ID whitelisting and prevents copyright claims across YouTube, TikTok, Instagram, Facebook, and podcasts. Premium ($9.99/mo) and Pro ($24.99/mo) plans unlock the full catalog, podcast licensing, and unlimited downloads. Co-founded with YouTube pioneer Michelle Phan, Thematic serves 1M+ creators and 10,000+ independent artists across 220+ countries. Thematic runs a consumer web and mobile app and does not currently publish a public developer API. Backed by 500 Global and Lux Capital.
image: https://api.hellothematic.com/assets/favicon/android-icon-192x192-096765c92c85e6fe480feeda851ba427b1da907f9ca034143538a7a58d69c22d.png
layout: provider
modified: '2026-10-06'
name: Thematic
nav: Providers
network: true
overview: 'Thematic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Licensing, Content Creators, and Creator Economy.


  Thematic''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.48
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.5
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
screenshot: https://apis.io/screenshots/thematic/thematic-2026-09-02T163445.png
security:
- kind: domain-security
  name: Thematic Domain Security
  slug: thematic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thematic
tags:
- Company
- Music
- Music Licensing
- Content Creators
- Creator Economy
- Copyright
- Royalty-Free Music
- Media
- Audio
website: https://hellothematic.com
---
