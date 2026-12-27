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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 14.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Miniflux Agentic Access
  operation_count: 56
  slug: miniflux-agentic-access
  summary_line: 56 operations · 27 acting
api_count: 19
apis:
- description: The Api Keys API from Miniflux — 2 operation(s) for api keys.
  name: Miniflux Api Keys API
  phrasing_intents:
  - id: get_v1_api_keys
    intent: List my API keys
    question: Which API keys have I created?
  - id: post_v1_api_keys
    intent: Create an API key
    question: How do I generate a new API key?
  - id: delete_v1_api_keys_1
    intent: Revoke an API key
    question: How do I revoke an API key?
  phrasing_ops: 3
  slug: miniflux-api-keys-api
- description: The Categories API from Miniflux — 6 operation(s) for categories.
  name: Miniflux Categories API
  phrasing_intents:
  - id: get_v1_categories
    intent: List feed categories
    question: What categories have I grouped my feeds into?
  - id: post_v1_categories
    intent: Create a feed category
    question: How do I group feeds into a new category?
  - id: put_v1_categories_123
    intent: Update a category
    question: Can I hide a category from the category list globally?
  - id: put_v1_categories_123_mark_all_as_read
    intent: Mark all entries in a category as read
    question: How do I mark every entry in a category as read?
  - id: put_v1_categories_123_refresh
    intent: Refresh the feeds in a category
    question: How do I force Miniflux to reload all feeds in a category?
  - id: get_v1_categories_22_entries
    intent: List entries in a category
    question: What articles are in a particular category?
  - id: get_v1_categories_40_feeds
    intent: List feeds in a category
    question: Which feeds belong to a category?
  - id: delete_v1_categories_802
    intent: Delete a category
    question: How do I delete a category I no longer use?
  phrasing_ops: 9
  slug: miniflux-categories-api
- description: The Enclosures API from Miniflux — 1 operation(s) for enclosures.
  name: Miniflux Enclosures API
  phrasing_intents:
  - id: get_v1_enclosures_enclosureID
    intent: Get an enclosure
    question: What media progress is recorded for a downloaded enclosure?
  - id: put_v1_enclosures_enclosureID
    intent: Record media progress on an enclosure
    question: How do I record how far a user has played a downloaded enclosure?
  phrasing_ops: 2
  slug: miniflux-enclosures-api
- description: The Entries API from Miniflux — 7 operation(s) for entries.
  name: Miniflux Entries API
  phrasing_intents:
  - id: get_v1_entries
    intent: List unread feed entries
    question: Which unread entries are waiting in my feeds?
  - id: put_v1_entries
    intent: Mark several entries read
    question: How do I mark a batch of entries as read?
  - id: put_v1_entries_1234_bookmark
    intent: Toggle the bookmark on entry 1234
    question: How do I bookmark entry 1234?
  - id: get_v1_entries_888
    intent: Get one entry
    question: What does entry 888 say?
  - id: get_v1_entries_ids
    intent: List all entry IDs
    question: Which entry IDs do I have in my account?
  - id: put_v1_entries_entryID
    intent: Update an entry's title or content
    question: How do I edit the title of an entry?
  - id: get_v1_entries_entryID_fetch_content
    intent: Fetch the original article behind an entry
    question: How do I read the full article behind an entry?
  - id: post_v1_entries_entryID_save
    intent: Save an entry to a third-party service
    question: How do I save an entry to a third-party service?
  phrasing_ops: 8
  slug: miniflux-entries-api
- description: The Export API from Miniflux — 1 operation(s) for export.
  name: Miniflux Export API
  phrasing_intents:
  - id: get_v1_export
    intent: Export subscriptions as OPML
    question: Can I export my subscriptions as OPML?
  phrasing_ops: 1
  slug: miniflux-export-api
- description: The Feeds API from Miniflux — 5 operation(s) for feeds.
  name: Miniflux Feeds API
  phrasing_intents:
  - id: post_feeds_feedID_entries_import
    intent: Import an entry into a feed
    question: How do I add a single article to a feed from outside its RSS feed?
  - id: get_v1_feeds
    intent: List feeds
    question: Which feeds are in my Miniflux account?
  - id: post_v1_feeds
    intent: Add a feed
    question: How do I add a new RSS feed to my reader?
  - id: put_v1_feeds_123_mark_all_as_read
    intent: Mark all entries in a feed as read
    question: How do I clear the unread count of one feed?
  - id: delete_v1_feeds_42
    intent: Remove a feed
    question: How do I unsubscribe from a feed?
  - id: get_v1_feeds_42
    intent: Get a feed
    question: What are the settings of a specific feed?
  - id: put_v1_feeds_42
    intent: Update a feed
    question: How do I change the title or URL of an existing feed?
  - id: get_v1_feeds_42_entries
    intent: List entries in a feed
    question: What articles are in a particular feed?
  phrasing_ops: 13
  slug: miniflux-feeds-api
- description: The Import API from Miniflux — 1 operation(s) for import.
  name: Miniflux Import API
  phrasing_intents:
  - id: post_v1_import
    intent: Import OPML feeds into Miniflux
    question: How do I import an OPML file of RSS feeds into Miniflux?
  phrasing_ops: 1
  slug: miniflux-import-api
- description: The Integrations API from Miniflux — 1 operation(s) for integrations.
  name: Miniflux Integrations API
  phrasing_intents:
  - id: get_integrations_status
    intent: Check which third-party integrations are enabled
    question: Which third-party integrations are currently turned on for my account?
  phrasing_ops: 1
  slug: miniflux-integrations-api
- description: The Liveness API from Miniflux — 1 operation(s) for liveness.
  name: Miniflux Liveness API
  phrasing_intents:
  - id: get_liveness
    intent: Check the server liveness
    question: Is the Miniflux server up and responding?
  phrasing_ops: 1
  slug: miniflux-liveness-api
- description: The Me API from Miniflux — 1 operation(s) for me.
  name: Miniflux Me API
  phrasing_intents:
  - id: get_v1_me
    intent: Get the current user
    question: Who am I logged in as in Miniflux?
  phrasing_ops: 1
  slug: miniflux-me-api
- description: The Readiness API from Miniflux — 1 operation(s) for readiness.
  name: Miniflux Readiness API
  phrasing_intents:
  - id: get_readiness
    intent: Check the server readiness
    question: Is the Miniflux server ready to accept requests?
  phrasing_ops: 1
  slug: miniflux-readiness-api
- description: The Users API from Miniflux — 4 operation(s) for users.
  name: Miniflux Users API
  phrasing_intents:
  - id: get_v1_users
    intent: List all users
    question: Which users exist in my Miniflux instance?
  - id: post_v1_users
    intent: Create a user
    question: How do I add a new user to Miniflux?
  - id: put_v1_users_123_mark_all_as_read
    intent: Mark all entries read for a user
    question: How do I clear the unread count for one user?
  - id: delete_v1_users_270
    intent: Delete a user
    question: How do I remove a user from Miniflux?
  - id: get_v1_users_270
    intent: Get a user
    question: What are the settings of a specific user?
  - id: put_v1_users_270
    intent: Update a user
    question: How do I change a user's theme or language?
  - id: get_v1_users_foobar
    intent: Get a user by username
    question: How do I look up a user by username?
  phrasing_ops: 7
  slug: miniflux-users-api
- description: The Version API from Miniflux — 2 operation(s) for version.
  name: Miniflux Version API
  phrasing_intents:
  - id: get_v1_version
    intent: Get the application version and build
    question: Which version of Miniflux is running, and when was it built?
  - id: get_version
    intent: Get the application version
    question: What version of the Miniflux application is deployed?
  phrasing_ops: 2
  slug: miniflux-version-api
- description: The Discover API from Miniflux — 1 operation(s) for discover.
  name: Miniflux Discover API
  phrasing_intents:
  - id: post_v1_discover
    intent: Discover RSS feeds from a website
    question: Can I find the RSS feed of a blog or news site?
  phrasing_ops: 1
  slug: miniflux-discover-api
- description: The Flush History API from Miniflux — 1 operation(s) for flush history.
  name: Miniflux Flush History API
  phrasing_intents:
  - id: put_v1_flush_history
    intent: Clear the reading history
    question: How do I clear all my read article history?
  phrasing_ops: 1
  slug: miniflux-flush-history-api
- description: The Healthz API from Miniflux — 1 operation(s) for healthz.
  name: Miniflux Healthz API
  phrasing_intents:
  - id: get_healthz
    intent: Check the server liveness
    question: Is the Miniflux server up and responding?
  phrasing_ops: 1
  slug: miniflux-healthz-api
- description: The Icons API from Miniflux — 1 operation(s) for icons.
  name: Miniflux Icons API
  phrasing_intents:
  - id: get_v1_icons_iconID
    intent: Get a feed icon by ID
    question: How do I fetch the icon image for a feed?
  phrasing_ops: 1
  slug: miniflux-icons-api
- description: The Readyz API from Miniflux — 1 operation(s) for readyz.
  name: Miniflux Readyz API
  phrasing_intents:
  - id: get_readyz
    intent: Check the server readiness endpoint
    question: Is there a readyz endpoint for checking server readiness?
  phrasing_ops: 1
  slug: miniflux-readyz-api
- description: The Health Check API from Miniflux — 1 operation(s) for health check.
  name: Miniflux Health Check API
  phrasing_intents:
  - id: get_healthcheck
    intent: Check the server health
    question: Is the server up and responding?
  phrasing_ops: 1
  slug: miniflux-health-check-api
artifact_total: 56
common:
- group: other
  href: https://artifacts.apis.io/miniflux/capabilities/miniflux-capability-edges.yml
  title: Miniflux Business Capability Map
  type: CapabilityMap
  url: capabilities/miniflux-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://miniflux.app/feed
- group: design
  href: https://artifacts.apis.io/miniflux/json-ld/miniflux-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/miniflux-context.jsonld
- group: design
  href: https://artifacts.apis.io/miniflux/vocabulary/miniflux-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/miniflux-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/miniflux/data-model/miniflux-data-model.yml
  title: ''
  type: DataModel
  url: data-model/miniflux-data-model.yml
- group: agent
  href: https://artifacts.apis.io/miniflux/agentic-access/miniflux-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/miniflux-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/miniflux/rules/miniflux-rules.yml
  title: ''
  type: Spectral
  url: rules/miniflux-rules.yml
- group: design
  href: https://artifacts.apis.io/miniflux/conformance/miniflux-conformance.yml
  title: ''
  type: Conformance
  url: conformance/miniflux-conformance.yml
- group: agent
  href: https://artifacts.apis.io/miniflux/mcp/miniflux-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/miniflux-mcp.yml
- group: build
  href: https://artifacts.apis.io/miniflux/packages/miniflux-packages.yml
  title: ''
  type: SDKs
  url: packages/miniflux-packages.yml
- group: build
  href: https://artifacts.apis.io/miniflux/packages/miniflux-packages.yml
  title: ''
  type: Packages
  url: packages/miniflux-packages.yml
- group: auth
  href: https://artifacts.apis.io/miniflux/security/miniflux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miniflux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://miniflux.app/
- group: docs
  title: ''
  type: Documentation
  url: https://miniflux.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://miniflux.app/docs/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://miniflux.app/docs/installation.html
- group: operate
  title: ''
  type: Support
  url: https://github.com/miniflux/v2/issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/miniflux
created: '2026-09-21'
description: Miniflux is an open-source minimalist feed reader focused on simplicity and privacy. It provides a clean web interface, supports self‑hosting via binary, Docker, or packages, and offers a RESTful API for managing feeds, entries, categories, and users. The project emphasizes readability, low resource usage, and no telemetry, making it suitable for personal and small‑team use.
json_schemas:
- name: GetIntegrationsStatusResponse
  property_count: 1
  slug: miniflux-get-integrations-status-response
- name: GetLivenessResponse
  property_count: 1
  slug: miniflux-get-liveness-response
- name: GetReadinessResponse
  property_count: 1
  slug: miniflux-get-readiness-response
- name: GetV1ApiKeysResponse
  property_count: 1
  slug: miniflux-get-v1-api-keys-response
- name: GetV1Categories40FeedsResponse
  property_count: 23
  slug: miniflux-get-v1-categories40-feeds-response
- name: GetV1EnclosuresEnclosureidResponse
  property_count: 7
  slug: miniflux-get-v1-enclosures-enclosureid-response
- name: GetV1EntriesIdsResponse
  property_count: 2
  slug: miniflux-get-v1-entries-ids-response
- name: GetV1EntriesResponse
  property_count: 2
  slug: miniflux-get-v1-entries-response
- name: GetV1Entries888Response
  property_count: 17
  slug: miniflux-get-v1-entries888-response
- name: GetV1ExportResponse
  property_count: 1
  slug: miniflux-get-v1-export-response
- name: GetV1FeedsFeedidIconResponse
  property_count: 3
  slug: miniflux-get-v1-feeds-feedid-icon-response
- name: GetV1FeedsResponse
  property_count: 23
  slug: miniflux-get-v1-feeds-response
- name: GetV1Feeds42Response
  property_count: 23
  slug: miniflux-get-v1-feeds42-response
- name: GetV1MeResponse
  property_count: 15
  slug: miniflux-get-v1-me-response
- name: GetV1UsersFoobarResponse
  property_count: 15
  slug: miniflux-get-v1-users-foobar-response
- name: GetV1Users270Response
  property_count: 15
  slug: miniflux-get-v1-users270-response
- name: GetV1VersionResponse
  property_count: 7
  slug: miniflux-get-v1-version-response
- name: GetVersionResponse
  property_count: 1
  slug: miniflux-get-version-response
- name: PostV1ApiKeysRequest
  property_count: 1
  slug: miniflux-post-v1-api-keys-request
- name: PostV1ApiKeysResponse
  property_count: 6
  slug: miniflux-post-v1-api-keys-response
- name: PostV1FeedsRequest
  property_count: 13
  slug: miniflux-post-v1-feeds-request
- name: PostV1ImportRequest
  property_count: 1
  slug: miniflux-post-v1-import-request
- name: PostV1ImportResponse
  property_count: 1
  slug: miniflux-post-v1-import-response
- name: PostV1UsersRequest
  property_count: 5
  slug: miniflux-post-v1-users-request
- name: PostV1UsersResponse
  property_count: 14
  slug: miniflux-post-v1-users-response
- name: PutV1EnclosuresEnclosureidRequest
  property_count: 1
  slug: miniflux-put-v1-enclosures-enclosureid-request
- name: PutV1EntriesEntryidRequest
  property_count: 2
  slug: miniflux-put-v1-entries-entryid-request
- name: PutV1EntriesEntryidResponse
  property_count: 19
  slug: miniflux-put-v1-entries-entryid-response
- name: PutV1EntriesRequest
  property_count: 3
  slug: miniflux-put-v1-entries-request
- name: PutV1Feeds42Request
  property_count: 15
  slug: miniflux-put-v1-feeds42-request
- name: PutV1Feeds42Response
  property_count: 23
  slug: miniflux-put-v1-feeds42-response
- name: PutV1Users270Request
  property_count: 14
  slug: miniflux-put-v1-users270-request
- name: PutV1Users270Response
  property_count: 14
  slug: miniflux-put-v1-users270-response
jsonld:
- class_count: 55
  name: Miniflux Context
  property_count: 83
  slug: miniflux-context
layout: provider
modified: '2026-10-06'
name: Miniflux
nav: Providers
network: true
overview: 'Miniflux is listed with 19 APIs on the [APIs.io](https://apis.io/) network, including Api Keys API, Categories API, Enclosures API, and 16 more. Tagged areas include Feed Reader, Open Source, Self-Hosted, Minimalist, and Privacy.


  The Miniflux catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Miniflux''s developer surface includes documentation, API reference, getting-started guide, support, and 14 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Miniflux API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: miniflux-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.8
    developer_ergonomics: 39.5
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 21.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 20
      marker_coverage: 100.0
      total: 20
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/miniflux/miniflux-2026-10-11T111125.png
security:
- kind: domain-security
  name: Miniflux Domain Security
  slug: miniflux-domain-security
  summary_line: TLSv1.3 · DMARC
slug: miniflux
tags:
- Feed Reader
- Open Source
- Self-Hosted
- Minimalist
- Privacy
website: https://miniflux.app/
---
