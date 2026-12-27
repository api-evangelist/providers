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
  type: Website
  url: https://anchor.fm
- group: auth
  href: https://artifacts.apis.io/anchor/security/anchor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anchor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.anchor.fm
created: '2026-07-17'
description: Anchor was a podcast creation, hosting, distribution, and monetization platform (anchor.fm), founded in 2015 and backed by GV (Google Ventures) among others. Spotify acquired Anchor in 2019 and folded it into its creator tooling, later rebranding the product to Spotify for Podcasters and then Spotify for Creators. The anchor.fm domain now 302-redirects to Spotify's creator product (podcasters.spotify.com / creators.spotify.com); Anchor never published a standalone public developer API, and it no longer operates as an independent company. This profile was surfaced as a portfolio company of gv and added to the API Evangelist network as a stub lead; enrichment confirms it is an acquired/absorbed brand with no independent developer surface to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anchor.png
layout: provider
modified: '2026-07-17'
name: Anchor *
nav: Providers
network: true
overview: Anchor * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Podcasts, Podcast Hosting, and Audio.
random_paper: 35
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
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
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anchor/anchor-2026-07-25T200157.png
security:
- kind: domain-security
  name: Anchor * Domain Security
  slug: anchor-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: anchor
tags:
- Company
- Consumer
- Podcasts
- Podcast Hosting
- Audio
- Creator Tools
- Media
- Acquired
website: https://anchor.fm
---
