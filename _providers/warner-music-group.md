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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Warner Music Group Agentic Access
  operation_count: 6
  slug: warner-music-group-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.wmg.com
  baseurl_source: declared
  description: Artist information
  name: Warner Music Group Artists API
  slug: warner-music-group-artists-api
- baseURL: https://api.wmg.com
  baseurl_source: declared
  description: Music catalog search and discovery
  name: Warner Music Group Catalog API
  slug: warner-music-group-catalog-api
- baseURL: https://api.wmg.com
  baseurl_source: declared
  description: License request and management
  name: Warner Music Group Licenses API
  slug: warner-music-group-licenses-api
- baseURL: https://api.wmg.com
  baseurl_source: declared
  description: Track and recording details
  name: Warner Music Group Tracks API
  slug: warner-music-group-tracks-api
artifact_total: 22
collections:
- collection_type: open
  name: Warner Music Group Licensing Artists API
  slug: open-warner-music-group-artists-api
- collection_type: open
  name: Warner Music Group Licensing Artists Catalog API
  slug: open-warner-music-group-catalog-api
- collection_type: open
  name: Warner Music Group Licensing Artists Licenses API
  slug: open-warner-music-group-licenses-api
- collection_type: open
  name: Warner Music Group Licensing API
  slug: open-warner-music-group-licensing
- collection_type: open
  name: Warner Music Group Licensing Artists Tracks API
  slug: open-warner-music-group-tracks-api
common:
- group: commercial
  href: https://artifacts.apis.io/warner-music-group/plans/warner-music-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warner-music-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/warner-music-group/rate-limits/warner-music-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warner-music-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warner-music-group/finops/warner-music-group-finops.yml
  title: ''
  type: FinOps
  url: finops/warner-music-group-finops.yml
- group: other
  href: https://artifacts.apis.io/warner-music-group/capabilities/warner-music-group-capability-edges.yml
  title: Warner Music Group Business Capability Map
  type: CapabilityMap
  url: capabilities/warner-music-group-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/warner-music-group/agentic-access/warner-music-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/warner-music-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/warner-music-group/security/warner-music-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warner-music-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/warner-music-group/authentication/warner-music-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warner-music-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/warner-music-group/scopes/warner-music-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/warner-music-group-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/warner-music-group
- group: company
  title: Warner Music Group
  type: Website
  url: https://www.wmg.com/
- group: start
  title: WMG Music Licensing Portal
  type: Portal
  url: https://www.wmgmusiclicensing.com/
- group: company
  title: Warner Chappell Music
  type: Website
  url: https://warnerchappell.com/
- group: docs
  title: Warner Chappell Music Licensing
  type: Documentation
  url: https://warnerchappell.com/music-licensing
- group: company
  title: Warner Chappell Production Music
  type: Website
  url: https://www.warnerchappellpm.com/
- group: start
  title: WMG Developer Portal
  type: Portal
  url: https://developer.wmg.com/
- group: build
  title: WMG GitHub Organization
  type: GitHubOrganization
  url: https://github.com/wmg
- group: company
  title: ''
  type: Blog
  url: https://www.wmg.com/feed
created: '2026-03-24'
description: Warner Music Group is one of the major record labels in the music industry, with recorded music and music publishing operations spanning a roster of artists, songwriters, and labels around the world. WMG includes Warner Records, Atlantic Records, Elektra Records, and Warner Chappell Music (one of the world's largest music publishing companies). WMG provides music licensing APIs and developer tools for integrating licensed music into applications.
examples:
- key_count: 2
  name: Warner Music Group Searchcatalog Example
  slug: warner-music-group-searchCatalog-example
finops:
- has_sources: false
  method: generated
  name: Warner Music Group Finops
  primary_unit: request
  service_category: API
  slug: warner-music-group-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/warner-music-group.png
json_schemas:
- name: Warner Music Group License
  property_count: 13
  slug: warner-music-group-license
json_structures:
- name: Warner Music Group License Structure
  property_count: 0
  slug: warner-music-group-license-structure
jsonld:
- class_count: 5
  name: Warner Music Group Context
  property_count: 15
  slug: warner-music-group-context
layout: provider
modified: '2026-05-19'
name: Warner Music Group
nav: Providers
network: true
overview: 'Warner Music Group publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Artists API, Catalog API, Licenses API, and 1 more. Tagged areas include Music, Entertainment, Streaming, Licensing, and Publishing.


  The Warner Music Group catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Warner Music Group''s developer surface includes authentication, developer portal, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Warner Music Group Plans Pricing
  plan_count: 3
  slug: warner-music-group-plans-pricing
press:
- date: ''
  title: WARNER MUSIC GROUP AND SUNO FORGE ...
  url: https://www.prnewswire.com/news-releases/warner-music-group-and-suno-forge-groundbreaking-partnership-302626017.html
- date: ''
  title: WARNER MUSIC PARTNERS WITH EDITH PIAF'S ...
  url: https://www.wmg.com/news/warner-music-partners-with-edith-piafs-estate-on-groundbreaking-ai-technology
- date: ''
  title: Spotify and Universal Music Group have agreed on a deal ...
  url: https://www.facebook.com/cnn/posts/spotify-and-universal-music-group-have-agreed-on-a-deal-that-will-allow-some-sub/1365341595458488/
- date: ''
  title: Sony Music Group, Universal Music ...
  url: https://newsroom.spotify.com/2025-10-16/artist-first-ai-music-spotify-collaboration/
- date: ''
  title: WARNER MUSIC GROUP AND SUNO FORGE ...
  url: https://www.wmg.com/news/warner-music-group-and-suno-forge-groundbreaking-partnership
random_paper: 7
rate_limits:
- limit_count: 5
  name: Warner Music Group Rate Limits
  slug: warner-music-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Warner Music Group — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: warner-music-group-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Warner Music Group API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: warner-music-group-rules
scopes:
- name: Warner Music Group Scopes
  scope_count: 3
  slug: warner-music-group-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 63.5
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/warner-music-group/warner-music-group-2026-06-20T201229.png
security:
- kind: authentication
  name: Warner Music Group Authentication
  slug: warner-music-group-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Warner Music Group Domain Security
  slug: warner-music-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: warner-music-group
tags:
- Music
- Entertainment
- Streaming
- Licensing
- Publishing
website: https://www.wmg.com/
---
