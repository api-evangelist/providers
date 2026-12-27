---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/baton-media/security/baton-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baton-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baton.media/
- group: start
  title: ''
  type: SignUp
  url: https://baton.media/signup
- group: start
  title: ''
  type: Login
  url: https://baton.media/login
- group: operate
  title: ''
  type: Support
  url: https://baton.media/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baton.media/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baton.media/privacy-policy
- group: other
  title: Baton for iOS
  type: MobileApp
  url: https://apps.apple.com/app/apple-store/id6476163926
- group: commercial
  href: https://artifacts.apis.io/baton-media/terms/baton-media-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baton-media-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baton-media/eligibility/baton-media-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baton-media-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baton-media/ai-preferences/baton-media-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baton-media-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/baton-media/data-license/baton-media-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baton-media-data-license.yml
- group: other
  href: https://artifacts.apis.io/baton-media/privacy/baton-media-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baton-media-privacy-policy.yml
created: '2026-07-17'
description: Baton is a music collaboration and IP-management platform for unreleased music, built by Baton Media Inc. (New York, Techstars '23). It gives musicians, producers, managers, and talent scouts tools to securely upload, organize, version, and share unreleased tracks, beat packs, and sample libraries across iOS and web. A proprietary media player shows creators exactly who is listening to their material, while collaboration spaces (private, invite-only, or public), an in-app audio studio (looping, pitch shifting, EQ, effects, sample pairing), and a creator-to-fan marketplace support discovery, placement opportunities, and monetization. Baton is building collaboration protocols to track IP rights and automate crediting and compensation across the creator economy. As of this enrichment the company publishes a consumer product (iOS app + web) with no public API, developer portal, or documentation.
image: https://baton.media/images/baton_logo_white.png
layout: provider
modified: '2026-07-18'
name: Baton Media
nav: Providers
network: true
overview: 'Baton Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Collaboration, Creator Economy, and Intellectual Property.


  Baton Media''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.29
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
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/baton-media/baton-media-2026-08-07T162207.png
security:
- kind: domain-security
  name: Baton Media Domain Security
  slug: baton-media-domain-security
  summary_line: TLSv1.2 · DMARC
slug: baton-media
tags:
- Company
- Music
- Music Collaboration
- Creator Economy
- Intellectual Property
- Marketplace
- Audio
- Media
website: https://baton.media/
---
