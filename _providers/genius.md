---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Genius Agentic Access
  operation_count: 30
  slug: genius-agentic-access
  summary_line: 30 operations · 5 acting
api_count: 9
apis:
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Authenticated user account.
  name: Genius Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my Genius account details
    question: What account is my API token signed in as?
  phrasing_ops: 1
  slug: genius-account-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Album metadata, tracks, cover art, and leaderboards.
  name: Genius Albums API
  phrasing_intents:
  - id: getAlbum
    intent: Get an album's metadata
    question: Who is the artist and when was this album released?
  - id: getAlbumTracks
    intent: List an album's tracks
    question: What songs are on this album, in order?
  - id: getAlbumComments
    intent: Get comments on an album
    question: What do fans say about this album?
  - id: getAlbumCoverArts
    intent: Get an album's cover art images
    question: What cover art images exist for this album?
  - id: getAlbumLeaderboard
    intent: Get top contributors to an album
    question: Who are the top annotators of this album?
  phrasing_ops: 5
  slug: genius-albums-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Community annotations attached to lyric fragments.
  name: Genius Annotations API
  phrasing_intents:
  - id: getAnnotation
    intent: Get an annotation and its referent
    question: What does a specific annotation explain about a lyric line?
  - id: deleteAnnotation
    intent: Delete an annotation I own
    question: How do I remove an annotation I posted?
  - id: createAnnotation
    intent: Annotate a word or phrase on a web page
    question: How do I annotate a word or phrase on a web page?
  - id: getAnnotationEdits
    intent: See an annotation's edit history
    question: Who edited an annotation and when?
  - id: getAnnotationComments
    intent: List comments on an annotation
    question: What comments have been left on an annotation?
  - id: upvoteAnnotation
    intent: Upvote an annotation
    question: How do I upvote an annotation?
  - id: removeAnnotationVote
    intent: Remove my vote from an annotation
    question: How do I take back my upvote on an annotation?
  - id: downvoteAnnotation
    intent: Downvote an annotation
    question: How do I downvote an annotation?
  phrasing_ops: 8
  slug: genius-annotations-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Artist profiles, discography, followers, and leaderboards.
  name: Genius Artists API
  phrasing_intents:
  - id: getArtist
    intent: Get an artist's profile and stats
    question: How many followers does a particular artist have?
  - id: getArtistSongs
    intent: List an artist's songs
    question: Which songs has an artist released, sorted by popularity?
  - id: getArtistAlbums
    intent: List an artist's albums
    question: What albums are associated with an artist?
  - id: getArtistActivity
    intent: Get an artist's activity stream
    question: What is the latest activity on an artist's songs?
  - id: getArtistFollowers
    intent: List an artist's followers
    question: Who follows a particular artist?
  - id: getArtistLeaderboard
    intent: Get an artist's top scholars
    question: Who are the top contributors to an artist's songs?
  phrasing_ops: 6
  slug: genius-artists-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Lyric fragments (referents) and their attached annotations.
  name: Genius Referents API
  phrasing_intents:
  - id: listReferents
    intent: List lyric fragments (referents)
    question: Which lyric fragments reference a particular song?
  - id: getReferents
    intent: Get lyric fragments by ID
    question: How do I fetch specific lyric fragments by their IDs?
  phrasing_ops: 2
  slug: genius-referents-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Full-text search across the Genius corpus.
  name: Genius Search API
  phrasing_intents:
  - id: search
    intent: Search songs, artists and lyrics
    question: How do I find songs, artists or lyrics by keyword?
  phrasing_ops: 1
  slug: genius-search-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Song metadata, contributors, and activity.
  name: Genius Songs API
  phrasing_intents:
  - id: getSong
    intent: Get a song's metadata
    question: Who is the artist of a song and when was it released?
  - id: getSongComments
    intent: List comments on a song
    question: What comments have fans left on a song's page?
  - id: getSongActivity
    intent: View a song's activity stream
    question: Who annotated or edited a song recently?
  - id: getSongContributors
    intent: List contributors to a song
    question: Which users have transcribed or annotated a song?
  phrasing_ops: 4
  slug: genius-songs-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Genius user profiles and contributions.
  name: Genius Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user profile
    question: What profile data is stored for a Genius user?
  - id: getUserContributions
    intent: List a user's contributions
    question: What annotations and songs has a user contributed?
  phrasing_ops: 2
  slug: genius-users-api
- baseURL: https://api.genius.com
  baseurl_source: declared
  description: Web page lookup for the annotation network.
  name: Genius Web Pages API
  phrasing_intents:
  - id: lookupWebPage
    intent: Look up a web page by URL
    question: How do I find the web page record for a song's Genius page?
  phrasing_ops: 1
  slug: genius-web-pages-api
artifact_total: 44
collections:
- collection_type: open
  name: Genius Account API
  slug: open-genius-account-api
- collection_type: open
  name: Genius Account Albums API
  slug: open-genius-albums-api
- collection_type: open
  name: Genius Account Annotations API
  slug: open-genius-annotations-api
- collection_type: open
  name: Genius Account Artists API
  slug: open-genius-artists-api
- collection_type: open
  name: Genius Account Referents API
  slug: open-genius-referents-api
- collection_type: open
  name: Genius Account Search API
  slug: open-genius-search-api
- collection_type: open
  name: Genius Account Songs API
  slug: open-genius-songs-api
- collection_type: open
  name: Genius Account Users API
  slug: open-genius-users-api
- collection_type: open
  name: Genius Account Web Pages API
  slug: open-genius-web-pages-api
- collection_type: open
  name: Genius API
  slug: open-genius
common:
- group: other
  href: https://artifacts.apis.io/genius/capabilities/genius-capability-edges.yml
  title: Genius Business Capability Map
  type: CapabilityMap
  url: capabilities/genius-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/genius/plans/genius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genius-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/genius/rate-limits/genius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/genius-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://genius.com/articles
- group: agent
  href: https://artifacts.apis.io/genius/agentic-access/genius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genius-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/genius/security/genius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genius-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/genius/authentication/genius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genius-authentication.yml
- group: auth
  href: https://artifacts.apis.io/genius/scopes/genius-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/genius-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://genius.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.genius.com/
- group: build
  title: ''
  type: APIClientRegistration
  url: https://genius.com/api-clients
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genius.com/static/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Genius
- group: design
  href: https://artifacts.apis.io/genius/rules/genius-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/genius-rules.yml
- group: design
  href: https://artifacts.apis.io/genius/json-ld/genius-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/genius-context.jsonld
- group: design
  href: https://artifacts.apis.io/genius/vocabulary/genius-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genius-vocabulary.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: MCP Server (jchoi2x/genius-mcp)
  type: Tools
  url: https://github.com/jchoi2x/genius-mcp
- group: build
  title: MCP Server (federicogarciav/genius-mcp)
  type: Tools
  url: https://github.com/federicogarciav/genius-mcp
- group: build
  title: MCP Server (Sergiolm17/genius-mcp-server)
  type: Tools
  url: https://mcp.so/server/genius-mcp-server/Sergiolm17
- group: build
  title: omniauth-genius (OAuth strategy)
  type: Tools
  url: https://github.com/Genius/omniauth-genius
- group: commercial
  href: https://artifacts.apis.io/genius/terms/genius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genius/eligibility/genius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genius-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/genius/ai-preferences/genius-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/genius-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/genius/data-license/genius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genius-data-license.yml
created: '2026-05-28'
description: Crowdsourced music knowledge — the Genius/Rap Genius platform. The Genius API exposes structured metadata for songs, artists, albums, annotations, referents, and contributors. Raw lyric text is not served by the API; consumers receive the public song page URL and scrape lyrics from there.
examples:
- key_count: 2
  name: Genius Get Annotation Example
  slug: genius-get-annotation-example
- key_count: 2
  name: Genius Get Artist Example
  slug: genius-get-artist-example
- key_count: 2
  name: Genius Get Referents Example
  slug: genius-get-referents-example
- key_count: 2
  name: Genius Get Song Example
  slug: genius-get-song-example
- key_count: 2
  name: Genius List Artist Songs Example
  slug: genius-list-artist-songs-example
- key_count: 2
  name: Genius Lookup Web Page Example
  slug: genius-lookup-web-page-example
- key_count: 2
  name: Genius Search Example
  slug: genius-search-example
image: https://assets.genius.com/images/apple-touch-icon.png
json_schemas:
- name: GeniusAlbum
  property_count: 9
  slug: genius-album
- name: GeniusAnnotation
  property_count: 16
  slug: genius-annotation
- name: GeniusArtist
  property_count: 15
  slug: genius-artist
- name: GeniusReferent
  property_count: 14
  slug: genius-referent
- name: GeniusSong
  property_count: 25
  slug: genius-song
- name: GeniusUser
  property_count: 11
  slug: genius-user
- name: GeniusWebPage
  property_count: 9
  slug: genius-web-page
json_structures:
- name: Genius Annotation Structure
  property_count: 0
  slug: genius-annotation-structure
- name: Genius Song Structure
  property_count: 0
  slug: genius-song-structure
jsonld:
- class_count: 0
  name: Genius Context
  property_count: 35
  slug: genius-context
layout: provider
modified: '2026-10-06'
name: Genius
nav: Providers
network: true
overview: 'Genius is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Account API, Albums API, Annotations API, and 6 more. Tagged areas include Music, Lyrics, Annotation, Crowdsourced, and Reference Data.


  The Genius catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Genius'' developer surface includes authentication, tooling, and 23 more developer resources.'
plans:
- name: Genius Plans Pricing
  plan_count: 1
  slug: genius-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Genius Rate Limits
  slug: genius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Genius — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: genius-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Genius API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: genius-rules
scopes:
- name: Genius Scopes
  scope_count: 4
  slug: genius-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 27.3
    contract_quality: 33.5
    developer_ergonomics: 40.7
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genius/genius-2026-10-11T185330.png
security:
- kind: authentication
  name: Genius Authentication
  slug: genius-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Genius Domain Security
  slug: genius-domain-security
  summary_line: TLSv1.2 · DMARC
slug: genius
tags:
- Music
- Lyrics
- Annotation
- Crowdsourced
- Reference Data
- Public APIs
website: https://genius.com/
---
