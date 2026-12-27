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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IMDb-API Agentic Access
  operation_count: 37
  slug: imdb-api-agentic-access
  summary_line: 37 operations
api_count: 1
apis:
- baseURL: https://imdb-api.com
  baseurl_source: declared
  description: Wikipedia, external sites, reviews, FAQ and other ancillary data.
  name: IMDb-API External API
  slug: imdb-api-external-api
- baseURL: https://imdb-api.com
  baseurl_source: declared
  description: Curated and aggregated lists (Top 250, Most Popular, In Theaters, Coming Soon, Box Office).
  name: IMDb-API Lists API
  slug: imdb-api-lists-api
- baseURL: https://imdb-api.com
  baseurl_source: declared
  description: People (actors, directors, writers) information and awards.
  name: IMDb-API Name API
  slug: imdb-api-name-api
- baseURL: https://imdb-api.com
  baseurl_source: declared
  description: Free-text and faceted search across titles, names, companies and keywords.
  name: IMDb-API Search API
  slug: imdb-api-search-api
- baseURL: https://imdb-api.com
  baseurl_source: declared
  description: Movie and series metadata, posters, images, trailers, cast, ratings.
  name: IMDb-API Title API
  slug: imdb-api-title-api
- baseURL: https://imdb-api.com
  baseurl_source: declared
  description: Image utilities and account usage.
  name: IMDb-API Tools API
  slug: imdb-api-tools-api
artifact_total: 65
collections:
- collection_type: open
  name: IMDb-API (TV-API) External API
  slug: open-imdb-api-external-api
- collection_type: open
  name: IMDb-API (TV-API) External Lists API
  slug: open-imdb-api-lists-api
- collection_type: open
  name: IMDb-API (TV-API) External Name API
  slug: open-imdb-api-name-api
- collection_type: open
  name: IMDb-API (TV-API) External Search API
  slug: open-imdb-api-search-api
- collection_type: open
  name: IMDb-API (TV-API) External Title API
  slug: open-imdb-api-title-api
- collection_type: open
  name: IMDb-API (TV-API) External Tools API
  slug: open-imdb-api-tools-api
- collection_type: open
  name: IMDb-API (TV-API)
  slug: open-imdb-api
common:
- group: design
  href: https://artifacts.apis.io/imdb-api/rules/imdb-api-rules.yml
  title: ''
  type: Spectral
  url: rules/imdb-api-rules.yml
- group: design
  href: https://artifacts.apis.io/imdb-api/rules/imdb-api-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/imdb-api-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/imdb-api/data-model/imdb-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imdb-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/imdb-api/conformance/imdb-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imdb-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/imdb-api/hosts/imdb-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imdb-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/imdb-api/vendors/imdb-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imdb-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tv-api.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://tv-api.com/Status
- group: company
  title: ''
  type: Blog
  url: https://tv-api.com/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/IMDb-API/IMDbApiLib/issues
- group: agent
  href: https://artifacts.apis.io/imdb-api/agentic-access/imdb-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imdb-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/imdb-api/security/imdb-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imdb-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/imdb-api/authentication/imdb-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imdb-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tv-api.com/
- group: company
  title: ''
  type: LegacyWebsite
  url: https://imdb-api.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://tv-api.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IMDb-API
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/IMDb-API/IMDbApiLib
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/IMDb-API/IMDbApiClient
- group: build
  title: IMDbApiLib (C# / NuGet)
  type: SDKs
  url: https://github.com/IMDb-API/IMDbApiLib
- group: build
  title: IMDbApiClient (Windows desktop)
  type: Client
  url: https://github.com/IMDb-API/IMDbApiClient
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/imdb-api/rules/imdb-api-rules.yml
  title: ''
  type: SpectralRules
  url: rules/imdb-api-rules.yml
- group: design
  href: https://artifacts.apis.io/imdb-api/vocabulary/imdb-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imdb-api-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/imdb-api/plans/imdb-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imdb-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/imdb-api/rate-limits/imdb-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/imdb-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/imdb-api/finops/imdb-api-finops.yml
  title: ''
  type: FinOps
  url: finops/imdb-api-finops.yml
- group: build
  title: ''
  type: Tools
  url: ''
coverage:
  checked: '2026-12-09'
  detail: The API reference page requires a JavaScript‑rendered interface to display the contract and provides no machine‑readable OpenAPI/Swagger document.
  evidence:
  - status: 200
    url: https://tv-api.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: Community web service (operated under the IMDb-API / TV-API brand) providing movie, TV series and cast information in JSON. Aggregates data from IMDb, TheMovieDb, Wikipedia, Rotten Tomatoes, Metacritic, TheTVDB, FilmAffinity and YouTube. Originally hosted at imdb-api.com and migrated to tv-api.com. Operated by the IMDb-API GitHub user (open source C# client library and Windows client app). NOT an official IMDb / Amazon product — IMDb itself does not expose a public API; community scrapers such as this one (alongside OMDb, TMDB and Apify's IMDb scraper) fill the gap.
examples:
- key_count: 3
  name: IMDb-API Fullcast Example
  slug: imdb-api-fullcast-example
- key_count: 3
  name: IMDb-API Ratings Example
  slug: imdb-api-ratings-example
- key_count: 3
  name: IMDb-API Search Example
  slug: imdb-api-search-example
- key_count: 3
  name: IMDb-API Title Example
  slug: imdb-api-title-example
- key_count: 3
  name: IMDb-API Top250Movies Example
  slug: imdb-api-top250movies-example
- key_count: 3
  name: IMDb-API Usage Example
  slug: imdb-api-usage-example
features:
- description: Full movie / series / episode metadata by IMDb tt-id.
  name: Title metadata
- description: IMDb, Metacritic, Rotten Tomatoes, TMDB and FilmAffinity scores in a single response.
  name: Aggregated ratings
- description: Directors, writers, actors and other crew with IMDb nm-ids.
  name: Full cast and crew
- description: Title, movie, series, name, episode, company and keyword search; plus faceted advanced search.
  name: Search
- description: Top 250 movies and TV, Most Popular, In Theaters, Coming Soon, Weekend & All-Time Box Office.
  name: Curated lists
- description: Posters, image galleries, trailers and YouTube trailer URLs.
  name: Media assets
- description: Cross-platform identifiers (Netflix, FilmAffinity, TheTVDB) and Wikipedia plot summaries.
  name: External links
- description: User reviews and Metacritic critic reviews.
  name: Reviews
- description: Server-side resize for arbitrary URLs and preset-token poster resizing.
  name: Image utilities
- description: Per-key daily quota consumption via /API/Usage.
  name: Usage telemetry
finops:
- has_sources: true
  method: derived
  name: IMDb-API Finops
  primary_unit: requests per day
  service_category: ''
  slug: imdb-api-finops
  template: false
image: https://tv-api.com/images/original/Apple-TV-Plus-Logo.png
integrations:
- description: Primary source of title and name ids.
  name: IMDb
- description: Source of secondary ratings and additional metadata.
  name: TheMovieDb (TMDB)
- description: Critic and audience scores.
  name: Rotten Tomatoes
- description: Metascore and critic reviews.
  name: Metacritic
- description: Community ratings.
  name: FilmAffinity
- description: External TV id linkage.
  name: TheTVDB
- description: Plot summaries and PlotLocal in multiple languages.
  name: Wikipedia
- description: Trailer video resolution.
  name: YouTube
- description: Alternative IMDb data path documented in the broader ecosystem.
  name: Apify
- description: Adjacent community IMDb wrapper consumers often compare.
  name: OMDb API
json_schemas:
- name: Name
  property_count: 11
  slug: imdb-api-name
- name: Rating
  property_count: 11
  slug: imdb-api-rating
- name: SearchResult
  property_count: 5
  slug: imdb-api-search-result
- name: Title
  property_count: 22
  slug: imdb-api-title
- name: Usage
  property_count: 3
  slug: imdb-api-usage
json_structures:
- name: IMDb-API Name Structure
  property_count: 0
  slug: imdb-api-name-structure
- name: IMDb-API Rating Structure
  property_count: 0
  slug: imdb-api-rating-structure
- name: IMDb-API Title Structure
  property_count: 0
  slug: imdb-api-title-structure
jsonld:
- class_count: 41
  name: Imdb Api Context
  property_count: 0
  slug: imdb-api-context
layout: provider
modified: '2026-10-06'
name: IMDb-API
nav: Providers
network: true
overview: 'IMDb-API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including External API, Lists API, Name API, and 3 more. Tagged areas include Video, Movies, TV, Entertainment, and Metadata.


  The IMDb-API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  IMDb-API''s developer surface includes engineering blog, authentication, pricing, tooling, and 23 more developer resources.'
plans:
- name: IMDb-API Plans Pricing
  plan_count: 2
  slug: imdb-api-plans-pricing
- name: IMDb-API Price Estimates
  plan_count: 0
  slug: imdb-api-price-estimates
random_paper: 11
rate_limits:
- limit_count: 0
  name: IMDb-API Rate Limits
  slug: imdb-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IMDb-API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: imdb-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: IMDb-API API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: imdb-api-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 48.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.36
  coverage:
    artifact_dirs: 32
    catalog_earned: 74.0
    catalog_earned_first_party: 8.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 70.6
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/imdb-api/imdb-api-2026-06-20T183246.png
security:
- kind: authentication
  name: IMDb-API Authentication
  slug: imdb-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IMDb-API Domain Security
  slug: imdb-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imdb-api
solutions:
- description: 100 requests/day for hobbyists and prototypes.
  name: Free tier
- description: Small-to-growing applications (5k-10k requests/day).
  name: Standard / Plus
- description: Production applications (30k-999k requests/day, unlimited IP authorizations).
  name: Premium
tags:
- Video
- Movies
- TV
- Entertainment
- Metadata
- Ratings
- Public APIs
use_cases:
- description: Hydrate an in-house movie or TV catalog with posters, plots, cast and ratings.
  name: Media catalog enrichment
- description: Drive what-to-watch suggestions from Top 250, Most Popular and similar-titles signals.
  name: Recommendation systems
- description: Surface IMDb, Metacritic and Rotten Tomatoes scores in a single UI.
  name: Review aggregation
- description: Track weekend and all-time box office performance.
  name: Box office dashboards
- description: Answer movie and cast questions from a conversational agent.
  name: Entertainment chatbots
website: https://tv-api.com/
---
