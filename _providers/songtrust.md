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
  href: https://artifacts.apis.io/songtrust/security/songtrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/songtrust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.songtrust.com
- group: other
  title: ''
  type: Application
  url: https://app.songtrust.com
- group: start
  title: ''
  type: Signup
  url: https://app.songtrust.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.songtrust.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.songtrust.com/pricing
- group: other
  title: ''
  type: Features
  url: https://www.songtrust.com/features
- group: other
  title: ''
  type: PublishingAdministration
  url: https://www.songtrust.com/publishing-administration
- group: other
  title: ''
  type: MusicPublishing101
  url: https://www.songtrust.com/music-publishing-101
- group: other
  title: ''
  type: ResourceCenter
  url: https://www.songtrust.com/resource-center
- group: company
  title: ''
  type: Blog
  url: https://blog.songtrust.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.songtrust.com
- group: operate
  title: ''
  type: Support
  url: https://help.songtrust.com/hc/en-us/requests/new
- group: operate
  title: ''
  type: ContactSales
  url: https://www.songtrust.com/contact-sales
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.songtrust.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.songtrust.com/privacy-policy
- group: other
  title: ''
  type: ParentCompany
  url: https://downtownmusic.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Songtrust
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/songtrust
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/songtrust
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/songtrust
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@songtrust
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/songtrust
- group: commercial
  href: https://artifacts.apis.io/songtrust/terms/songtrust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/songtrust-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/songtrust/privacy/songtrust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/songtrust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/songtrust/eligibility/songtrust-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/songtrust-eligibility.yml
created: '2026-05-25'
description: Songtrust is a New York City-based music publishing administration platform and a Downtown Music company. The service helps songwriters, producers, composers, and independent publishers register their compositions and collect global publishing royalties — including performance, mechanical, digital, micro-sync, and neighboring rights — through a network of 65+ collection societies and pay sources across 240 countries and territories. Songtrust's web-based dashboard provides song registration, catalog management, writer and publisher splits, royalty statement matching, metadata enrichment, weekly song monitoring, and quarterly payouts, while letting clients retain 100% ownership of their copyrights. The commercial model is a one-time $100 sign-up fee per songwriter plus 15% of collected performance royalties and 20% of non-performance royalties — positioned as a transparent flat-rate alternative to traditional publisher deals. As of this profile, Songtrust does not expose a public
  developer API, OpenAPI specification, SDK, or partner integration portal; the platform is consumed exclusively through the Songtrust client dashboard at app.songtrust.com. Integrations and data exchange with PROs, mechanical rights societies, DSPs, and Downtown sister companies are operated internally rather than through a documented public surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/songtrust.png
layout: provider
modified: '2026-05-25'
name: Songtrust
nav: Providers
network: true
overview: 'Songtrust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music Publishing, Publishing Administration, Royalty Collection, Performance Royalties, and Mechanical Royalties.


  Songtrust''s developer surface includes signup flow, pricing, engineering blog, support, GitHub presence, YouTube channel, and 20 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/songtrust/songtrust-2026-06-20T194206.png
security:
- kind: domain-security
  name: Songtrust Domain Security
  slug: songtrust-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: songtrust
tags:
- Music Publishing
- Publishing Administration
- Royalty Collection
- Performance Royalties
- Mechanical Royalties
- Songwriters
- Composers
- Music Rights
- Copyright
- Pro
- Collection Societies
- Music Metadata
- Catalog Management
- Downtown Music
- Entertainment
website: https://www.songtrust.com
---
