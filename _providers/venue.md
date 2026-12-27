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
  href: https://artifacts.apis.io/venue/security/venue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venue.live
- group: company
  title: ''
  type: Blog
  url: https://venue.live/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://venue.live/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://venue.live/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venue.live/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://venuelive.notion.site/Venue-Help-Section-52d268a8fde344d3b6151b1842b2f6c7
- group: start
  title: ''
  type: Login
  url: https://app.venue.live/dashboard/login
- group: commercial
  href: https://artifacts.apis.io/venue/terms/venue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/venue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/venue/privacy/venue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/venue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/venue/eligibility/venue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/venue-eligibility.yml
created: '2026-07-17'
description: Venue is an all-in-one internal communications platform that makes it easy for teams to host, organize, and share all hands, webinars, AMAs, and fireside chats. It combines HD live streaming, recording, automatic transcription and summarization, branded Q&A, engagement tracking, and Channels for centralizing events and videos. Aimed at internal comms and employer-brand teams at companies like Shopify, PwC, Wealthsimple, and Yelp, Venue is a Toronto-based, Accel- and Y Combinator-backed productivity company. As of this enrichment pass Venue publishes no public developer API, SDK, or API documentation surface — this profile captures its identity, website properties, and domain security posture.
image: https://cdn.prod.website-files.com/640a339a2066db0f1678339f/641475bde77ff9428221f80a_venue-og.png
layout: provider
modified: '2026-07-21'
name: Venue
nav: Providers
network: true
overview: 'Venue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Internal Communications, Video, and Webinars.


  Venue''s developer surface includes engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.9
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
screenshot: https://apis.io/screenshots/venue/venue-2026-09-02T165648.png
security:
- kind: domain-security
  name: Venue Domain Security
  slug: venue-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: venue
tags:
- Company
- Productivity
- Internal Communications
- Video
- Webinars
- Event
- Live Streaming
website: https://venue.live
---
