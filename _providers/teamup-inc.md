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
  href: https://artifacts.apis.io/teamup-inc/security/teamup-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamup-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fanzapp.io
- group: other
  title: fanZ on the App Store (iOS)
  type: AppStore
  url: https://apps.apple.com/us/app/fanz-fantasy-football-scores/id6444231720
- group: other
  title: fanZ on Google Play (Android)
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.fanzapp
created: '2026-07-17'
description: TeamUp Inc. operates fanZ (fanzapp.io), a gamified football (soccer) fan-engagement mobile app for iOS and Android. fanZ combines fantasy football (fantaZ), social following of teams, leagues and players, prediction challenges and mini-games, a rewards system of points, badges and digital collectibles, an official merchandise store, and global leaderboards, plus news, match highlights and video content. The product is a consumer-facing mobile application operated by Wathbah for Information Technology and backed by 500 Global; no public developer API, documentation, or developer portal was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teamup-inc.png
layout: provider
modified: '2026-07-21'
name: fanZ
nav: Providers
network: true
overview: fanZ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Football, Fan Engagement, and Fantasy Sports.
random_paper: 11
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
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
screenshot: https://apis.io/screenshots/teamup-inc/teamup-inc-2026-09-02T162655.png
security:
- kind: domain-security
  name: fanZ Domain Security
  slug: teamup-inc-domain-security
  summary_line: TLSv1.3
slug: teamup-inc
tags:
- Company
- Sports
- Football
- Fan Engagement
- Fantasy Sports
- Gaming
- Mobile
- Consumer
website: https://fanzapp.io
---
