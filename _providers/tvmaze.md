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
  phrasing_intents:
  - id: postAuthPoll
    intent: Poll for a user's auth confirmation
    question: How do I get the user's API key after they confirm the auth request?
  - id: postAuthStart
    intent: Start a user authentication request
    question: How do I get an API key for a user without their password?
  - id: getAuthValidate
    intent: Check whether my credentials are valid
    question: Are my basic auth credentials valid for the TVmaze API?
  phrasing_ops: 3
  slug: tvmaze-auth-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 2
  description: Individual episode details including guest cast and crew.
  name: TVmaze Episodes API
  phrasing_intents:
  - id: getEpisode
    intent: Get a single episode
    question: What are the details of one episode of a TV show?
  - id: getEpisodeGuestCast
    intent: Get the guest cast of an episode
    question: Who are the guest actors on a particular episode?
  - id: getEpisodeGuestCrew
    intent: Get the guest crew of an episode
    question: Which guest crew members worked on a specific episode?
  phrasing_ops: 3
  slug: tvmaze-episodes-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed networks API from TVmaze — 2 operation(s) for followed networks.
  name: TVmaze followed networks API
  phrasing_intents:
  - id: getUserFollowsNetworks
    intent: List followed TV networks
    question: Which TV networks am I currently following?
  - id: deleteUserFollowsNetworksByNetworkId
    intent: Unfollow a TV network
    question: How do I stop following a TV network?
  - id: getUserFollowsNetworksByNetworkId
    intent: Check whether I follow a network
    question: Am I following a particular TV network?
  - id: putUserFollowsNetworksByNetworkId
    intent: Follow a TV network
    question: How do I start following a TV network?
  phrasing_ops: 4
  slug: tvmaze-followed-networks-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed people API from TVmaze — 2 operation(s) for followed people.
  name: TVmaze followed people API
  phrasing_intents:
  - id: getUserFollowsPeople
    intent: List people I follow
    question: Which TV people am I currently following?
  - id: deleteUserFollowsPeopleByPersonId
    intent: Unfollow a person
    question: How do I stop following a TV personality?
  - id: getUserFollowsPeopleByPersonId
    intent: Check whether I follow a person
    question: Am I following a particular actor or celebrity?
  - id: putUserFollowsPeopleByPersonId
    intent: Follow a person
    question: How do I start following a celebrity on TVmaze?
  phrasing_ops: 4
  slug: tvmaze-followed-people-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed shows API from TVmaze — 2 operation(s) for followed shows.
  name: TVmaze followed shows API
  phrasing_intents:
  - id: getUserFollowsShows
    intent: List shows I follow
    question: Which TV shows am I currently following?
  - id: deleteUserFollowsShowsByShowId
    intent: Unfollow a show
    question: How do I stop following a show?
  - id: getUserFollowsShowsByShowId
    intent: Check whether I follow a show
    question: Am I following a particular show?
  - id: putUserFollowsShowsByShowId
    intent: Follow a show
    question: How do I start following a TV show?
  phrasing_ops: 4
  slug: tvmaze-followed-shows-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The followed webchannels API from TVmaze — 2 operation(s) for followed webchannels.
  name: TVmaze followed webchannels API
  phrasing_intents:
  - id: getUserFollowsWebchannels
    intent: List web channels I follow
    question: Which TV streaming services am I currently following?
  - id: deleteUserFollowsWebchannelsByWebchannelId
    intent: Unfollow a web channel
    question: How do I stop following a streaming service?
  - id: getUserFollowsWebchannelsByWebchannelId
    intent: Check whether I follow a web channel
    question: Is a particular streaming service on my follow list?
  - id: putUserFollowsWebchannelsByWebchannelId
    intent: Follow a web channel
    question: How do I start following a streaming service?
  phrasing_ops: 4
  slug: tvmaze-followed-webchannels-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The marked episodes API from TVmaze — 2 operation(s) for marked episodes.
  name: TVmaze marked episodes API
  phrasing_intents:
  - id: getUserEpisodes
    intent: List my marked episodes
    question: Which episodes have I marked as watched?
  - id: deleteUserEpisodesByEpisodeId
    intent: Unmark an episode
    question: How do I unmark an episode I marked by mistake?
  - id: getUserEpisodesByEpisodeId
    intent: Check whether an episode is marked
    question: Have I already marked this episode?
  - id: putUserEpisodesByEpisodeId
    intent: Mark an episode
    question: How do I mark an episode as watched?
  phrasing_ops: 4
  slug: tvmaze-marked-episodes-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 1
  description: Person profiles, cast credits, and crew credits.
  name: TVmaze People API
  phrasing_intents:
  - id: listPeople
    intent: List people in the TVmaze database
    question: Who are the people in the TVmaze database?
  - id: getPerson
    intent: Get a person's profile
    question: What is the profile of a person on TVmaze?
  - id: getPersonCastCredits
    intent: List a person's cast credits
    question: Which shows has a person acted in?
  - id: getPersonCrewCredits
    intent: List a person's crew credits
    question: Which shows has a person worked on behind the scenes?
  - id: getPersonGuestCastCredits
    intent: List a person's guest cast credits
    question: Which episodes did a person guest-star in?
  phrasing_ops: 5
  slug: tvmaze-people-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 0
  description: Daily and rolling TV and web/streaming schedules.
  name: TVmaze Schedule API
  phrasing_intents:
  - id: getSchedule
    intent: Get the TV schedule for a country
    question: What shows air in the US today?
  - id: getWebSchedule
    intent: Get the streaming schedule for a country
    question: Which shows are streaming online in the US today?
  - id: getFullSchedule
    intent: Get all future scheduled episodes
    question: What episodes are scheduled to air in the future?
  phrasing_ops: 3
  slug: tvmaze-schedule-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The scrobbling API from TVmaze — 4 operation(s) for scrobbling.
  name: TVmaze Scrobbling API
  phrasing_intents:
  - id: postScrobbleEpisodes
    intent: Mark episodes as watched by ID
    question: How do I note that I've watched specific episodes?
  - id: putScrobbleEpisodesByEpisodeId
    intent: Mark one episode as watched, acquired or skipped
    question: How do I mark a single episode as watched by its ID?
  - id: postScrobbleShows
    intent: Mark episodes of a show as watched by attributes
    question: How do I mark every episode of a show as watched by its attributes?
  - id: getScrobbleShowsByShowId
    intent: List watched and acquired episodes for a show
    question: Which episodes of a show have I watched or acquired?
  phrasing_ops: 4
  slug: tvmaze-scrobbling-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: Free-text search and lookup endpoints for shows and people.
  name: TVmaze Search API
  phrasing_intents:
  - id: searchShows
    intent: Search TV shows by keyword
    question: How do I find TV shows about a particular topic?
  - id: singleSearchShows
    intent: Find the best match for a show
    question: Which single show best matches a search term?
  - id: lookupShows
    intent: Look up a show by external ID
    question: How do I find a show using its IMDb ID?
  - id: searchPeople
    intent: Search TV cast and crew people
    question: How do I find an actor or crew member by name?
  phrasing_ops: 4
  slug: tvmaze-search-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 1
  description: Season-level metadata and episode listings.
  name: TVmaze Seasons API
  phrasing_intents:
  - id: getSeason
    intent: Get a TV season
    question: What are the details of a particular TV season?
  - id: getSeasonEpisodes
    intent: List the episodes of a season
    question: Which episodes belong to a given season?
  phrasing_ops: 2
  slug: tvmaze-seasons-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 3
  description: Show metadata, episodes, seasons, cast, crew, images, and aliases.
  name: TVmaze Shows API
  phrasing_intents:
  - id: listShows
    intent: List TV shows
    question: Which TV shows are on TVmaze?
  - id: getShow
    intent: Get a TV show
    question: What are the details of a TV show?
  - id: getShowEpisodes
    intent: List a show's episodes
    question: What episodes has a TV show had?
  - id: getShowEpisodeByNumber
    intent: Get an episode by season and episode number
    question: Which episode aired in a given season and episode number?
  - id: getShowEpisodesByDate
    intent: Get episodes that aired on a date
    question: Which episodes aired on a specific date?
  - id: getShowSeasons
    intent: List a show's seasons
    question: What seasons does a TV show have?
  - id: getShowCast
    intent: Get a show's main cast
    question: Who are the main actors in a TV show?
  - id: getShowCrew
    intent: Get a show's crew
    question: Who worked on a TV show behind the scenes?
  phrasing_ops: 11
  slug: tvmaze-shows-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The tagged shows API from TVmaze — 4 operation(s) for tagged shows.
  name: TVmaze tagged shows API
  phrasing_intents:
  - id: getUserTags
    intent: List my user tags
    question: What tags have I created on TVmaze?
  - id: postUserTags
    intent: Create a user tag
    question: How do I create a new tag for my shows?
  - id: deleteUserTagsByTagId
    intent: Delete a user tag
    question: How do I delete a tag I no longer use?
  - id: patchUserTagsByTagId
    intent: Rename or update a user tag
    question: Can I rename a tag I already created?
  - id: getUserTagsByTagIdShows
    intent: List shows under a tag
    question: Which shows are in a particular tag?
  - id: deleteUserTagsByTagIdShowsByShowId
    intent: Untag a show
    question: How do I remove a tag from a show?
  - id: putUserTagsByTagIdShowsByShowId
    intent: Tag a show with a tag
    question: How do I tag a show so I can find it later?
  phrasing_ops: 7
  slug: tvmaze-tagged-shows-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  conformant_ops: 0
  description: Bulk timestamps useful for incremental sync of shows and people.
  name: TVmaze Updates API
  phrasing_intents:
  - id: getShowUpdates
    intent: Get show IDs updated since a timestamp
    question: Which TV shows have been updated since a given time?
  - id: getPersonUpdates
    intent: Get people IDs updated since a timestamp
    question: Which cast and crew people have been updated since a timestamp?
  phrasing_ops: 2
  slug: tvmaze-updates-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The voted episodes API from TVmaze — 2 operation(s) for voted episodes.
  name: TVmaze voted episodes API
  phrasing_intents:
  - id: getUserVotesEpisodes
    intent: List episodes I've voted for
    question: Which episodes have I voted on?
  - id: deleteUserVotesEpisodesByEpisodeId
    intent: Remove my vote for an episode
    question: Can I take back a vote I cast on an episode?
  - id: getUserVotesEpisodesByEpisodeId
    intent: Check whether I voted on an episode
    question: Have I voted for a particular episode?
  - id: putUserVotesEpisodesByEpisodeId
    intent: Vote for an episode
    question: How do I vote for an episode?
  phrasing_ops: 4
  slug: tvmaze-voted-episodes-api
- baseURL: https://api.tvmaze.com
  baseurl_source: declared
  description: The voted shows API from TVmaze — 2 operation(s) for voted shows.
  name: TVmaze voted shows API
  phrasing_intents:
  - id: getUserVotesShows
    intent: List shows I've voted for
    question: Which TV shows have I voted for on TVmaze?
  - id: deleteUserVotesShowsByShowId
    intent: Remove a show vote
    question: How do I take back a vote I cast for a show?
  - id: getUserVotesShowsByShowId
    intent: Check whether I voted for a show
    question: Have I voted for a particular show?
  - id: putUserVotesShowsByShowId
    intent: Vote for a show
    question: How do I vote for a show on TVmaze?
  phrasing_ops: 4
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
    artifact_dirs: 41
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 74.4
    developer_ergonomics: 51.7
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 55.0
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
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/tvmaze/skills/tvmaze-scrobble-mark-watched.md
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
