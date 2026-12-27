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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: freqblog-com Agentic Access
  operation_count: 92
  slug: freqblog-com-agentic-access
  summary_line: 92 operations · 20 acting
api_count: 2
apis:
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  description: Audio feature extraction
  name: freqblog-com Audio API
  phrasing_intents:
  - id: analyze_endpoint_analyze_post
    intent: Extract BPM, key and energy from an audio file
    question: How do I get the BPM and RMS energy of a song?
  - id: identify_endpoint_identify_post
    intent: Identify a recording by its audio fingerprint
    question: How do I find out which song an audio clip is?
  phrasing_ops: 2
  slug: freqblog-com-audio-api
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  description: The Backfill API from freqblog-com — 2 operation(s) for backfill.
  name: freqblog-com Backfill API
  phrasing_intents:
  - id: get_backfill_notifications_backfill_notifications_get
    intent: List backfill notifications
    question: What backfill notifications have come in over the last week?
  - id: dismiss_backfill_notification_backfill_notifications__notif_id__dismiss_post
    intent: Dismiss a backfill notification
    question: How do I mark a backfill notification as read?
  phrasing_ops: 2
  slug: freqblog-com-backfill-api
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  description: Pre-analyzed track catalog — instant name-based lookups
  name: freqblog-com Catalog API
  phrasing_intents:
  - id: lookup_endpoint_lookup_get
    intent: Look up a track by name, ISRC or Spotify ID
    question: How do I get audio features for a song by its name?
  - id: bulk_lookup_endpoint_bulk_post
    intent: Look up up to 50 tracks in one batch
    question: Can I look up many tracks in a single request?
  - id: bpm_endpoint_bpm_get
    intent: Find tracks within a BPM range
    question: How do I find songs within a certain BPM range?
  - id: key_endpoint_key_get
    intent: Find tracks in a musical key
    question: How do I find songs in a particular key?
  - id: search_endpoint_search_get
    intent: Search the catalog by track, artist or album
    question: How do I search the catalog for a track or artist?
  - id: artist_tracks_endpoint_artist_tracks_get
    intent: List an artist's tracks
    question: How do I list every track by an artist?
  - id: genres_endpoint_genres_get
    intent: List genres with track counts
    question: Which genres are in the catalog and how many tracks each has?
  - id: genre_tracks_endpoint_genres__name__tracks_get
    intent: List tracks tagged with a genre
    question: How do I list tracks tagged with a genre?
  phrasing_ops: 26
  slug: freqblog-com-catalog-api
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  description: The Me API from freqblog-com — 1 operation(s) for me.
  name: freqblog-com Me API
  phrasing_intents:
  - id: customer_portal_me_portal_get
    intent: Open the customer portal
    question: How does a customer change their payment method or cancel their subscription?
  phrasing_ops: 1
  slug: freqblog-com-me-api
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  description: The Request Free Key API from freqblog-com — 1 operation(s) for request free key.
  name: freqblog-com Request Free Key API
  phrasing_intents:
  - id: request_free_key_request_free_key_post
    intent: Request a free API key
    question: How do I get a free API key with 1,000 requests per month?
  phrasing_ops: 1
  slug: freqblog-com-request-free-key-api
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  description: Spotify-shape-compatible routes for endpoints deprecated 2024-11-27. Field names and response structure match Spotify byte-for-byte; numeric values come from this pipeline's open-source analysis and o
  name: freqblog-com Spotify Compat API
  phrasing_intents:
  - id: spotify_audio_features_endpoint_v1_audio_features__identifier__get
    intent: Get audio features for one track
    question: How do I get acousticness, danceability and tempo for a single track?
  - id: spotify_audio_features_batch_endpoint_v1_audio_features_get
    intent: Get audio features for several tracks in one call
    question: How do I get tempo, energy and mode for a batch of tracks at once?
  phrasing_ops: 2
  slug: freqblog-com-spotify-compat-api
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  conformant_ops: 0
  description: Health and operational endpoints
  name: freqblog-com System API
  phrasing_intents:
  - id: get_webhook_me_webhook_get
    intent: Get my webhook URL
    question: What URL is my API key currently set to receive backfill notifications at?
  - id: set_webhook_me_webhook_post
    intent: Set my webhook URL
    question: How do I get backfill notifications pushed to a URL instead of emailed?
  - id: delete_webhook_me_webhook_delete
    intent: Clear my webhook URL
    question: How do I stop backfill notifications from being sent to a webhook?
  - id: me_stats_me_stats_get
    intent: Get my usage statistics
    question: How many backfill jobs has my API key run?
  - id: me_preferences_me_preferences_get
    intent: Get my notification preferences
    question: Is my API key set to email me when backfills finish?
  - id: me_preferences_ingest_emails_me_preferences_ingest_emails_post
    intent: Turn ingest/backfill emails on or off
    question: How do I stop my API key from getting email notifications for backfill jobs?
  - id: health_health_get
    intent: Check service health
    question: Is the backfill service up and responding?
  - id: health_lookup_health_lookup_get
    intent: Probe the data path with a live lookup
    question: Is the data path actually working, not just the process?
  phrasing_ops: 11
  slug: freqblog-com-system-api
- baseURL: https://api.freqblog.com
  baseurl_source: declared
  description: The Utility API from freqblog-com — 1 operation(s) for utility.
  name: freqblog-com Utility API
  phrasing_intents:
  - id: key_compatible_endpoint_key__camelot__compatible_get
    intent: Find keys harmonically compatible with a Camelot key
    question: Which keys harmonize with a given Camelot key?
  phrasing_ops: 1
  slug: freqblog-com-utility-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/freqblog-com/capabilities/freqblog-com-capability-edges.yml
  title: freqblog-com Business Capability Map
  type: CapabilityMap
  url: capabilities/freqblog-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freqblog-com/agentic-access/freqblog-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freqblog-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/freqblog-com/rules/freqblog-com-rules.yml
  title: ''
  type: Spectral
  url: rules/freqblog-com-rules.yml
- group: design
  href: https://artifacts.apis.io/freqblog-com/json-ld/freqblog-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freqblog-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/freqblog-com/vocabulary/freqblog-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freqblog-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/freqblog-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/freqblog-com/data-model/freqblog-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freqblog-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/freqblog-com/errors/freqblog-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freqblog-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freqblog-com/conformance/freqblog-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freqblog-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/freqblog-com/hosts/freqblog-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freqblog-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freqblog-com/vendors/freqblog-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freqblog-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/freqblog-com/packages/freqblog-com-packages.yml
  title: ''
  type: Packages
  url: packages/freqblog-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://freqblog.com/sdk/
- group: auth
  href: https://artifacts.apis.io/freqblog-com/authentication/freqblog-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freqblog-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freqblog-com/security/freqblog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freqblog-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freqblog.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.freqblog.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.freqblog.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://freqblog.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://freqblog.com/contact.html
- group: company
  title: ''
  type: Blog
  url: https://freqblog.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stevebirring-star
- group: commercial
  title: ''
  type: Pricing
  url: https://freqblog.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freqblog.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freqblog.com/privacy.html
- group: operate
  title: ''
  type: Contact
  url: https://freqblog.com/contact.html
- group: commercial
  href: https://artifacts.apis.io/freqblog-com/terms/freqblog-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freqblog-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freqblog-com/privacy/freqblog-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freqblog-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freqblog-com/eligibility/freqblog-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freqblog-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freqblog-com/ai-preferences/freqblog-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freqblog-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/freqblog-com/data-license/freqblog-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freqblog-com-data-license.yml
created: '2026-10-30'
description: FreqBlog provides a Music Metadata API that offers BPM, key, mood, and over 25 audio feature fields for tracks queried by name, without requiring a Spotify ID. The service includes free and paid tiers, supports 1,000 to 750,000 requests per month, and covers 1,145+ pre‑analyzed genres across multiple language families. It leverages AcousticBrainz and Essentia for analysis, delivering fast responses and offering back‑fill for missing tracks.
image: https://freqblog.com/og-image.png?v=3
json_schemas:
- name: AudioAnalysisResponse
  property_count: 23
  slug: freqblog-com-audio-analysis-response
- name: BulkLookupResponse
  property_count: 6
  slug: freqblog-com-bulk-lookup-response
- name: CamelotCompatibleResponse
  property_count: 3
  slug: freqblog-com-camelot-compatible-response
- name: EmbeddingResponse
  property_count: 7
  slug: freqblog-com-embedding-response
- name: FreeKeyRequest
  property_count: 8
  slug: freqblog-com-free-key-request
- name: IdentifyResponse
  property_count: 12
  slug: freqblog-com-identify-response
- name: RecommendationsResponse
  property_count: 5
  slug: freqblog-com-recommendations-response
- name: TrackLookupResponse
  property_count: 44
  slug: freqblog-com-track-lookup-response
- name: WebhookConfig
  property_count: 1
  slug: freqblog-com-webhook-config
- name: WebhookStatus
  property_count: 2
  slug: freqblog-com-webhook-status
jsonld:
- class_count: 48
  name: Freqblog Com Context
  property_count: 155
  slug: freqblog-com-context
layout: provider
modified: '2026-10-30'
name: freqblog-com
nav: Providers
network: true
overview: 'freqblog-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audio API, Backfill API, Catalog API, and 5 more. Tagged areas include Company, Music, Audio, and Metadata.


  The freqblog-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  freqblog-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 24 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: freqblog-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 2
  slug: freqblog-com-rules
score:
  band: developing
  composite: 44.5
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
    base: 44.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.48
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 49.4
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freqblog-com/freqblog-com-2026-11-03T132337.png
security:
- kind: authentication
  name: freqblog-com Authentication
  slug: freqblog-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: freqblog-com Domain Security
  slug: freqblog-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: freqblog-com-audio-analysis-identify
  slug: freqblog-com-audio-analysis-identify
  url: https://artifacts.apis.io/freqblog-com/skills/freqblog-com-audio-analysis-identify.md
- name: freqblog-com-backfill-notifications-dismiss
  slug: freqblog-com-backfill-notifications-dismiss
  url: https://artifacts.apis.io/freqblog-com/skills/freqblog-com-backfill-notifications-dismiss.md
- name: freqblog-com-get-track-details
  slug: freqblog-com-get-track-details
  url: https://artifacts.apis.io/freqblog-com/skills/freqblog-com-get-track-details.md
- name: freqblog-com-manage-webhook
  slug: freqblog-com-manage-webhook
  url: https://artifacts.apis.io/freqblog-com/skills/freqblog-com-manage-webhook.md
- name: freqblog-com-request-free-key-and-view-portal
  slug: freqblog-com-request-free-key-and-view-portal
  url: https://artifacts.apis.io/freqblog-com/skills/freqblog-com-request-free-key-and-view-portal.md
slug: freqblog-com
tags:
- Company
- Music
- Audio
- Metadata
website: https://freqblog.com/
---
