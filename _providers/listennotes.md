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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Listen Notes Agentic Access
  operation_count: 32
  slug: listennotes-agentic-access
  summary_line: 32 operations · 11 acting
api_count: 2
apis:
- baseURL: https://listen-api.listennotes.com/api/v2
  baseurl_source: declared
  description: Endpoints to get insights of podcasts, e.g., audience demographics.
  name: Listen Notes Insights API
  phrasing_intents:
  - id: getPodcastAudience
    intent: Get a podcast's audience demographics
    question: What regions does a podcast's audience come from?
  - id: getPodcastsByDomainName
    intent: Find podcasts by publisher domain
    question: Which podcasts are published by a given website domain?
  phrasing_ops: 2
  slug: insights-api
- baseURL: https://listen-api.listennotes.com/api/v2
  baseurl_source: declared
  description: Endpoints to fetch Listen Later playlists data.
  name: Listen Notes Playlist API
  phrasing_intents:
  - id: deletePlaylist
    intent: Delete a playlist
    question: How do I permanently delete a playlist?
  - id: updatePlaylist
    intent: Rename or change a playlist's visibility
    question: How do I make my playlist private?
  - id: getPlaylistById
    intent: Get a playlist's episodes or podcasts
    question: How do I see the episodes in a playlist?
  - id: createPlaylist
    intent: Create an empty playlist
    question: How do I create a new playlist to save episodes?
  - id: getPlaylists
    intent: List my playlists
    question: Which playlists do I have access to?
  - id: addPlaylistItem
    intent: Add an episode or podcast to a playlist
    question: How do I save an episode to a playlist?
  - id: updatePlaylistItemNotes
    intent: Edit notes on a playlist item
    question: How do I add notes to an episode saved in a playlist?
  - id: deletePlaylistItem
    intent: Remove an item from a playlist
    question: How do I take an episode out of a playlist?
  phrasing_ops: 8
  slug: playlist-api
- baseURL: https://listen-api.listennotes.com/api/v2
  baseurl_source: declared
  description: Endpoints to improve the podcast database.
  name: Listen Notes Podcaster API
  phrasing_intents:
  - id: deletePodcastById
    intent: Request deletion of a podcast
    question: How do I get a podcast removed from Listen Notes?
  - id: submitPodcast
    intent: Submit a podcast to Listen Notes
    question: How do I add a new podcast to Listen Notes?
  - id: refreshRss
    intent: Refresh a podcast's RSS feed
    question: How do I force Listen Notes to re-read a podcast's RSS feed?
  phrasing_ops: 3
  slug: listennotes-podcaster-api-api
- baseURL: https://listen-api.listennotes.com/api/v2
  baseurl_source: declared
  description: Endpoints to search podcasts and episodes.
  name: Listen Notes Search API
  phrasing_intents:
  - id: search
    intent: Search podcasts, episodes and lists
    question: How do I find podcasts about a given topic?
  - id: typeahead
    intent: Autocomplete search terms and genres
    question: What podcasts or genres start with a given word?
  - id: searchEpisodeTitles
    intent: Find episodes by title
    question: How do I find a specific episode by its title?
  - id: getTrendingSearches
    intent: Get trending search terms
    question: What are the most popular searches on Listen Notes right now?
  - id: getRelatedSearches
    intent: Suggest related search terms
    question: What else could I search for after typing a topic?
  - id: spellcheck
    intent: Correct a misspelled search term
    question: How do I fix a typo in a search term?
  phrasing_ops: 6
  slug: listennotes-search-api-api
- baseURL: https://listen-api.listennotes.com/api/v2
  baseurl_source: declared
  description: Endpoints to fetch podcasts, episodes, charts, and reference data.
  name: Listen Notes Directory API
  phrasing_intents:
  - id: getBestPodcasts
    intent: List the best podcasts by genre
    question: Which podcasts are the best in a given genre?
  - id: getPodcastById
    intent: Get a podcast's metadata and episodes
    question: How do I get the episodes of one podcast?
  - id: getEpisodeById
    intent: Get an episode's metadata
    question: How do I get the details of a single episode?
  - id: getEpisodesInBatch
    intent: Batch fetch basic metadata for episodes
    question: Can I fetch several episodes' basic metadata in one request?
  - id: getPodcastsInBatch
    intent: Batch fetch basic metadata for podcasts
    question: Can I import a list of podcasts by RSS URL in one request?
  - id: getCuratedPodcastById
    intent: Get a curated podcast list
    question: How do I get the podcasts in a curated list?
  - id: getGenres
    intent: List podcast genres
    question: What podcast genres are supported?
  - id: getRegions
    intent: List countries for best podcasts
    question: Which countries can I filter best podcasts by?
  phrasing_ops: 13
  slug: listennotes-directory-api-api
- baseURL: https://listen-api.listennotes.com/api/v2
  baseurl_source: declared
  description: 'The Listen API: Podcast Search, Directory, And Insights API API from Listen Notes, for listen api: podcast search, directory, and insights api.'
  name: 'Listen Notes Listen API: Podcast Search, Directory, And Insights API'
  slug: listennotes-listen-api-podcast-search-directory-and-insights-api-api
artifact_total: 25
asyncapis:
- description: ''
  name: Listennotes Webhooks
  slug: listennotes-webhooks
collections:
- collection_type: open
  name: 'Listen API: Podcast Search, Directory, and Insights Directory API API'
  slug: open-listennotes-directory-api-api
- collection_type: open
  name: 'Listen API: Podcast Search, Directory, and Insights Directory API Insights API API'
  slug: open-listennotes-insights-api-api
- collection_type: open
  name: 'Listen API: Podcast Search, Directory, and Insights Directory API Playlist API API'
  slug: open-listennotes-playlist-api-api
- collection_type: open
  name: 'Listen API: Podcast Search, Directory, and Insights Directory API Podcaster API API'
  slug: open-listennotes-podcaster-api-api
- collection_type: open
  name: 'Listen API: Podcast Search, Directory, and Insights Directory API Search API API'
  slug: open-listennotes-search-api-api
- collection_type: open
  name: Listen API (Listen Notes)
  slug: open-listennotes
common:
- group: agent
  href: https://artifacts.apis.io/listennotes/mcp/listennotes-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/listennotes-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/listennotes/json-ld/listennotes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/listennotes-context.jsonld
- group: design
  href: https://artifacts.apis.io/listennotes/asyncapi/listennotes-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/listennotes-webhooks.yml
- group: design
  href: https://artifacts.apis.io/listennotes/data-model/listennotes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/listennotes-data-model.yml
- group: design
  href: https://artifacts.apis.io/listennotes/errors/listennotes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/listennotes-problem-types.yml
- group: other
  href: https://artifacts.apis.io/listennotes/overlays/listennotes-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/listennotes-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/listennotes/rules/listennotes-rules.yml
  title: ''
  type: Spectral
  url: rules/listennotes-rules.yml
- group: design
  href: https://artifacts.apis.io/listennotes/vocabulary/listennotes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listennotes-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/listennotes/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/listennotes/conformance/listennotes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listennotes-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listennotes/llms/listennotes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listennotes-llms.txt
- group: agent
  href: https://artifacts.apis.io/listennotes/well-known/listennotes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listennotes-well-known.yml
- group: other
  href: https://artifacts.apis.io/listennotes/hosts/listennotes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listennotes-hosts.yml
- group: other
  href: https://artifacts.apis.io/listennotes/vendors/listennotes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listennotes-vendors.yml
- group: build
  href: https://artifacts.apis.io/listennotes/packages/listennotes-packages.yml
  title: ''
  type: SDKs
  url: packages/listennotes-packages.yml
- group: build
  href: https://artifacts.apis.io/listennotes/packages/listennotes-packages.yml
  title: ''
  type: Packages
  url: packages/listennotes-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.listennotes.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.listennotes.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listennotes.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.listennotes.com/api/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.listennotes.com/blog/
- group: other
  href: https://artifacts.apis.io/listennotes/capabilities/listennotes-capability-edges.yml
  title: Listen Notes Business Capability Map
  type: CapabilityMap
  url: capabilities/listennotes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/listennotes/agentic-access/listennotes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/listennotes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/listennotes/security/listennotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listennotes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/listennotes/authentication/listennotes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listennotes-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ListenNotes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/listen-notes
- group: company
  title: ''
  type: Website
  url: https://www.listennotes.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.listennotes.com/api/docs/
- group: commercial
  href: https://artifacts.apis.io/listennotes/plans/listennotes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listennotes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/listennotes/rate-limits/listennotes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/listennotes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/listennotes/finops/listennotes-finops.yml
  title: ''
  type: FinOps
  url: finops/listennotes-finops.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://www.podcastapi.com/apis.json
- group: agent
  title: ''
  type: APIsJSONWellKnown
  url: https://www.podcastapi.com/.well-known/apis.json
- group: other
  title: ''
  type: ApiCatalog
  url: https://www.podcastapi.com/.well-known/api-catalog
- group: docs
  title: ''
  type: OpenAPIYaml
  url: https://listen-api.listennotes.com/api/v2/openapi.yaml
- group: agent
  title: ''
  type: LLMsTXT
  url: https://www.podcastapi.com/llms.txt
- group: agent
  title: ''
  type: LLMsFullTXT
  url: https://www.podcastapi.com/llms-full.txt
- group: agent
  title: ''
  type: SkillsRepo
  url: https://github.com/PodcastAPI/skills
- group: commercial
  href: https://artifacts.apis.io/listennotes/terms/listennotes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/listennotes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/listennotes/privacy/listennotes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/listennotes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/listennotes/eligibility/listennotes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/listennotes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/listennotes/ai-preferences/listennotes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/listennotes-ai-preferences.yml
created: '2026-07-03'
description: Listen Notes runs the largest podcast search engine and database, and exposes it as the Listen API - a simple, no-nonsense podcast search, directory, and insights REST API. It lets developers full-text search millions of podcasts and episodes by people, places, and topics; fetch podcast and episode metadata; browse best-podcasts charts, curated lists, and genres; retrieve podcast/episode recommendations; power typeahead autocomplete; and pull audience demographics and publisher-domain insights. The API is served at https://listen-api.listennotes.com/api/v2 and authenticated with an X-ListenAPI-Key header, with FREE, PRO, and ENTERPRISE plans billed on a request basis.
finops:
- has_sources: true
  method: derived
  name: Listen Notes Finops
  primary_unit: requests/month
  service_category: ''
  slug: listennotes-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/listennotes.png
jsonld:
- class_count: 47
  name: Listennotes Context
  property_count: 104
  slug: listennotes-context
layout: provider
modified: '2026-09-16'
name: Listen Notes
nav: Providers
network: true
overview: 'Listen Notes publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Insights API, Playlist API, Podcaster API, and 3 more. Tagged areas include Podcasts, Podcast Search, Podcast Directory, Search, and Audio.


  The Listen Notes catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Listen Notes'' developer surface includes support, pricing, engineering blog, authentication, documentation, and 38 more developer resources.'
plans:
- name: Listen Notes Plans Pricing
  plan_count: 3
  slug: listennotes-plans-pricing
- name: Listen Notes Price Estimates
  plan_count: 0
  slug: listennotes-price-estimates
random_paper: 8
rate_limits:
- limit_count: 8
  name: Listen Notes Rate Limits
  slug: listennotes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Listen Notes API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: listennotes-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.68
  coverage:
    artifact_dirs: 39
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 44.8
    discoverability: 91.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/listennotes/listennotes-2026-07-25T225323.png
security:
- kind: authentication
  name: Listen Notes Authentication
  slug: listennotes-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Listen Notes Domain Security
  slug: listennotes-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: listennotes-fetch-podcast-details
  slug: listennotes-fetch-podcast-details
  url: https://artifacts.apis.io/listennotes/skills/listennotes-fetch-podcast-details.md
- name: listennotes-manage-podcast
  slug: listennotes-manage-podcast
  url: https://artifacts.apis.io/listennotes/skills/listennotes-manage-podcast.md
- name: search
  slug: listennotes-search
  url: https://artifacts.apis.io/listennotes/skills/listennotes-search.md
slug: listennotes
tags:
- Podcasts
- Podcast Search
- Podcast Directory
- Search
- Audio
- Media
- Podcast Insights
website: https://www.listennotes.com/api/
---
