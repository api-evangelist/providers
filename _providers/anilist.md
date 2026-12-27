---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AniList Agentic Access
  operation_count: 4
  slug: anilist-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 3
apis:
- description: The AniList GraphQL API v2 is the primary public developer interface for AniList.co. It exposes anime, manga, character, staff, studio, user, activity, review, recommendation, thread, comment, notific
  name: AniList GraphQL API v2
  slug: anilist-graphql-api-v2
- baseURL: https://graphql.anilist.co
  baseurl_source: declared
  description: OAuth2 authorization code and implicit grant endpoints
  name: AniList O Auth2 API
  phrasing_intents:
  - id: oauthAuthorize
    intent: Start the OAuth2 authorization flow
    question: How do I send a user to AniList to log in and grant my app access?
  - id: oauthExchangeToken
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: oauthAuthPin
    intent: Get the OAuth2 auth pin for manual entry
    question: Can a user copy an access token from a page instead of a redirect URI?
  phrasing_ops: 3
  slug: anilist-oauth2-api
- baseURL: https://graphql.anilist.co
  baseurl_source: declared
  description: GraphQL query and mutation endpoint
  name: AniList Graph QL API
  phrasing_intents:
  - id: executeGraphQL
    intent: Run a GraphQL query or mutation
    question: How do I fetch a user's anime list with AniList?
  phrasing_ops: 1
  slug: anilist-graph-ql-api
artifact_total: 131
collections:
- collection_type: open
  name: AniList API v2 GraphQL API
  slug: open-anilist-graphql-api
- collection_type: open
  name: AniList API v2 GraphQL OAuth2 API
  slug: open-anilist-oauth2-api
- collection_type: open
  name: AniList GraphQL API v2
  slug: open-anilist
common:
- group: commercial
  href: https://artifacts.apis.io/anilist/finops/anilist-finops.yml
  title: ''
  type: FinOps
  url: finops/anilist-finops.yml
- group: design
  href: https://artifacts.apis.io/anilist/rules/anilist-rules.yml
  title: ''
  type: Spectral
  url: rules/anilist-rules.yml
- group: design
  href: https://artifacts.apis.io/anilist/rules/anilist-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/anilist-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/anilist/json-ld/anilist-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anilist-context.jsonld
- group: design
  href: https://artifacts.apis.io/anilist/vocabulary/anilist-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anilist-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anilist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anilist/data-model/anilist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anilist-data-model.yml
- group: design
  href: https://artifacts.apis.io/anilist/errors/anilist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anilist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anilist/conformance/anilist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anilist-conformance.yml
- group: other
  href: https://artifacts.apis.io/anilist/overlays/anilist-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anilist-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/anilist/hosts/anilist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anilist-hosts.yml
- group: build
  href: https://artifacts.apis.io/anilist/integrations/anilist-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anilist-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anilist/vendors/anilist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anilist-vendors.yml
- group: build
  href: https://artifacts.apis.io/anilist/packages/anilist-packages.yml
  title: ''
  type: Packages
  url: packages/anilist-packages.yml
- group: commercial
  href: https://artifacts.apis.io/anilist/plans/anilist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anilist-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://anilist.co/blog/
- group: operate
  title: ''
  type: Releases
  url: https://github.com/AniList/docs/releases
- group: agent
  href: https://artifacts.apis.io/anilist/agentic-access/anilist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anilist-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/anilist/security/anilist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anilist-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anilist/authentication/anilist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anilist-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://anilist.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anilist.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.anilist.co/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anilist.co/guide/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anilist.co/guide/graphql/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.anilist.co/guide/auth/
- group: start
  title: ''
  type: Signup
  url: https://anilist.co/signup
- group: start
  title: ''
  type: Login
  url: https://anilist.co/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anilist.co/settings/developer
- group: start
  title: ''
  type: Console
  url: https://anilist.co/settings/developer
- group: start
  title: ''
  type: Sandbox
  url: https://studio.apollographql.com/sandbox/explorer?endpoint=https%3A%2F%2Fgraphql.anilist.co
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.anilist.co/guide/terms-of-use#commercial-usage
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.anilist.co/guide/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anilist.co/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AniList
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/AniList/docs
- group: operate
  title: ''
  type: Support
  url: mailto:contact@anilist.co
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@anilist.co
- group: company
  title: ''
  type: Blog
  url: https://anistaff.medium.com/
- group: other
  title: ''
  type: X
  url: https://x.com/AniListco
- group: build
  title: ''
  type: SDKs
  url: https://github.com/topics/anilist
- group: build
  title: Community MCP Server (yuna0x0/anilist-mcp)
  type: Tools
  url: https://github.com/yuna0x0/anilist-mcp
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/anilist/terms/anilist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anilist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anilist/privacy/anilist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anilist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anilist/eligibility/anilist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anilist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anilist/ai-preferences/anilist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anilist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anilist/data-license/anilist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anilist-data-license.yml
coverage:
  checked: '2026-12-06'
  detail: The provider's GraphQL endpoint does not expose a downloadable schema or OpenAPI spec; only a minimal introspection query is possible.
  evidence:
  - status: 200
    url: https://anilist.co/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: AniList is an anime and manga database, tracking, and social platform serving over 500,000 anime and manga entries along with character, staff, studio, user, activity, review, recommendation, and forum thread data. The primary developer surface is a free public GraphQL API at https://graphql.anilist.co, with OAuth2 authentication (Authorization Code, Implicit, and Auth Pin flows) for read/write operations against user list and social data.
examples:
- key_count: 6
  name: AniList Airingschedule Example
  slug: anilist-airingschedule-example
- key_count: 15
  name: AniList Character Example
  slug: anilist-character-example
- key_count: 2
  name: AniList Characterimage Example
  slug: anilist-characterimage-example
- key_count: 8
  name: AniList Charactername Example
  slug: anilist-charactername-example
- key_count: 3
  name: AniList Fuzzydate Example
  slug: anilist-fuzzydate-example
- key_count: 4
  name: AniList Graphqlerror Example
  slug: anilist-graphqlerror-example
- key_count: 3
  name: AniList Graphqlrequest Example
  slug: anilist-graphqlrequest-example
- key_count: 3
  name: AniList Graphqlresponse Example
  slug: anilist-graphqlresponse-example
- key_count: 55
  name: AniList Media Example
  slug: anilist-media-example
- key_count: 4
  name: AniList Mediacoverimage Example
  slug: anilist-mediacoverimage-example
- key_count: 20
  name: AniList Medialist Example
  slug: anilist-medialist-example
- key_count: 5
  name: AniList Medialistcollection Example
  slug: anilist-medialistcollection-example
- key_count: 9
  name: AniList Mediatag Example
  slug: anilist-mediatag-example
- key_count: 4
  name: AniList Mediatitle Example
  slug: anilist-mediatitle-example
- key_count: 5
  name: AniList Pageinfo Example
  slug: anilist-pageinfo-example
- key_count: 6
  name: AniList Recommendation Example
  slug: anilist-recommendation-example
- key_count: 16
  name: AniList Review Example
  slug: anilist-review-example
- key_count: 27
  name: AniList Staff Example
  slug: anilist-staff-example
- key_count: 2
  name: AniList Staffimage Example
  slug: anilist-staffimage-example
- key_count: 7
  name: AniList Staffname Example
  slug: anilist-staffname-example
- key_count: 7
  name: AniList Studio Example
  slug: anilist-studio-example
- key_count: 22
  name: AniList Thread Example
  slug: anilist-thread-example
- key_count: 14
  name: AniList Threadcomment Example
  slug: anilist-threadcomment-example
- key_count: 5
  name: AniList Tokenrequest Example
  slug: anilist-tokenrequest-example
- key_count: 4
  name: AniList Tokenresponse Example
  slug: anilist-tokenresponse-example
- key_count: 23
  name: AniList User Example
  slug: anilist-user-example
- key_count: 2
  name: AniList Useravatar Example
  slug: anilist-useravatar-example
- key_count: 10
  name: AniList Useroptions Example
  slug: anilist-useroptions-example
features:
- description: 500,000+ anime and manga entries with rich metadata including titles, formats, statuses, episodes, chapters, durations, genres, tags, scores, popularity, trends, external links, and relations.
  name: Comprehensive Media Catalog
- description: Searchable directories of characters and staff with relationships, voice actors, role credits, and birthday filters.
  name: Character & Staff Database
- description: Catalog of anime studios with associated media production credits.
  name: Studio Directory
- description: MediaList / MediaListCollection queries and mutations let apps read and write a user's anime/manga lists, custom lists, follows, favourites, likes, and activity feed.
  name: User Lists & Social Graph
- description: Read and write social activity (text/message/list), reviews, recommendations, forum threads, and thread comments.
  name: Activity, Reviews, Recommendations, Threads
- description: Per-user notification stream with type filtering and unread-count reset.
  name: Notifications
- description: AiringSchedule queries for upcoming episode airings; MediaTrend queries for time-series popularity and score trends.
  name: Airing Schedule & Trends
- description: Aggregate site statistics across users, anime, and manga.
  name: Site Statistics
- description: AniChartUser settings and highlights for the AniChart seasonal anime chart.
  name: AniChart Integration
- description: All list-returning queries are wrapped in a Page object with pageInfo (currentPage, lastPage, total, hasNextPage) for cursor-less pagination.
  name: Pagination via Page Type
- description: Markdown query converts AniList-flavored markdown to HTML (auth required).
  name: Server-side Markdown Rendering
finops:
- has_sources: true
  method: derived
  name: AniList Finops
  primary_unit: ''
  service_category: ''
  slug: anilist-finops
  template: true
graphqls:
- description: The AniList GraphQL API v2 is the primary public developer interface for AniList.co. It exposes anime, manga, character, staff, studio, user, activity, review, recommendation, thread, comment, notific
  name: AniList GraphQL API
  slug: anilist-graphql
image: https://anilist.co/img/icons/icon.svg
integrations:
- description: Media entries carry an `idMal` field cross-referencing MyAnimeList's canonical ID.
  name: MyAnimeList
- description: ExternalLinkSourceCollection exposes streaming, reading, social, and information sites linked from media entries (Crunchyroll, Funimation, Netflix, Hulu, VIZ, Comixology, Wikipedia, official sites, etc.).
  name: External Link Sources
- description: AniChart.net seasonal anime chart is powered by the same API; AniChartUser settings are mutable through the API.
  name: AniChart
- description: Official AniList Discord server provides API status and community support; the AniList org publishes a Discord search bot.
  name: Discord
- description: AniList exposes its schema through Apollo Studio's hosted sandbox explorer for interactive query authoring.
  name: Apollo Studio
json_schemas:
- name: AiringSchedule
  property_count: 6
  slug: anilist-airingschedule
- name: Character
  property_count: 15
  slug: anilist-character
- name: CharacterImage
  property_count: 2
  slug: anilist-characterimage
- name: CharacterName
  property_count: 8
  slug: anilist-charactername
- name: FuzzyDate
  property_count: 3
  slug: anilist-fuzzydate
- name: GraphQLRequest
  property_count: 3
  slug: anilist-graph-qlrequest
- name: GraphQLResponse
  property_count: 3
  slug: anilist-graph-qlresponse
- name: GraphQLError
  property_count: 4
  slug: anilist-graphqlerror
- name: GraphQLRequest
  property_count: 3
  slug: anilist-graphqlrequest
- name: GraphQLResponse
  property_count: 3
  slug: anilist-graphqlresponse
- name: Media
  property_count: 55
  slug: anilist-media
- name: MediaCoverImage
  property_count: 4
  slug: anilist-mediacoverimage
- name: MediaList
  property_count: 20
  slug: anilist-medialist
- name: MediaListCollection
  property_count: 5
  slug: anilist-medialistcollection
- name: MediaTag
  property_count: 9
  slug: anilist-mediatag
- name: MediaTitle
  property_count: 4
  slug: anilist-mediatitle
- name: PageInfo
  property_count: 5
  slug: anilist-pageinfo
- name: Recommendation
  property_count: 6
  slug: anilist-recommendation
- name: Review
  property_count: 16
  slug: anilist-review
- name: Staff
  property_count: 27
  slug: anilist-staff
- name: StaffImage
  property_count: 2
  slug: anilist-staffimage
- name: StaffName
  property_count: 7
  slug: anilist-staffname
- name: Studio
  property_count: 7
  slug: anilist-studio
- name: Thread
  property_count: 22
  slug: anilist-thread
- name: ThreadComment
  property_count: 14
  slug: anilist-threadcomment
- name: TokenRequest
  property_count: 5
  slug: anilist-token-request
- name: TokenResponse
  property_count: 4
  slug: anilist-token-response
- name: TokenRequest
  property_count: 5
  slug: anilist-tokenrequest
- name: TokenResponse
  property_count: 4
  slug: anilist-tokenresponse
- name: User
  property_count: 23
  slug: anilist-user
- name: UserAvatar
  property_count: 2
  slug: anilist-useravatar
- name: UserOptions
  property_count: 10
  slug: anilist-useroptions
json_structures:
- name: AniList Airingschedule Structure
  property_count: 6
  slug: anilist-airingschedule-structure
- name: AniList Character Structure
  property_count: 15
  slug: anilist-character-structure
- name: AniList Characterimage Structure
  property_count: 2
  slug: anilist-characterimage-structure
- name: AniList Charactername Structure
  property_count: 8
  slug: anilist-charactername-structure
- name: AniList Fuzzydate Structure
  property_count: 3
  slug: anilist-fuzzydate-structure
- name: AniList Graphqlerror Structure
  property_count: 4
  slug: anilist-graphqlerror-structure
- name: AniList Graphqlrequest Structure
  property_count: 3
  slug: anilist-graphqlrequest-structure
- name: AniList Graphqlresponse Structure
  property_count: 3
  slug: anilist-graphqlresponse-structure
- name: AniList Media Structure
  property_count: 55
  slug: anilist-media-structure
- name: AniList Mediacoverimage Structure
  property_count: 4
  slug: anilist-mediacoverimage-structure
- name: AniList Medialist Structure
  property_count: 20
  slug: anilist-medialist-structure
- name: AniList Medialistcollection Structure
  property_count: 5
  slug: anilist-medialistcollection-structure
- name: AniList Mediatag Structure
  property_count: 9
  slug: anilist-mediatag-structure
- name: AniList Mediatitle Structure
  property_count: 4
  slug: anilist-mediatitle-structure
- name: AniList Pageinfo Structure
  property_count: 5
  slug: anilist-pageinfo-structure
- name: AniList Recommendation Structure
  property_count: 6
  slug: anilist-recommendation-structure
- name: AniList Review Structure
  property_count: 16
  slug: anilist-review-structure
- name: AniList Staff Structure
  property_count: 27
  slug: anilist-staff-structure
- name: AniList Staffimage Structure
  property_count: 2
  slug: anilist-staffimage-structure
- name: AniList Staffname Structure
  property_count: 7
  slug: anilist-staffname-structure
- name: AniList Studio Structure
  property_count: 7
  slug: anilist-studio-structure
- name: AniList Thread Structure
  property_count: 22
  slug: anilist-thread-structure
- name: AniList Threadcomment Structure
  property_count: 14
  slug: anilist-threadcomment-structure
- name: AniList Tokenrequest Structure
  property_count: 5
  slug: anilist-tokenrequest-structure
- name: AniList Tokenresponse Structure
  property_count: 4
  slug: anilist-tokenresponse-structure
- name: AniList User Structure
  property_count: 23
  slug: anilist-user-structure
- name: AniList Useravatar Structure
  property_count: 2
  slug: anilist-useravatar-structure
- name: AniList Useroptions Structure
  property_count: 10
  slug: anilist-useroptions-structure
jsonld:
- class_count: 25
  name: Anilist Context
  property_count: 99
  slug: anilist-context
layout: provider
modified: '2026-10-06'
name: AniList
nav: Providers
network: true
overview: 'AniList is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including O Auth2 API, Graph QL API, and 1 more. Tagged areas include Anime, Manga, Entertainment, Media, and Social.


  The AniList catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AniList''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, signup flow, developer console, and 41 more developer resources.'
plans:
- name: AniList Plans Pricing
  plan_count: 2
  slug: anilist-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AniList — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: anilist-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: AniList API Rules
  rule_count: 49
  severity_counts:
    error: 18
    hint: 0
    info: 9
    warn: 22
  slug: anilist-rules
scopes:
- name: AniList Scopes
  scope_count: 0
  slug: anilist-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.59
  coverage:
    artifact_dirs: 44
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 36.1
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anilist/anilist-2026-06-20T172003.png
security:
- kind: authentication
  name: AniList Authentication
  slug: anilist-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: AniList Domain Security
  slug: anilist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: anilist-oauth2-authorization-flow
  slug: anilist-oauth2-authorization-flow
  url: https://artifacts.apis.io/anilist/skills/anilist-oauth2-authorization-flow.md
slug: anilist
solutions:
- description: Free use, subject to terms (no data hoarding, no backup/storage abuse, no competing tracker without sustained AniList sync).
  name: Non-commercial / Hobby
- description: Free for commercial applications generating less than $150 in monthly revenue, no permission required.
  name: Commercial under $150/mo
- description: Requires a commercial license arranged via contact@anilist.co.
  name: Commercial over $150/mo
tags:
- Anime
- Manga
- Entertainment
- Media
- Social
- Database
- GraphQL
- OAuth
- Public APIs
- Authentication
use_cases:
- description: Browse and search the catalog by season, format, genre, tag, popularity, score, source, country of origin, and free-text query.
  name: Anime/Manga Discovery Apps
- description: Authenticated apps can read and write a user's watching/reading/completed/paused/dropped/planning lists, custom lists, scores, and progress.
  name: Personal Tracker & List Sync
- description: Discord, Telegram, and web bots that surface upcoming episode airings, season schedules, and per-user notifications.
  name: Airing Calendar / Notification Bots
- description: Alternative frontends that render activity feeds, reviews, recommendations, and forum threads.
  name: Social & Community Frontends
- description: Build recommendation systems using user list data, scoring, genres, tags, and the built-in Recommendation graph.
  name: Recommendation Engines
- description: Trend dashboards, AniChart-style seasonal charts, and statistics visualizations built on MediaTrend and SiteStatistics queries.
  name: Data Visualization & Analytics
- description: Generate strongly typed clients in TypeScript, Rust, Kotlin, Swift, Dart, and others against the public schema for editor-completion and compile-time safety.
  name: GraphQL Codegen / Typed Clients
website: https://anilist.co/
---
