---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 21.6
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Blazing-fast full-text `search` query across all 4M+ podcasts and 200M+ episodes, with filters for country, genre, language, publish date, and whether a transcript is available, and sortable by exactn
  name: Taddy Podcast Search API
  slug: taddy-podcast-search-api
- description: 'Look up podcast series and episodes via getPodcastSeries, getPodcastEpisode, getMultiplePodcastSeries, getMultiplePodcastEpisodes, and getLatestPodcastEpisodes, keyed by Taddy uuid, name, RSS URL, or '
  name: Taddy Podcast Series & Episodes API
  slug: taddy-podcast-series-episodes-api
- description: Retrieve episode transcripts with getEpisodeTranscript and the transcriptWithSpeakersAndTimecodes field, including per-line text, speaker names, and start/end timecodes, backed by Taddy's automatic tr
  name: Taddy Episode Transcripts API
  slug: taddy-transcripts-api
- description: Fetch chapter markers for an episode via getEpisodeChapters and the chapters field, returning chapter titles and start timecodes for chapterized podcasts.
  name: Taddy Episode Chapters API
  slug: taddy-episode-chapters-api
- description: Resolve Apple Podcasts / iTunes metadata for a podcast with getItunesInfo and the itunesInfo field, including iTunes ID, base artwork URL, categories, and content advisory.
  name: Taddy iTunes Info API
  slug: taddy-itunes-info-api
- description: Retrieve daily top charts and popular content with getTopChartsByCountry, getTopChartsByGenre, and getPopularContent, filterable by country, genre, and language.
  name: Taddy Top Charts & Popular API
  slug: taddy-top-charts-popular-api
- description: Access webcomic and creator data via getComicSeries, getComicIssue, getCreator, and getMultipleCreators, covering comic series, individual issues, and the artists, writers, and other creators behind t
  name: Taddy Comics & Creators API
  slug: taddy-comics-creators-api
- description: Real-time webhook notifications for new and updated content, delivering events such as podcast.created, podcast.updated, podcast.deleted, podcast.new_episodes, and matching creator/creatorcontent even
  name: Taddy Webhooks API
  slug: taddy-webhooks-api
- description: Monitor plan consumption with getApiRequestsRemaining (monthly API request quota) and getTranscriptCreditsRemaining (monthly transcript credit allocation).
  name: Taddy Account & Usage API
  slug: taddy-account-usage-api
- baseURL: https://ax3.taddy.org
  baseurl_source: declared
  description: Taddy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Taddy API
  slug: taddy-api
artifact_total: 25
asyncapis:
- description: ''
  name: Taddy Webhooks
  slug: taddy-webhooks
collections:
- collection_type: open
  name: Taddy GraphQL API
  slug: open-taddy
common:
- group: design
  href: https://artifacts.apis.io/taddy/rules/taddy-rules.yml
  title: ''
  type: Spectral
  url: rules/taddy-rules.yml
- group: design
  href: https://artifacts.apis.io/taddy/json-ld/taddy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taddy-context.jsonld
- group: design
  href: https://artifacts.apis.io/taddy/vocabulary/taddy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taddy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taddy/asyncapi/taddy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taddy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/taddy/data-model/taddy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taddy-data-model.yml
- group: operate
  href: https://artifacts.apis.io/taddy/changelog/taddy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taddy-changelog.yml
- group: design
  href: https://artifacts.apis.io/taddy/conformance/taddy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taddy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taddy/llms/taddy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taddy-llms.txt
- group: other
  href: https://artifacts.apis.io/taddy/hosts/taddy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taddy-hosts.yml
- group: build
  href: https://artifacts.apis.io/taddy/integrations/taddy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/taddy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/taddy/vendors/taddy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taddy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taddy.org/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://taddy.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taddy.org/terms-of-service/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://taddy.org/developers/pricing
- group: start
  title: ''
  type: Login
  url: https://taddy.org/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://taddy.org/developers/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.taddy.org
- group: auth
  href: https://artifacts.apis.io/taddy/security/taddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taddy-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taddyorg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taddy
- group: company
  title: ''
  type: Website
  url: https://taddy.org/
- group: docs
  title: ''
  type: Documentation
  url: https://taddy.org/developers
- group: commercial
  href: https://artifacts.apis.io/taddy/plans/taddy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taddy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/taddy/rate-limits/taddy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taddy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taddy/finops/taddy-finops.yml
  title: ''
  type: FinOps
  url: finops/taddy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://taddy.org/blog
- group: docs
  title: ''
  type: Documentation
  url: https://taddy.org/developers/podcast-api
coverage:
  checked: '2026-12-12'
  detail: Provider docs are HTML pages without a machine‑readable OpenAPI, AsyncAPI, GraphQL SDL or other contract.
  evidence:
  - status: 200
    url: https://taddy.org/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-03'
description: Taddy is a GraphQL API for podcasts and comics, giving developers access to over 4 million podcasts and 200 million episodes, plus real-time full-text search, automatically generated episode transcripts, chapters, iTunes metadata, daily top charts, webcomic and creator data, and webhook notifications for new or updated content. All queries hit a single GraphQL endpoint at https://api.taddy.org authenticated with X-USER-ID and X-API-KEY headers.
finops:
- has_sources: true
  method: generated
  name: Taddy Finops
  primary_unit: ''
  service_category: Media and Content APIs
  slug: taddy-finops
  template: false
graphqls:
- description: Taddy is a **native GraphQL API** for podcasts and comics. It gives developers
  name: Taddy GraphQL API
  slug: taddy-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taddy.png
json_schemas:
- name: PostFeedsAddComicseriesRequest
  property_count: 1
  slug: taddy-post-feeds-add-comicseries-request
- name: PostFeedsAddComicseriesResponse
  property_count: 2
  slug: taddy-post-feeds-add-comicseries-response
- name: PostFeedsAddCreatorRequest
  property_count: 1
  slug: taddy-post-feeds-add-creator-request
- name: PostFeedsAddCreatorResponse
  property_count: 2
  slug: taddy-post-feeds-add-creator-response
- name: PostFeedsAddPodcastseriesResponse
  property_count: 2
  slug: taddy-post-feeds-add-podcastseries-response
- name: PostResponse
  property_count: 2
  slug: taddy-post-response
jsonld:
- class_count: 8
  name: Taddy Context
  property_count: 8
  slug: taddy-context
layout: provider
modified: '2026-07-03'
name: Taddy
nav: Providers
network: true
overview: 'Taddy is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Comics, GraphQL, Search, and Transcripts.


  The Taddy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Taddy''s developer surface includes changelog, support, pricing, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: Taddy Plans Pricing
  plan_count: 4
  slug: taddy-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Taddy Rate Limits
  slug: taddy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Taddy API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: taddy-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 39.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.29
  coverage:
    artifact_dirs: 27
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 37.5
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 39.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taddy/taddy-2026-10-11T130600.png
security:
- kind: domain-security
  name: Taddy Domain Security
  slug: taddy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: taddy
tags:
- Podcasts
- Comics
- GraphQL
- Search
- Transcripts
- Media
- Content
- Audio
- Webhook
- Episodes
website: https://taddy.org/
---
