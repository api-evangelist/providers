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
  type: Website
  url: https://fishbrain.com
- group: company
  title: ''
  type: Blog
  url: https://fishbrain.com/blog
- group: operate
  title: ''
  type: Support
  url: https://fishbrainhelp.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fishbrain.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fishbrain.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fishbrain.com/pro
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fishbrain
- group: auth
  href: https://artifacts.apis.io/fishbrain/well-known/fishbrain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fishbrain-security.txt
- group: agent
  href: https://artifacts.apis.io/fishbrain/well-known/fishbrain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fishbrain-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fishbrain/security/fishbrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fishbrain-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fishbrain/security/fishbrain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fishbrain-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://fishbrain.com/security
- group: commercial
  href: https://artifacts.apis.io/fishbrain/terms/fishbrain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fishbrain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fishbrain/privacy/fishbrain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fishbrain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fishbrain/eligibility/fishbrain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fishbrain-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fishbrain/ai-preferences/fishbrain-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fishbrain-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fishbrain/data-license/fishbrain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fishbrain-data-license.yml
created: '2026-07-17'
description: Fishbrain is a Stockholm-based consumer technology company behind the largest social network and mobile app for recreational anglers, with a community of around 20 million fishermen and roughly 14 million logged catch locations. The app blends a social feed, a digital catch logbook with AI-powered species recognition, depth charts (from Garmin), local fishing reports with weather and bait intelligence, an AI-driven fishing-spot prediction map, and a searchable database of fishing regulations covering seasons, bag limits, and size rules. Fishbrain monetizes through a Fishbrain Pro subscription and is backed by Northzone and Seedcamp. It exposes no public developer API — api.fishbrain.com is a private backend for the iOS/Android apps — so this profile captures the company's public security, engineering, and web surface rather than an API.
image: https://fishbrain.com/_next/static/media/og_image_homepage.17dqb6i1ii3es.png
layout: provider
modified: '2026-07-19'
name: Fishbrain
nav: Providers
network: true
overview: 'Fishbrain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fishing, Mobile App, and Social Network.


  Fishbrain''s developer surface includes engineering blog, support, pricing, and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fishbrain/fishbrain-2026-10-11T185533.png
security:
- kind: domain-security
  name: Fishbrain Domain Security
  slug: fishbrain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fishbrain Vulnerability Disclosure
  slug: fishbrain-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: fishbrain
tags:
- Company
- Consumer
- Fishing
- Mobile App
- Social Network
- Outdoor Recreation
- Angling
- Sweden
website: https://fishbrain.com
---
