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
  href: https://artifacts.apis.io/palmstreet/security/palmstreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palmstreet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://palmstreet.app
- group: start
  title: ''
  type: SignUp
  url: https://palmstreet.onelink.me/qJo2
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.palmstreet.app/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:info@palmstreet.app
- group: operate
  title: ''
  type: Community
  url: https://www.palmstreet.app/community-guidelines
- group: other
  href: https://artifacts.apis.io/palmstreet/privacy/palmstreet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palmstreet-privacy-policy.yml
created: '2026-07-17'
description: Palmstreet is a live shopping marketplace where sellers host interactive live-stream sales and buyers browse more than a million listings across rare plants, handmade goods, vintage items, jewelry, crystals, coins, fashion, beauty, aquatics, reptiles, and designer toys. The platform pairs real-time video commerce with a traditional marketplace, free seller onboarding, and Seller Hub inventory tooling. Backed by Craft Ventures, Palmstreet operates as a consumer mobile app (iOS/Android) and web storefront. No public developer API, documentation portal, or partner API surface is published as of this enrichment pass; this profile captures the company identity and public web properties only.
image: https://www.palmstreet.app/images/market/logo_with_text.svg
layout: provider
modified: '2026-07-20'
name: Palmstreet
nav: Providers
network: true
overview: 'Palmstreet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Live Shopping, E-Commerce, and Collectibles.


  Palmstreet''s developer surface includes signup flow, support, and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palmstreet/palmstreet-2026-08-07T191326.png
security:
- kind: domain-security
  name: Palmstreet Domain Security
  slug: palmstreet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: palmstreet
tags:
- Company
- Marketplace
- Live Shopping
- E-Commerce
- Collectibles
- Live Streaming
- Consumer
- Plants
website: https://palmstreet.app
---
