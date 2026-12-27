---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Tuneping Agentic Access
  operation_count: 44
  slug: tuneping-com-agentic-access
  summary_line: 44 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The account API from Tuneping, for account.
  name: Tuneping Account API
  slug: tuneping-com-account-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The artists API from Tuneping, for artists.
  name: Tuneping Artists API
  slug: tuneping-com-artists-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The charts API from Tuneping, for charts.
  name: Tuneping Charts API
  slug: tuneping-com-charts-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The health API from Tuneping, for health.
  name: Tuneping Health API
  slug: tuneping-com-health-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The history API from Tuneping, for history.
  name: Tuneping History API
  slug: tuneping-com-history-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The now-playing API from Tuneping, for now-playing.
  name: Tuneping Now Playing API
  slug: tuneping-com-now-playing-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The search API from Tuneping, for search.
  name: Tuneping Search API
  slug: tuneping-com-search-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The stations API from Tuneping, for stations.
  name: Tuneping Stations API
  slug: tuneping-com-stations-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The stream API from Tuneping, for stream.
  name: Tuneping Stream API
  slug: tuneping-com-stream-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The tracks API from Tuneping, for tracks.
  name: Tuneping Tracks API
  slug: tuneping-com-tracks-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The webhooks API from Tuneping, for webhooks.
  name: Tuneping Webhooks API
  slug: tuneping-com-webhooks-api
- baseURL: https://api.tuneping.com/v1
  baseurl_source: declared
  description: The wishlists API from Tuneping, for wishlists.
  name: Tuneping Wishlists API
  slug: tuneping-com-wishlists-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/tuneping-com/agentic-access/tuneping-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tuneping-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tuneping-com/rules/tuneping-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tuneping-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tuneping-com/json-ld/tuneping-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tuneping-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tuneping-com/vocabulary/tuneping-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuneping-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tuneping-com/data-model/tuneping-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tuneping-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tuneping-com/conventions/tuneping-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tuneping-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tuneping-com/conventions/tuneping-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tuneping-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tuneping-com/errors/tuneping-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tuneping-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tuneping-com/conformance/tuneping-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuneping-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tuneping-com/llms/tuneping-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuneping-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tuneping-com/hosts/tuneping-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tuneping-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tuneping-com/vendors/tuneping-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tuneping-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tuneping.com/status/
- group: company
  title: ''
  type: Newsroom
  url: https://tuneping.com/press/
- group: start
  title: ''
  type: Login
  url: https://tuneping.com/signin/
- group: auth
  href: https://artifacts.apis.io/tuneping-com/authentication/tuneping-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tuneping-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tuneping-com/security/tuneping-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuneping-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tuneping.com
- group: docs
  title: ''
  type: Documentation
  url: https://tuneping.com/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuneping.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tuneping.com/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://tuneping.com/#pricing
created: '2026-12-07'
description: Tuneping provides a live JSON index of what internet radio stations are currently playing, offering station, artist, title and timestamp metadata refreshed every 20‑60 seconds. The service delivers searchable now‑playing data, play history, wishlists and webhook alerts without any audio content.
image: https://tuneping.com/media/social/og.png
json_schemas:
- name: Me
  property_count: 4
  slug: tuneping-com-me
- name: NowPlaying
  property_count: 16
  slug: tuneping-com-now-playing
- name: PlaySearchResult
  property_count: 6
  slug: tuneping-com-play-search-result
- name: PlaySearchSummary
  property_count: 10
  slug: tuneping-com-play-search-summary
- name: Track
  property_count: 12
  slug: tuneping-com-track
- name: Wishlist
  property_count: 15
  slug: tuneping-com-wishlist
jsonld:
- class_count: 50
  name: Tuneping Com Context
  property_count: 165
  slug: tuneping-com-context
layout: provider
modified: '2026-12-07'
name: Tuneping
nav: Providers
network: true
overview: 'Tuneping publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Artists API, Charts API, and 9 more. Tagged areas include Internet Radio, Airplay Search, Play History, Wishlist Alerts, and Music Metadata.


  The Tuneping catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tuneping''s developer surface includes authentication, documentation, pricing, and 19 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Tuneping API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 11
  slug: tuneping-com-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tuneping Authentication
  slug: tuneping-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Tuneping Domain Security
  slug: tuneping-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tuneping-com
tags:
- Internet Radio
- Airplay Search
- Play History
- Wishlist Alerts
- Music Metadata
website: https://tuneping.com
---
