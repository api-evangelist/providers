---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IGDB Agentic Access
  operation_count: 17
  slug: igdb-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Companies and developers/publishers in the gaming industry.
  name: IGDB Companies API
  slug: igdb-companies-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Video game records and related metadata.
  name: IGDB Games API
  slug: igdb-games-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Game genres and themes.
  name: IGDB Genres API
  slug: igdb-genres-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Covers, screenshots, artworks, and other media.
  name: IGDB Media API
  slug: igdb-media-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Gaming platforms and hardware.
  name: IGDB Platforms API
  slug: igdb-platforms-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Reference data such as keywords, collections, and franchises.
  name: IGDB Reference API
  slug: igdb-reference-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Release dates and regional releases.
  name: IGDB Releases API
  slug: igdb-releases-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: declared
  description: Cross-entity search.
  name: IGDB Search API
  slug: igdb-search-api
artifact_total: 24
collections:
- collection_type: open
  name: IGDB Companies API
  slug: open-igdb-companies-api
- collection_type: open
  name: IGDB Companies Games API
  slug: open-igdb-games-api
- collection_type: open
  name: IGDB Companies Genres API
  slug: open-igdb-genres-api
- collection_type: open
  name: IGDB Companies Media API
  slug: open-igdb-media-api
- collection_type: open
  name: IGDB Companies Platforms API
  slug: open-igdb-platforms-api
- collection_type: open
  name: IGDB Companies Reference API
  slug: open-igdb-reference-api
- collection_type: open
  name: IGDB Companies Releases API
  slug: open-igdb-releases-api
- collection_type: open
  name: IGDB Companies Search API
  slug: open-igdb-search-api
- collection_type: open
  name: IGDB API
  slug: open-igdb
common:
- group: commercial
  href: https://artifacts.apis.io/igdb/plans/igdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/igdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/igdb/rate-limits/igdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/igdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/igdb/finops/igdb-finops.yml
  title: ''
  type: FinOps
  url: finops/igdb-finops.yml
- group: agent
  href: https://artifacts.apis.io/igdb/agentic-access/igdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/igdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/igdb/security/igdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/igdb/authentication/igdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/igdb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.igdb.com/
- group: start
  title: ''
  type: Portal
  url: https://www.igdb.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.igdb.com/
- group: operate
  title: ''
  type: Support
  url: https://www.igdb.com/contact
created: '2025-02-08'
description: IGDB (Internet Game Database) is the world's most comprehensive video game database. The IGDB API provides access to a complete, holistic, accurate, and up-to-date data representation of the video game market, including game products, consumer opinions, and gaming industry information.
finops:
- has_sources: false
  method: generated
  name: IGDB Finops
  primary_unit: request
  service_category: API
  slug: igdb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/igdb.png
layout: provider
modified: '2026-05-19'
name: IGDB
nav: Providers
network: true
overview: 'IGDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Companies API, Games API, Genres API, and 5 more. Tagged areas include Entertainment, Game Database, Gaming, and Video Games.


  The IGDB catalog on APIs.io includes 1 Spectral governance ruleset.


  IGDB''s developer surface includes authentication, developer portal, documentation, support, and 6 more developer resources.'
plans:
- name: IGDB Plans Pricing
  plan_count: 3
  slug: igdb-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: IGDB Rate Limits
  slug: igdb-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: IGDB API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: igdb-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 54.3
    developer_ergonomics: 35.7
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/igdb/igdb-2026-06-20T183218.png
security:
- kind: authentication
  name: IGDB Authentication
  slug: igdb-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: IGDB Domain Security
  slug: igdb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: igdb
tags:
- Entertainment
- Game Database
- Gaming
- Video Games
website: https://www.igdb.com/
---
