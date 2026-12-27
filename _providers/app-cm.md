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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://app-cm.co.jp/news/
- group: auth
  href: https://artifacts.apis.io/app-cm/security/app-cm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/app-cm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://app-cm.co.jp
- group: operate
  title: ''
  type: Support
  url: https://www.app-cm.co.jp/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.app-cm.co.jp/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.app-cm.co.jp/privacy/
- group: build
  href: https://artifacts.apis.io/app-cm/packages/app-cm-packages.yml
  title: ''
  type: Packages
  url: packages/app-cm-packages.yml
- group: commercial
  href: https://artifacts.apis.io/app-cm/plans/app-cm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/app-cm-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/app-cm/llms/app-cm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/app-cm-llms.txt
- group: commercial
  href: https://artifacts.apis.io/app-cm/terms/app-cm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/app-cm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/app-cm/privacy/app-cm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/app-cm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/app-cm/eligibility/app-cm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/app-cm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/app-cm/ai-preferences/app-cm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/app-cm-ai-preferences.yml
coverage:
  checked: '2026-08-12'
  detail: App-CM markets an iOS/Android publisher SDK — the FAQ states publishers integrate the video ad unit via SDK — but the only documented way to obtain it is the contact form, after which a sales rep opens an account; there is no developer portal, no download, no reference, and no package in npm/PyPI/CocoaPods/Maven Central.
  evidence:
  - status: 200
    url: https://www.app-cm.co.jp/faq/
  - status: 200
    url: https://www.app-cm.co.jp/contact/
  - status: 404
    url: https://app-cm.co.jp/openapi.json
  - status: 404
    url: https://app-cm.co.jp/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'App-CM, Inc. (株式会社アップシーエム) is a Tokyo-based technology company that operates a proprietary video-advertising delivery platform for smartphones, using in-house compression, delivery, and targeting-algorithm technology to serve video ads smoothly in mobile environments. App-CM also develops and publishes consumer mobile apps including FriendQuiz, SunQ, and Shakin. The company is backed by 500 Global and is profiled in the API Evangelist network. It ships a publisher-side iOS/Android video ad SDK, but distributes it only through a sales conversation: there is no public API, developer portal, SDK download, package-registry release, or machine-readable specification, and every /.well-known/ discovery path returns 404. This profile captures its identity, commercial model, and security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/app-cm.png
layout: provider
modified: '2026-10-06'
name: App-CM
nav: Providers
network: true
overview: 'App-CM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Video Advertising, AdTech, and Mobile.


  App-CM''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: App-CM Plans Pricing
  plan_count: 0
  slug: app-cm-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/app-cm/app-cm-2026-07-25T200700.png
security:
- kind: domain-security
  name: App-CM Domain Security
  slug: app-cm-domain-security
  summary_line: TLSv1.3
slug: app-cm
tags:
- Company
- Advertising
- Video Advertising
- AdTech
- Mobile
- Consumer App
- Platform
- Japan
website: https://app-cm.co.jp
---
