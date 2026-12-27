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
  href: https://artifacts.apis.io/spacee/security/spacee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacee-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.spacee.co.jp/news/feed
- group: company
  title: ''
  type: Website
  url: https://www.spacee.co.jp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spacee.co.jp/privacy
- group: operate
  title: ''
  type: Support
  url: https://help.spacee.jp/hc/ja
- group: company
  title: ''
  type: Blog
  url: https://www.spacee.co.jp/news/
- group: other
  href: https://artifacts.apis.io/spacee/privacy/spacee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spacee-privacy-policy.yml
created: '2026-07-17'
description: 'Spacee Inc. (株式会社スペイシー) is a Tokyo-based space-sharing and rental marketplace operator in Japan. Its consumer platforms let people discover and book temporary spaces by the hour: Yoyappin, a booking marketplace for meeting rooms, conference rooms, studios, kitchens and event venues across the Tokyo metropolitan area; THE POINT, a premium coworking and creative "third place" for remote workers; and Office Connect, a nationwide search service for shared offices, rental offices, coworking spaces and virtual offices. Spacee also expands via partnerships (e.g. JR West Japan) and acquisitions (GYYM pay-per-use fitness). It operates as a consumer web and mobile marketplace and does not publish a public developer API, SDKs, or API documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spacee.png
layout: provider
modified: '2026-10-06'
name: Spacee
nav: Providers
network: true
overview: 'Spacee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Co-Working, Space Rental, and Marketplace.


  Spacee''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spacee/spacee-2026-09-02T160309.png
security:
- kind: domain-security
  name: Spacee Domain Security
  slug: spacee-domain-security
  summary_line: TLSv1.2 · DMARC
slug: spacee
tags:
- Company
- Real Estate
- Co-Working
- Space Rental
- Marketplace
- Booking
- Workspace
- Japan
website: https://www.spacee.co.jp/
---
