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
  href: https://artifacts.apis.io/resolution-games/security/resolution-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolution-games-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.resolutiongames.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.resolutiongames.com/blog?format=rss
- group: company
  title: ''
  type: Website
  url: https://www.resolutiongames.com/
- group: company
  title: ''
  type: Blog
  url: https://resolutiongames.com/blog
- group: operate
  title: ''
  type: Support
  url: https://resolutiongames.zendesk.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resolutiongames.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resolutiongames.com/privacy
- group: commercial
  href: https://artifacts.apis.io/resolution-games/terms/resolution-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/resolution-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/resolution-games/privacy/resolution-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resolution-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resolution-games/eligibility/resolution-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/resolution-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/resolution-games/ai-preferences/resolution-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/resolution-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/resolution-games/data-license/resolution-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/resolution-games-data-license.yml
created: '2026-07-17'
description: Resolution Games is a Stockholm-based studio building games for virtual, augmented, and mixed reality platforms including Meta Quest, Apple Vision Pro, and PlayStation VR. Its titles include Demeo, Spatial Ops, Blaston, Bait!, and Ultimechs. The company is venture-backed (Creandum, GV, Partech) and runs a consumer-facing games business. It publishes no public developer API, SDK, or developer portal; this API Evangelist profile tracks its public web properties (blog, support, legal pages) for discovery and enrichment.
image: https://www.resolutiongames.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Resolution Games
nav: Providers
network: true
overview: 'Resolution Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Games, Gaming, and Virtual Reality.


  Resolution Games'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/resolution-games/resolution-games-2026-09-02T153542.png
security:
- kind: domain-security
  name: Resolution Games Domain Security
  slug: resolution-games-domain-security
  summary_line: TLSv1.3 · DMARC
slug: resolution-games
tags:
- Company
- Consumer
- Games
- Gaming
- Virtual Reality
- Augmented Reality
- Mixed Reality
- Entertainment
website: https://www.resolutiongames.com/
---
