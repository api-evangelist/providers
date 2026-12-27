---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Soundcharts Agentic Access
  operation_count: 32
  slug: soundcharts-agentic-access
  summary_line: 32 operations
api_count: 1
apis:
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Album API from Soundcharts — 4 operation(s) for album.
  name: Soundcharts Album API
  slug: soundcharts-album-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Artist API from Soundcharts — 7 operation(s) for artist.
  name: Soundcharts Artist API
  slug: soundcharts-artist-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Chart API from Soundcharts — 5 operation(s) for chart.
  name: Soundcharts Chart API
  slug: soundcharts-chart-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Metrics API from Soundcharts — 4 operation(s) for metrics.
  name: Soundcharts Metrics API
  slug: soundcharts-metrics-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Playlist API from Soundcharts — 3 operation(s) for playlist.
  name: Soundcharts Playlist API
  slug: soundcharts-playlist-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Radio API from Soundcharts — 3 operation(s) for radio.
  name: Soundcharts Radio API
  slug: soundcharts-radio-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Referential API from Soundcharts — 1 operation(s) for referential.
  name: Soundcharts Referential API
  slug: soundcharts-referential-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Search API from Soundcharts — 1 operation(s) for search.
  name: Soundcharts Search API
  slug: soundcharts-search-api
- baseURL: https://customer.api.soundcharts.com
  baseurl_source: declared
  description: The Song API from Soundcharts — 4 operation(s) for song.
  name: Soundcharts Song API
  slug: soundcharts-song-api
artifact_total: 27
collections:
- collection_type: open
  name: Soundcharts Album API
  slug: open-soundcharts-album-api
- collection_type: open
  name: Soundcharts Album Artist API
  slug: open-soundcharts-artist-api
- collection_type: open
  name: Soundcharts Album Chart API
  slug: open-soundcharts-chart-api
- collection_type: open
  name: Soundcharts Album Metrics API
  slug: open-soundcharts-metrics-api
- collection_type: open
  name: Soundcharts Album Playlist API
  slug: open-soundcharts-playlist-api
- collection_type: open
  name: Soundcharts Album Radio API
  slug: open-soundcharts-radio-api
- collection_type: open
  name: Soundcharts Album Referential API
  slug: open-soundcharts-referential-api
- collection_type: open
  name: Soundcharts Album Search API
  slug: open-soundcharts-search-api
- collection_type: open
  name: Soundcharts Album Song API
  slug: open-soundcharts-song-api
- collection_type: open
  name: Soundcharts API
  slug: open-soundcharts
common:
- group: company
  title: ''
  type: Blog
  url: https://soundcharts.com/en/blog
- group: other
  href: https://artifacts.apis.io/soundcharts/capabilities/soundcharts-capability-edges.yml
  title: Soundcharts Business Capability Map
  type: CapabilityMap
  url: capabilities/soundcharts-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soundcharts/agentic-access/soundcharts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soundcharts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/soundcharts/security/soundcharts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundcharts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/soundcharts/authentication/soundcharts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soundcharts-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soundcharts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/soundcharts
- group: company
  title: ''
  type: Website
  url: https://soundcharts.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.soundcharts.com/api/v2/doc
- group: commercial
  href: https://artifacts.apis.io/soundcharts/plans/soundcharts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soundcharts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soundcharts/rate-limits/soundcharts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soundcharts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soundcharts/finops/soundcharts-finops.yml
  title: ''
  type: FinOps
  url: finops/soundcharts-finops.yml
created: '2026-06-21'
description: Soundcharts is a global music-market intelligence platform that aggregates standardized metadata and real-time performance data for artists, songs, albums, and playlists across streaming, social, chart, and radio sources. The Soundcharts API exposes this catalog and analytics layer over a REST interface at https://customer.api.soundcharts.com, authenticated with x-app-id and x-api-key headers.
finops:
- has_sources: true
  method: generated
  name: Soundcharts Finops
  primary_unit: ''
  service_category: Analytics
  slug: soundcharts-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soundcharts.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.soundcharts.com over HTTP.
  name: Soundcharts MCP Server
  slug: soundcharts
modified: '2026-10-06'
name: Soundcharts
nav: Providers
network: true
overview: 'Soundcharts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Album API, Artist API, Chart API, and 6 more. Tagged areas include Music, Analytics, Market Intelligence, Metadata, and Streaming.


  The Soundcharts catalog on APIs.io includes 1 Spectral governance ruleset.


  Soundcharts'' developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Soundcharts Plans Pricing
  plan_count: 4
  slug: soundcharts-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Soundcharts Rate Limits
  slug: soundcharts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Soundcharts API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: soundcharts-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 31.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.62
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.9
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/soundcharts/soundcharts-2026-09-02T160241.png
security:
- kind: authentication
  name: Soundcharts Authentication
  slug: soundcharts-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Soundcharts Domain Security
  slug: soundcharts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soundcharts
tags:
- Music
- Analytics
- Market Intelligence
- Metadata
- Streaming
- Charts
website: https://soundcharts.com/
---
