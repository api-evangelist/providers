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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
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
artifact_total: 35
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
- group: design
  href: https://artifacts.apis.io/igdb/rules/igdb-rules.yml
  title: ''
  type: Spectral
  url: rules/igdb-rules.yml
- group: design
  href: https://artifacts.apis.io/igdb/json-ld/igdb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/igdb-context.jsonld
- group: design
  href: https://artifacts.apis.io/igdb/vocabulary/igdb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/igdb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/igdb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/igdb/data-model/igdb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/igdb-data-model.yml
- group: design
  href: https://artifacts.apis.io/igdb/errors/igdb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/igdb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/igdb/conformance/igdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/igdb-conformance.yml
- group: other
  href: https://artifacts.apis.io/igdb/hosts/igdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/igdb-hosts.yml
- group: build
  href: https://artifacts.apis.io/igdb/integrations/igdb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/igdb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/igdb/vendors/igdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/igdb-vendors.yml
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
coverage:
  checked: '2026-12-09'
  detail: OpenAPI documentation link https://igdb-openapi.s-crypt.co/ returns HTTP 403, indicating authentication required.
  evidence:
  - status: 403
    url: https://igdb-openapi.s-crypt.co/
  reason: auth-required
  state: gated
created: '2025-02-08'
description: IGDB (Internet Game Database) is the world's most comprehensive video game database, offering developers, publishers, and gamers access to detailed information about games, companies, platforms, genres, media assets, releases, and searchable cross‑entity data. Its API provides up‑to‑date, structured data that powers applications, analytics, and community features across the gaming ecosystem. IGDB (Internet Game Database) is the world's most comprehensive video game database. The IGDB API provides access to a complete, holistic, accurate, and up-to-date data representation of the video game market, including game products, consumer opinions, and gaming industry information.
finops:
- has_sources: false
  method: generated
  name: IGDB Finops
  primary_unit: request
  service_category: API
  slug: igdb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/igdb.png
json_schemas:
- name: ApicalypseQuery
  property_count: 0
  slug: igdb-apicalypse-query
- name: Company
  property_count: 6
  slug: igdb-company
- name: Cover
  property_count: 6
  slug: igdb-cover
- name: Game
  property_count: 12
  slug: igdb-game
- name: Genre
  property_count: 4
  slug: igdb-genre
- name: Platform
  property_count: 6
  slug: igdb-platform
- name: ReleaseDate
  property_count: 6
  slug: igdb-release-date
jsonld:
- class_count: 7
  name: Igdb Context
  property_count: 27
  slug: igdb-context
layout: provider
modified: '2026-05-19'
name: IGDB
nav: Providers
network: true
overview: 'IGDB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Companies API, Games API, Genres API, and 5 more. Tagged areas include Entertainment, Game Database, Gaming, Video Games, and Genres.


  The IGDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IGDB''s developer surface includes authentication, developer portal, documentation, support, and 16 more developer resources.'
plans:
- name: IGDB Plans Pricing
  plan_count: 3
  slug: igdb-plans-pricing
random_paper: 6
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
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 64.3
    catalog_earned_first_party: 0.0
    catalog_gap: 50.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 8.3
    contract_quality: 69.1
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 3
skills:
- name: igdb-companies-search-and-involved
  slug: igdb-companies-search-and-involved
  url: https://artifacts.apis.io/igdb/skills/igdb-companies-search-and-involved.md
- name: igdb-fetch-media
  slug: igdb-fetch-media
  url: https://artifacts.apis.io/igdb/skills/igdb-fetch-media.md
- name: igdb-query-multiple-resources
  slug: igdb-query-multiple-resources
  url: https://artifacts.apis.io/igdb/skills/igdb-query-multiple-resources.md
slug: igdb
tags:
- Entertainment
- Game Database
- Gaming
- Video Games
- Genres
- Release Data
website: https://www.igdb.com/
---
