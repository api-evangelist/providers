---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: TVmaze Agentic Access
  operation_count: 72
  slug: tvmaze-agentic-access
  summary_line: 72 operations · 24 acting
api_count: 2
apis:
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The auth API from TVmaze — 3 operation(s) for auth.
  name: TVmaze Auth API
  slug: tvmaze-auth-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 2
  description: Individual episode details including guest cast and crew.
  name: TVmaze Episodes API
  slug: tvmaze-episodes-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed networks API from TVmaze — 2 operation(s) for followed networks.
  name: TVmaze followed networks API
  slug: tvmaze-followed-networks-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed people API from TVmaze — 2 operation(s) for followed people.
  name: TVmaze followed people API
  slug: tvmaze-followed-people-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed shows API from TVmaze — 2 operation(s) for followed shows.
  name: TVmaze followed shows API
  slug: tvmaze-followed-shows-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed webchannels API from TVmaze — 2 operation(s) for followed webchannels.
  name: TVmaze followed webchannels API
  slug: tvmaze-followed-webchannels-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The marked episodes API from TVmaze — 2 operation(s) for marked episodes.
  name: TVmaze marked episodes API
  slug: tvmaze-marked-episodes-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 1
  description: Person profiles, cast credits, and crew credits.
  name: TVmaze People API
  slug: tvmaze-people-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 0
  description: Daily and rolling TV and web/streaming schedules.
  name: TVmaze Schedule API
  slug: tvmaze-schedule-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The scrobbling API from TVmaze — 4 operation(s) for scrobbling.
  name: TVmaze Scrobbling API
  slug: tvmaze-scrobbling-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: Free-text search and lookup endpoints for shows and people.
  name: TVmaze Search API
  slug: tvmaze-search-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 1
  description: Season-level metadata and episode listings.
  name: TVmaze Seasons API
  slug: tvmaze-seasons-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 3
  description: Show metadata, episodes, seasons, cast, crew, images, and aliases.
  name: TVmaze Shows API
  slug: tvmaze-shows-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The tagged shows API from TVmaze — 4 operation(s) for tagged shows.
  name: TVmaze tagged shows API
  slug: tvmaze-tagged-shows-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 0
  description: Bulk timestamps useful for incremental sync of shows and people.
  name: TVmaze Updates API
  slug: tvmaze-updates-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The voted episodes API from TVmaze — 2 operation(s) for voted episodes.
  name: TVmaze voted episodes API
  slug: tvmaze-voted-episodes-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The voted shows API from TVmaze — 2 operation(s) for voted shows.
  name: TVmaze voted shows API
  slug: tvmaze-voted-shows-api
artifact_total: 170
collections:
- collection_type: postman
  name: TVmaze Premium User auth API
  slug: postman-tvmaze-auth-api
- collection_type: postman
  name: TVmaze Premium User auth Episodes API
  slug: postman-tvmaze-episodes-api
- collection_type: postman
  name: TVmaze Premium User auth followed networks API
  slug: postman-tvmaze-followed-networks-api
- collection_type: postman
  name: TVmaze Premium User auth followed people API
  slug: postman-tvmaze-followed-people-api
- collection_type: postman
  name: TVmaze Premium User auth followed shows API
  slug: postman-tvmaze-followed-shows-api
- collection_type: postman
  name: TVmaze Premium User auth followed webchannels API
  slug: postman-tvmaze-followed-webchannels-api
- collection_type: postman
  name: TVmaze Premium User auth marked episodes API
  slug: postman-tvmaze-marked-episodes-api
- collection_type: postman
  name: TVmaze Premium User auth People API
  slug: postman-tvmaze-people-api
- collection_type: postman
  name: TVmaze Premium User auth Schedule API
  slug: postman-tvmaze-schedule-api
- collection_type: postman
  name: TVmaze Premium User auth scrobbling API
  slug: postman-tvmaze-scrobbling-api
- collection_type: postman
  name: TVmaze Premium User auth Search API
  slug: postman-tvmaze-search-api
- collection_type: postman
  name: TVmaze Premium User auth Seasons API
  slug: postman-tvmaze-seasons-api
- collection_type: postman
  name: TVmaze Premium User auth Shows API
  slug: postman-tvmaze-shows-api
- collection_type: postman
  name: TVmaze Premium User auth tagged shows API
  slug: postman-tvmaze-tagged-shows-api
- collection_type: postman
  name: TVmaze Premium User auth Updates API
  slug: postman-tvmaze-updates-api
- collection_type: postman
  name: TVmaze Premium User auth voted episodes API
  slug: postman-tvmaze-voted-episodes-api
- collection_type: postman
  name: TVmaze Premium User auth voted shows API
  slug: postman-tvmaze-voted-shows-api
- collection_type: open
  name: TVmaze Premium User auth API
  slug: open-tvmaze-auth-api
- collection_type: open
  name: TVmaze Premium User auth Episodes API
  slug: open-tvmaze-episodes-api
- collection_type: open
  name: TVmaze Premium User auth followed networks API
  slug: open-tvmaze-followed-networks-api
- collection_type: open
  name: TVmaze Premium User auth followed people API
  slug: open-tvmaze-followed-people-api
- collection_type: open
  name: TVmaze Premium User auth followed shows API
  slug: open-tvmaze-followed-shows-api
- collection_type: open
  name: TVmaze Premium User auth followed webchannels API
  slug: open-tvmaze-followed-webchannels-api
- collection_type: open
  name: TVmaze Premium User auth marked episodes API
  slug: open-tvmaze-marked-episodes-api
- collection_type: open
  name: TVmaze Premium User auth People API
  slug: open-tvmaze-people-api
- collection_type: open
  name: TVmaze Premium User API
  slug: open-tvmaze-premium
- collection_type: open
  name: TVmaze Public API
  slug: open-tvmaze-public
- collection_type: open
  name: TVmaze Premium User auth Schedule API
  slug: open-tvmaze-schedule-api
- collection_type: open
  name: TVmaze Premium User auth scrobbling API
  slug: open-tvmaze-scrobbling-api
- collection_type: open
  name: TVmaze Premium User auth Search API
  slug: open-tvmaze-search-api
- collection_type: open
  name: TVmaze Premium User auth Seasons API
  slug: open-tvmaze-seasons-api
- collection_type: open
  name: TVmaze Premium User auth Shows API
  slug: open-tvmaze-shows-api
- collection_type: open
  name: TVmaze Premium User auth tagged shows API
  slug: open-tvmaze-tagged-shows-api
- collection_type: open
  name: TVmaze Premium User auth Updates API
  slug: open-tvmaze-updates-api
- collection_type: open
  name: TVmaze Premium User auth voted episodes API
  slug: open-tvmaze-voted-episodes-api
- collection_type: open
  name: TVmaze Premium User auth voted shows API
  slug: open-tvmaze-voted-shows-api
common:
- group: design
  href: https://artifacts.apis.io/tvmaze/rules/tvmaze-rules.yml
  title: ''
  type: Spectral
  url: rules/tvmaze-rules.yml
- group: design
  href: https://artifacts.apis.io/tvmaze/rules/tvmaze-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tvmaze-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/tvmaze/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tvmaze/data-model/tvmaze-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tvmaze-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tvmaze/changelog/tvmaze-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tvmaze-changelog.yml
- group: design
  href: https://artifacts.apis.io/tvmaze/errors/tvmaze-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tvmaze-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tvmaze/conformance/tvmaze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tvmaze-conformance.yml
- group: other
  href: https://artifacts.apis.io/tvmaze/hosts/tvmaze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tvmaze-hosts.yml
- group: build
  href: https://artifacts.apis.io/tvmaze/integrations/tvmaze-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tvmaze-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/tvmaze/packages/tvmaze-packages.yml
  title: ''
  type: Packages
  url: packages/tvmaze-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tvmaze.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tvmaze.com/articles
- group: company
  title: ''
  type: BlogRSS
  url: https://api.tvmaze.com/feed/articles
- group: other
  href: https://artifacts.apis.io/tvmaze/capabilities/tvmaze-capability-edges.yml
  title: TVmaze Business Capability Map
  type: CapabilityMap
  url: capabilities/tvmaze-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tvmaze/overview
- group: agent
  href: https://artifacts.apis.io/tvmaze/agentic-access/tvmaze-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tvmaze-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tvmaze/security/tvmaze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvmaze-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tvmaze/authentication/tvmaze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tvmaze-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tvmaze.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.tvmaze.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://static.tvmaze.com/apidoc/
- group: start
  title: ''
  type: Signup
  url: https://www.tvmaze.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.tvmaze.com/account/login
- group: start
  title: ''
  type: Console
  url: https://www.tvmaze.com/dashboard
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tvmaze.com/premium
- group: commercial
  href: https://artifacts.apis.io/tvmaze/plans/tvmaze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tvmaze-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tvmaze/rate-limits/tvmaze-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tvmaze-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tvmaze/finops/tvmaze-finops.yml
  title: ''
  type: FinOps
  url: finops/tvmaze-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://www.tvmaze.com/request/create
- group: operate
  title: ''
  type: FAQ
  url: https://www.tvmaze.com/faqs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tvmaze.com/threads/4/api-changelog
- group: company
  title: ''
  type: Blog
  url: https://www.tvmaze.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tvmaze.com/site/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tvmaze.com/site/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://www.tvmaze.com/site/copyright
- group: commercial
  title: ''
  type: DataPrivacy
  url: https://www.tvmaze.com/faqs/9/data-policies
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tvmaze
- group: build
  title: Python TVmaze SDK (community, maintained by the TVmaze GitHub org)
  type: SDKs
  url: https://github.com/tvmaze/tvmaze
- group: design
  href: https://artifacts.apis.io/tvmaze/rules/tvmaze-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tvmaze-rules.yml
- group: design
  href: https://artifacts.apis.io/tvmaze/vocabulary/tvmaze-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tvmaze-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tvmaze/json-ld/tvmaze-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tvmaze-context.jsonld
- group: build
  title: ''
  type: Tools
  url: ''
- group: commercial
  href: https://artifacts.apis.io/tvmaze/terms/tvmaze-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tvmaze-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tvmaze/privacy/tvmaze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tvmaze-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tvmaze/eligibility/tvmaze-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tvmaze-eligibility.yml
created: '2026-05-28'
description: TVmaze is a community-driven TV show database that publishes a free RESTful API for TV show, episode, season, cast, crew, and broadcast/streaming schedule data. The public API is anonymous, CORS-enabled, and licensed under CC BY-SA 4.0. A paid Premium subscription unlocks a separate user-scoped API for managing follows, votes, marks, tags, and scrobbling.
examples:
- key_count: 14
  name: Public Get Episode Example
  slug: public-get-episode-example
- key_count: 10
  name: Public Get Person Example
  slug: public-get-person-example
- key_count: 12
  name: Public Get Season Example
  slug: public-get-season-example
- key_count: 23
  name: Public Get Show Example
  slug: public-get-show-example
- key_count: 5
  name: Public Get Show Updates Example
  slug: public-get-show-updates-example
- key_count: 4
  name: TVmaze Public Castcredit Example
  slug: tvmaze-public-castcredit-example
- key_count: 3
  name: TVmaze Public Country Example
  slug: tvmaze-public-country-example
- key_count: 14
  name: TVmaze Public Episode Example
  slug: tvmaze-public-episode-example
- key_count: 3
  name: TVmaze Public Externals Example
  slug: tvmaze-public-externals-example
- key_count: 2
  name: TVmaze Public Image Example
  slug: tvmaze-public-image-example
- key_count: 4
  name: TVmaze Public Network Example
  slug: tvmaze-public-network-example
- key_count: 10
  name: TVmaze Public Person Example
  slug: tvmaze-public-person-example
- key_count: 1
  name: TVmaze Public Rating Example
  slug: tvmaze-public-rating-example
- key_count: 2
  name: TVmaze Public Schedule Example
  slug: tvmaze-public-schedule-example
- key_count: 12
  name: TVmaze Public Season Example
  slug: tvmaze-public-season-example
- key_count: 23
  name: TVmaze Public Show Example
  slug: tvmaze-public-show-example
features:
- description: No API key required for read access to shows, episodes, schedules, cast, crew, people.
  name: Free Public API
- description: HTTP-Basic authenticated user-scoped API for follows, marks, votes, tags, and scrobbling.
  name: Premium User API
- description: /v1/auth/start + /v1/auth/poll flow lets third-party apps obtain a user's API key without prompting for the password.
  name: Device Auth Pairing
- description: Resolve a show by TVRage, TheTVDB, or IMDb identifier.
  name: External ID Lookup
- description: Use ?embed= to fold cast, episodes, seasons, nextepisode, or previousepisode into a single show response.
  name: Embedded Related Resources
- description: /updates/shows and /updates/people return timestamp maps for efficient catch-up jobs.
  name: Incremental Sync
- description: /schedule and /schedule/web accept an ISO country code and date to produce localized listings.
  name: Country-Aware Schedules
- description: /schedule/full returns every known future episode for bulk ingestion (cached 24h).
  name: Full Future Schedule
- description: Submit batches of viewing events through /v1/scrobble/episodes — available to free users too.
  name: Bulk Scrobbling
- description: Data is freely usable with attribution to tvmaze.com.
  name: CC BY-SA Licensed Data
finops:
- has_sources: false
  method: generated
  name: TVmaze Finops
  primary_unit: ''
  service_category: ''
  slug: tvmaze-finops
  template: true
image: https://static.tvmaze.com/images/api/tvm_api.png
integrations:
- description: Many Trakt-style workflows mirror TVmaze IDs and metadata.
  name: Trakt.tv
- description: Media-center plugins read TVmaze metadata for show artwork, episode info, and airdates.
  name: Plex / Kodi / Emby
- description: Stremio addons (e.g. tvmaze-addon) surface TVmaze schedules in the catalog UI.
  name: Stremio
- description: Several PVR ecosystems consume TVmaze as a fallback metadata provider.
  name: Sonarr / Radarr family
- description: Community MCP servers (mcp-tvmaze, tvmaze-mcp-server, 3cat-tvmaze-mcp) expose TVmaze as agent tools.
  name: Model Context Protocol (MCP)
- description: Apify hosts a TVmaze scraper actor with its own OpenAPI definition.
  name: Apify TVmaze Scraper
json_schemas:
- name: BulkResponse
  property_count: 0
  slug: tvmaze-premium-bulkresponse
- name: Episode
  property_count: 0
  slug: tvmaze-premium-episode
- name: EpisodeVote
  property_count: 3
  slug: tvmaze-premium-episodevote
- name: MarkedEpisode
  property_count: 4
  slug: tvmaze-premium-markedepisode
- name: MarkType
  property_count: 0
  slug: tvmaze-premium-marktype
- name: Network
  property_count: 0
  slug: tvmaze-premium-network
- name: NetworkFollow
  property_count: 2
  slug: tvmaze-premium-networkfollow
- name: Person
  property_count: 0
  slug: tvmaze-premium-person
- name: PersonFollow
  property_count: 2
  slug: tvmaze-premium-personfollow
- name: Show
  property_count: 0
  slug: tvmaze-premium-show
- name: ShowFollow
  property_count: 2
  slug: tvmaze-premium-showfollow
- name: ShowVote
  property_count: 3
  slug: tvmaze-premium-showvote
- name: Tag
  property_count: 2
  slug: tvmaze-premium-tag
- name: TagInstance
  property_count: 2
  slug: tvmaze-premium-taginstance
- name: Webchannel
  property_count: 0
  slug: tvmaze-premium-webchannel
- name: WebchannelFollow
  property_count: 2
  slug: tvmaze-premium-webchannelfollow
- name: Aka
  property_count: 2
  slug: tvmaze-public-aka
- name: CastCredit
  property_count: 4
  slug: tvmaze-public-castcredit
- name: Character
  property_count: 5
  slug: tvmaze-public-character
- name: Country
  property_count: 3
  slug: tvmaze-public-country
- name: CrewCredit
  property_count: 2
  slug: tvmaze-public-crewcredit
- name: Episode
  property_count: 14
  slug: tvmaze-public-episode
- name: Externals
  property_count: 3
  slug: tvmaze-public-externals
- name: Image
  property_count: 2
  slug: tvmaze-public-image
- name: Links
  property_count: 0
  slug: tvmaze-public-links
- name: Network
  property_count: 4
  slug: tvmaze-public-network
- name: Person
  property_count: 10
  slug: tvmaze-public-person
- name: Rating
  property_count: 1
  slug: tvmaze-public-rating
- name: Schedule
  property_count: 2
  slug: tvmaze-public-schedule
- name: Season
  property_count: 12
  slug: tvmaze-public-season
- name: Show
  property_count: 23
  slug: tvmaze-public-show
- name: WebChannel
  property_count: 4
  slug: tvmaze-public-webchannel
json_structures:
- name: TVmaze Premium Bulkresponse Structure
  property_count: 0
  slug: tvmaze-premium-bulkresponse-structure
- name: TVmaze Premium Episode Structure
  property_count: 0
  slug: tvmaze-premium-episode-structure
- name: TVmaze Premium Episodevote Structure
  property_count: 0
  slug: tvmaze-premium-episodevote-structure
- name: TVmaze Premium Markedepisode Structure
  property_count: 0
  slug: tvmaze-premium-markedepisode-structure
- name: TVmaze Premium Marktype Structure
  property_count: 0
  slug: tvmaze-premium-marktype-structure
- name: TVmaze Premium Network Structure
  property_count: 0
  slug: tvmaze-premium-network-structure
- name: TVmaze Premium Networkfollow Structure
  property_count: 0
  slug: tvmaze-premium-networkfollow-structure
- name: TVmaze Premium Person Structure
  property_count: 0
  slug: tvmaze-premium-person-structure
- name: TVmaze Premium Personfollow Structure
  property_count: 0
  slug: tvmaze-premium-personfollow-structure
- name: TVmaze Premium Show Structure
  property_count: 0
  slug: tvmaze-premium-show-structure
- name: TVmaze Premium Showfollow Structure
  property_count: 0
  slug: tvmaze-premium-showfollow-structure
- name: TVmaze Premium Showvote Structure
  property_count: 0
  slug: tvmaze-premium-showvote-structure
- name: TVmaze Premium Tag Structure
  property_count: 0
  slug: tvmaze-premium-tag-structure
- name: TVmaze Premium Taginstance Structure
  property_count: 0
  slug: tvmaze-premium-taginstance-structure
- name: TVmaze Premium Webchannel Structure
  property_count: 0
  slug: tvmaze-premium-webchannel-structure
- name: TVmaze Premium Webchannelfollow Structure
  property_count: 0
  slug: tvmaze-premium-webchannelfollow-structure
- name: TVmaze Public Aka Structure
  property_count: 0
  slug: tvmaze-public-aka-structure
- name: TVmaze Public Castcredit Structure
  property_count: 0
  slug: tvmaze-public-castcredit-structure
- name: TVmaze Public Character Structure
  property_count: 0
  slug: tvmaze-public-character-structure
- name: TVmaze Public Country Structure
  property_count: 0
  slug: tvmaze-public-country-structure
- name: TVmaze Public Crewcredit Structure
  property_count: 0
  slug: tvmaze-public-crewcredit-structure
- name: TVmaze Public Episode Structure
  property_count: 0
  slug: tvmaze-public-episode-structure
- name: TVmaze Public Externals Structure
  property_count: 0
  slug: tvmaze-public-externals-structure
- name: TVmaze Public Image Structure
  property_count: 0
  slug: tvmaze-public-image-structure
- name: TVmaze Public Links Structure
  property_count: 0
  slug: tvmaze-public-links-structure
- name: TVmaze Public Network Structure
  property_count: 0
  slug: tvmaze-public-network-structure
- name: TVmaze Public Person Structure
  property_count: 0
  slug: tvmaze-public-person-structure
- name: TVmaze Public Rating Structure
  property_count: 0
  slug: tvmaze-public-rating-structure
- name: TVmaze Public Schedule Structure
  property_count: 0
  slug: tvmaze-public-schedule-structure
- name: TVmaze Public Season Structure
  property_count: 0
  slug: tvmaze-public-season-structure
- name: TVmaze Public Show Structure
  property_count: 0
  slug: tvmaze-public-show-structure
- name: TVmaze Public Webchannel Structure
  property_count: 0
  slug: tvmaze-public-webchannel-structure
jsonld:
- class_count: 44
  name: Tvmaze Context
  property_count: 13
  slug: tvmaze-context
layout: provider
modified: '2026-10-06'
name: TVmaze
nav: Providers
network: true
overview: 'TVmaze publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Auth API, Episodes API, followed networks API, and 14 more. Tagged areas include Video, Television, Streaming, Schedule, and Metadata.


  The TVmaze catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TVmaze''s developer surface includes changelog, engineering blog, authentication, documentation, API reference, signup flow, developer console, and 37 more developer resources.'
plans:
- name: TVmaze Plans Pricing
  plan_count: 5
  slug: tvmaze-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: TVmaze Rate Limits
  slug: tvmaze-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: TVmaze — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: tvmaze-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: TVmaze API Rules
  rule_count: 14
  severity_counts:
    error: 4
    hint: 0
    info: 3
    warn: 7
  slug: tvmaze-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.96
  coverage:
    artifact_dirs: 40
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 74.4
    developer_ergonomics: 51.7
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.8
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tvmaze/tvmaze-2026-06-20T195842.png
security:
- kind: authentication
  name: TVmaze Authentication
  slug: tvmaze-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TVmaze Domain Security
  slug: tvmaze-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: tvmaze-scrobble-mark-watched
  slug: tvmaze-scrobble-mark-watched
slug: tvmaze
solutions:
- description: Anonymous public API for hobby projects, dashboards, and personal calendars.
  name: Free Personal Use
- description: Entry-tier subscription unlocking the user API and tracking features.
  name: Premium Bronze
- description: Adds custom iCal and RSS calendar feeds.
  name: Premium Silver
- description: Tops the tier with influence over feature development.
  name: Premium Gold
- description: Custom commercial licensing for high-volume or redistributive use beyond CC BY-SA personal use.
  name: Enterprise / Commercial
tags:
- Video
- Television
- Streaming
- Schedule
- Metadata
- Entertainment
- Public APIs
use_cases:
- description: Build a personal TV calendar driven by /schedule and Premium /v1/user/follows/shows.
  name: TV Calendar Apps
- description: Power show search and recommendation flows with /search/shows and ?embed= calls.
  name: Streaming Discovery
- description: Sync show, episode, and image metadata into Plex, Kodi, Emby, Jellyfin, or Stremio plugins.
  name: Media Center Integrations
- description: Use /v1/scrobble/episodes to record viewing history from media players.
  name: Trakt-Style Scrobblers
- description: Front the public API through MCP servers (e.g. mcp-tvmaze) to give LLM agents structured TV knowledge.
  name: AI Agents and Chatbots
- description: Bulk-ingest /shows, /people, and /schedule/full pages for analytics and ML training.
  name: Data Science / Research
website: https://www.tvmaze.com
---
