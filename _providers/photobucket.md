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
  type: BlogRSS
  url: https://blog.photobucket.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/photobucket/security/photobucket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photobucket-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photobucket.com
- group: start
  title: ''
  type: SignUp
  url: https://app.photobucket.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.photobucket.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://photobucket.com/plans
- group: operate
  title: ''
  type: Support
  url: https://support.photobucket.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photobucket.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photobucket.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Photobucket
- group: commercial
  href: https://artifacts.apis.io/photobucket/terms/photobucket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/photobucket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/photobucket/privacy/photobucket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/photobucket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/photobucket/eligibility/photobucket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/photobucket-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/photobucket/ai-preferences/photobucket-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/photobucket-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/photobucket/data-license/photobucket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/photobucket-data-license.yml
created: '2026-07-17'
description: 'Photobucket is a consumer image and video hosting service founded in 2003 and now operated by Photobucket Inc. of Seattle. It provides cloud photo/video storage, organization, and private group sharing through subscription plans (My Bucket and +Group Buckets, each including 1TB of storage) alongside a free tier. Historically one of the largest image-hosting platforms on the early social web, Photobucket opened a public developer API in 2008, but no current public/documented API surface could be found during enrichment: the developer portal is bot-blocked, the GitHub organization holds only forks and hiring challenges (no official SDK), and the app runs as a single-page application with no published /.well-known/ discovery documents. Added to the API Evangelist network as a portfolio company of Trinity Ventures.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/photobucket.png
layout: provider
modified: '2026-10-06'
name: Photobucket
nav: Providers
network: true
overview: 'Photobucket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Photo Sharing, Image Hosting, and Video Sharing.


  Photobucket''s developer surface includes signup flow, pricing, support, and 12 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/photobucket/photobucket-2026-09-02T151155.png
security:
- kind: domain-security
  name: Photobucket Domain Security
  slug: photobucket-domain-security
  summary_line: TLSv1.3 · DMARC
slug: photobucket
tags:
- Company
- Consumer
- Photo Sharing
- Image Hosting
- Video Sharing
- Cloud Storage
- Media
website: https://photobucket.com
---
