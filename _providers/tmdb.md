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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: The Movie Database (TMDB) Agentic Access
  operation_count: 152
  slug: tmdb-agentic-access
  summary_line: 152 operations · 16 acting
api_count: 21
apis:
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Account API from The Movie Database — 11 operation(s) for account.
  name: The Movie Database Account API
  phrasing_intents:
  - id: account-details
    intent: Get public details of a TMDB account
    question: What public details are stored for a TMDB account?
  - id: account-add-favorite
    intent: Mark a movie or TV show as a favorite
    question: How do I favorite a movie or TV show on my account?
  - id: account-add-to-watchlist
    intent: Add a movie or TV show to my watchlist
    question: How do I add a movie to my watchlist?
  - id: account-get-favorites
    intent: List my favorite movies
    question: Which movies have I marked as favorites?
  - id: account-favorite-tv
    intent: List my favorite TV shows
    question: Which TV shows have I favorited?
  - id: account-lists
    intent: List my custom lists
    question: What custom lists have I created?
  - id: account-rated-movies
    intent: List my rated movies
    question: Which movies have I rated?
  - id: account-rated-tv
    intent: List my rated TV shows
    question: Which TV shows have I rated?
  phrasing_ops: 11
  slug: tmdb-account-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Authentication API from The Movie Database — 7 operation(s) for authentication.
  name: The Movie Database Authentication API
  phrasing_intents:
  - id: authentication-validate-key
    intent: Check that an API key is valid
    question: Is my API key still valid?
  - id: authentication-create-guest-session
    intent: Create a guest session
    question: Can I make API calls without logging in as a user?
  - id: authentication-create-request-token
    intent: Create a request token for login
    question: How do I get a request token to log in a user?
  - id: authentication-create-session
    intent: Create a session from a request token
    question: How do I turn a request token into a session?
  - id: authentication-create-session-from-v4-token
    intent: Create a session from a v4 token
    question: Can I create a session from a v4 token?
  - id: authentication-create-session-from-login
    intent: Create a session by logging in with username and password
    question: How do I log a user in and get a session in one step?
  - id: authentication-delete-session
    intent: Delete a session
    question: How do I end a session?
  phrasing_ops: 7
  slug: tmdb-authentication-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Certification API from The Movie Database — 2 operation(s) for certification.
  name: The Movie Database Certification API
  phrasing_intents:
  - id: certification-movie-list
    intent: List movie ratings certifications
    question: What movie ratings certifications does TMDB support?
  - id: certifications-tv-list
    intent: List TV ratings certifications
    question: What TV ratings certifications does TMDB support?
  phrasing_ops: 2
  slug: tmdb-certification-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Collection API from The Movie Database — 3 operation(s) for collection.
  name: The Movie Database Collection API
  phrasing_intents:
  - id: collection-details
    intent: Get a movie collection
    question: What movies are in a particular collection?
  - id: collection-images
    intent: Get images for a movie collection
    question: Can I see the artwork for a movie collection?
  - id: collection-translations
    intent: Get translations for a movie collection
    question: Can I get a movie collection's translations?
  phrasing_ops: 3
  slug: tmdb-collection-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Company API from The Movie Database — 3 operation(s) for company.
  name: The Movie Database Company API
  phrasing_intents:
  - id: company-details
    intent: Get a company's details
    question: What is the name and country of a production company?
  - id: company-alternative-names
    intent: Get a company's alternative names
    question: What other names has a studio been known by?
  - id: company-images
    intent: Get a company's logos
    question: Where can I get a production company's logo?
  phrasing_ops: 3
  slug: tmdb-company-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Configuration API from The Movie Database — 6 operation(s) for configuration.
  name: The Movie Database Configuration API
  phrasing_intents:
  - id: configuration-details
    intent: Get the API configuration
    question: What image sizes and base URLs does the API return?
  - id: configuration-countries
    intent: List countries used in TMDB
    question: Which ISO 3166-1 country codes does TMDB use?
  - id: configuration-jobs
    intent: List jobs and departments
    question: What job titles and departments are used on TMDB?
  - id: configuration-languages
    intent: List languages used in TMDB
    question: Which ISO 639-1 language codes does TMDB support?
  - id: configuration-primary-translations
    intent: List officially supported translations
    question: Which translations are officially supported on TMDB?
  - id: configuration-timezones
    intent: List timezones used in TMDB
    question: Which timezones does TMDB use?
  phrasing_ops: 6
  slug: tmdb-configuration-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Credit API from The Movie Database — 1 operation(s) for credit.
  name: The Movie Database Credit API
  phrasing_intents:
  - id: credit-details
    intent: Get a movie or TV credit
    question: What are the details of a movie or TV credit?
  phrasing_ops: 1
  slug: tmdb-credit-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Discover API from The Movie Database — 2 operation(s) for discover.
  name: The Movie Database Discover API
  phrasing_intents:
  - id: discover-movie
    intent: Find movies by genre, year and rating
    question: Which movies were released in a given year and rated above a certain average?
  - id: discover-tv
    intent: Find TV shows by genre, year and rating
    question: Which TV shows aired in a given year and have a rating above a certain average?
  phrasing_ops: 2
  slug: tmdb-discover-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Find API from The Movie Database — 1 operation(s) for find.
  name: The Movie Database Find API
  phrasing_intents:
  - id: find-by-id
    intent: Find a movie or person by an external ID
    question: How do I look up a movie on TMDB using an IMDb ID?
  phrasing_ops: 1
  slug: tmdb-find-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Genre API from The Movie Database — 2 operation(s) for genre.
  name: The Movie Database Genre API
  phrasing_intents:
  - id: genre-movie-list
    intent: List movie genres
    question: What are the official movie genres on TMDB?
  - id: genre-tv-list
    intent: List TV show genres
    question: What are the official TV genres on TMDB?
  phrasing_ops: 2
  slug: tmdb-genre-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Guest Session API from The Movie Database — 3 operation(s) for guest session.
  name: The Movie Database Guest Session API
  phrasing_intents:
  - id: guest-session-rated-movies
    intent: List movies a guest session rated
    question: Which movies has a guest session rated?
  - id: guest-session-rated-tv
    intent: List TV shows a guest session rated
    question: Which TV shows has a guest session rated?
  - id: guest-session-rated-tv-episodes
    intent: List TV episodes a guest session rated
    question: Which TV episodes has a guest session rated?
  phrasing_ops: 3
  slug: tmdb-guest-session-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Keyword API from The Movie Database — 2 operation(s) for keyword.
  name: The Movie Database Keyword API
  phrasing_intents:
  - id: keyword-details
    intent: Get a keyword's details
    question: What does a particular keyword mean in the TMDB database?
  - id: keyword-movies
    intent: List movies tagged with a keyword
    question: Which movies are tagged with a given keyword?
  phrasing_ops: 2
  slug: tmdb-keyword-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The List API from The Movie Database — 6 operation(s) for list.
  name: The Movie Database List API
  phrasing_intents:
  - id: list-add-movie
    intent: Add a movie to a list
    question: How do I add a movie to a list I own?
  - id: list-check-item-status
    intent: Check whether a movie is in a list
    question: Has a particular movie already been added to my list?
  - id: list-clear
    intent: Clear all items from a list
    question: How do I empty a list of all its movies?
  - id: list-create
    intent: Create a list
    question: How do I create a new list of movies?
  - id: list-delete
    intent: Delete a list
    question: How do I delete a list I no longer need?
  - id: list-details
    intent: Get a list's details
    question: What movies are in a list and who created it?
  - id: list-remove-movie
    intent: Remove a movie from a list
    question: How do I take a movie off a list?
  phrasing_ops: 7
  slug: tmdb-list-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Movie API from The Movie Database — 23 operation(s) for movie.
  name: The Movie Database Movie API
  phrasing_intents:
  - id: changes-movie-list
    intent: List movie IDs changed in the last 24 hours
    question: Which movie IDs changed in the last 24 hours?
  - id: movie-now-playing-list
    intent: List movies currently in theatres
    question: What's playing in theatres right now?
  - id: movie-popular-list
    intent: List the most popular movies
    question: Which movies are most popular right now?
  - id: movie-top-rated-list
    intent: List the highest-rated movies
    question: What are the highest-rated movies?
  - id: movie-upcoming-list
    intent: List movies coming out soon
    question: Which movies are coming out soon?
  - id: movie-details
    intent: Get a movie's details
    question: How do I get the top-level details of a movie?
  - id: movie-account-states
    intent: Check a movie's rating and watchlist status
    question: Has my account rated a particular movie?
  - id: movie-alternative-titles
    intent: Get a movie's alternative titles
    question: What are the alternative titles of a movie in a given country?
  phrasing_ops: 24
  slug: tmdb-movie-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Network API from The Movie Database — 3 operation(s) for network.
  name: The Movie Database Network API
  phrasing_intents:
  - id: network-details
    intent: Get a TV network's details
    question: What is the name and country of a TV network?
  - id: details-copy
    intent: List a network's alternative names
    question: What other names has a TV network been known by?
  - id: alternative-names-copy
    intent: Get a network's logos
    question: Where can I download a TV network's logo?
  phrasing_ops: 3
  slug: tmdb-network-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Person API from The Movie Database — 12 operation(s) for person.
  name: The Movie Database Person API
  phrasing_intents:
  - id: changes-people-list
    intent: List people who changed recently
    question: Which people were added or changed in a date range?
  - id: person-popular-list
    intent: List popular people
    question: Who are the most popular people right now?
  - id: person-details
    intent: Get a person's profile
    question: What is the profile of a celebrity?
  - id: person-changes
    intent: List recent changes to a person
    question: What has changed about a celebrity recently?
  - id: person-combined-credits
    intent: Get a person's movie and TV credits
    question: What movies and TV shows has a celebrity worked on?
  - id: person-external-ids
    intent: Get a person's external IDs
    question: What other IDs does a celebrity have in other databases?
  - id: person-images
    intent: Get a person's profile images
    question: Where can I get a celebrity's profile pictures?
  - id: person-latest-id
    intent: Get the newest created person
    question: Who is the most recently added person?
  phrasing_ops: 12
  slug: tmdb-person-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Review API from The Movie Database — 1 operation(s) for review.
  name: The Movie Database Review API
  phrasing_intents:
  - id: review-details
    intent: Get a movie or TV review
    question: What does a particular movie or TV review say?
  phrasing_ops: 1
  slug: tmdb-review-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Search API from The Movie Database — 7 operation(s) for search.
  name: The Movie Database Search API
  phrasing_intents:
  - id: search-collection
    intent: Search movie collections
    question: How do I find a movie collection by name?
  - id: search-company
    intent: Search companies
    question: Which companies have a name like Airbus?
  - id: search-keyword
    intent: Search keywords by name
    question: How do I find a keyword like action or comedy by its name?
  - id: search-movie
    intent: Search movies by title
    question: How do I find a movie by its original or translated title?
  - id: search-multi
    intent: Search movies, TV shows and people
    question: How do I find a movie, TV show and person in one search?
  - id: search-person
    intent: Search people by name
    question: How do I find an actor or director by name?
  - id: search-tv
    intent: Search TV shows by title
    question: How do I find a TV show by its original or known-as name?
  phrasing_ops: 7
  slug: tmdb-search-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Trending API from The Movie Database — 4 operation(s) for trending.
  name: The Movie Database Trending API
  phrasing_intents:
  - id: trending-all
    intent: Get trending movies, TV and people
    question: What is trending across movies, TV and people right now?
  - id: trending-movies
    intent: Get trending movies
    question: Which movies are trending this week?
  - id: trending-people
    intent: Get trending people
    question: Who are the trending celebrities right now?
  - id: trending-tv
    intent: Get trending TV shows
    question: Which TV shows are trending this week?
  phrasing_ops: 4
  slug: tmdb-trending-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Tv API from The Movie Database — 46 operation(s) for tv.
  name: The Movie Database Tv API
  phrasing_intents:
  - id: changes-tv-list
    intent: List TV series changes over a date range
    question: Which TV shows changed in a given date range?
  - id: tv-series-airing-today-list
    intent: List TV shows airing today
    question: What TV shows are airing today?
  - id: tv-series-on-the-air-list
    intent: List TV shows airing in the next 7 days
    question: Which TV shows air in the next week?
  - id: tv-series-popular-list
    intent: List popular TV shows
    question: What TV shows are most popular right now?
  - id: tv-series-top-rated-list
    intent: List top-rated TV shows
    question: Which TV shows have the highest ratings?
  - id: tv-series-details
    intent: Get details of a TV show
    question: What are the details of a particular TV show?
  - id: tv-series-account-states
    intent: Check my rating, watchlist and favourite status for a show
    question: Is a TV show on my watchlist or favourite list?
  - id: tv-series-aggregate-credits
    intent: Get the cast and crew aggregate for a TV show
    question: Who are the main cast and crew of a TV series?
  phrasing_ops: 48
  slug: tmdb-tv-api
- baseURL: https://api.themoviedb.org
  baseurl_source: declared
  description: The Watch API from The Movie Database — 3 operation(s) for watch.
  name: The Movie Database Watch API
  phrasing_intents:
  - id: watch-providers-available-regions
    intent: List regions with streaming provider data
    question: Which countries have streaming provider data?
  - id: watch-providers-movie-list
    intent: List streaming providers for movies
    question: Which streaming services carry a particular movie in a region?
  - id: watch-provider-tv-list
    intent: List streaming providers for TV shows
    question: Which streaming services carry a particular TV show in a region?
  phrasing_ops: 3
  slug: tmdb-watch-api
artifact_total: 482
common:
- group: agent
  href: https://artifacts.apis.io/tmdb/agentic-access/tmdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tmdb-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tmdb/rules/tmdb-rules.yml
  title: ''
  type: Spectral
  url: rules/tmdb-rules.yml
- group: design
  href: https://artifacts.apis.io/tmdb/rules/tmdb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tmdb-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/tmdb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tmdb/authentication/tmdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tmdb-authentication.yml
- group: design
  href: https://artifacts.apis.io/tmdb/errors/tmdb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tmdb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tmdb/conformance/tmdb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tmdb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tmdb/llms/tmdb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tmdb-llms.txt
- group: agent
  href: https://artifacts.apis.io/tmdb/well-known/tmdb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tmdb-well-known.yml
- group: other
  href: https://artifacts.apis.io/tmdb/hosts/tmdb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tmdb-hosts.yml
- group: build
  href: https://artifacts.apis.io/tmdb/integrations/tmdb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tmdb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tmdb/vendors/tmdb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tmdb-vendors.yml
- group: build
  href: https://artifacts.apis.io/tmdb/packages/tmdb-packages.yml
  title: ''
  type: Packages
  url: packages/tmdb-packages.yml
- group: other
  href: https://artifacts.apis.io/tmdb/capabilities/tmdb-capability-edges.yml
  title: The Movie Database Business Capability Map
  type: CapabilityMap
  url: capabilities/tmdb-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/tmdb/security/tmdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tmdb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.themoviedb.org
- group: docs
  title: ''
  type: Documentation
  url: https://developer.themoviedb.org/
- group: other
  title: ''
  type: APIOverview
  url: https://developer.themoviedb.org/docs/getting-started
- group: start
  title: ''
  type: Signup
  url: https://www.themoviedb.org/signup
- group: auth
  title: ''
  type: GetAPIKey
  url: https://www.themoviedb.org/settings/api
- group: auth
  title: ''
  type: Authentication
  url: https://developer.themoviedb.org/docs/authentication-application
- group: docs
  title: ''
  type: RateLimitingDocs
  url: https://developer.themoviedb.org/docs/rate-limiting
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.themoviedb.org/api-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.themoviedb.org/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.themoviedb.org/talk
- group: operate
  title: ''
  type: StatusPage
  url: https://status.themoviedb.org
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.themoviedb.org/llms.txt
- group: other
  title: ''
  type: Wrappers
  url: https://developer.themoviedb.org/docs/wrappers-and-libraries
- group: build
  title: tmdbsimple (Python)
  type: SDKs
  url: https://github.com/celiao/tmdbsimple
- group: build
  title: tmdbsimple (PyPI)
  type: SDKs
  url: https://pypi.org/project/tmdbsimple/
- group: build
  title: moviedb-promise (JavaScript)
  type: SDKs
  url: https://github.com/grantholle/moviedb-promise
- group: build
  title: moviedb-promise (npm)
  type: SDKs
  url: https://www.npmjs.com/package/moviedb-promise
- group: build
  title: tmdb (TypeScript)
  type: SDKs
  url: https://github.com/leandrowkz/tmdb
- group: build
  title: tmdb-ts (TypeScript)
  type: SDKs
  url: https://github.com/blakejoy/tmdb-ts
- group: build
  title: TMDbLib (.NET)
  type: SDKs
  url: https://github.com/LordMike/TMDbLib
- group: build
  title: golang-tmdb (Go)
  type: SDKs
  url: https://github.com/cyruzin/golang-tmdb
- group: build
  title: go-tmdb (Go)
  type: SDKs
  url: https://github.com/ryanbradynd05/go-tmdb
- group: build
  title: TMDb (Swift)
  type: SDKs
  url: https://github.com/adamayoung/TMDb
- group: build
  title: php-tmdb-api (PHP)
  type: SDKs
  url: https://github.com/wtfzdotnet/php-tmdb-api
- group: build
  title: themoviedb (Ruby)
  type: SDKs
  url: https://github.com/ahmetabdi/themoviedb
- group: build
  title: themoviedbapi (Java)
  type: SDKs
  url: https://github.com/c-eg/themoviedbapi
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/leonardogilrodriguez/mcp-tmdb
- group: commercial
  href: https://artifacts.apis.io/tmdb/plans/tmdb-plans-pricing.yml
  title: Plans & Pricing
  type: Plans
  url: plans/tmdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tmdb/rate-limits/tmdb-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/tmdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tmdb/finops/tmdb-finops.yml
  title: FinOps
  type: FinOps
  url: finops/tmdb-finops.yml
- group: design
  href: https://artifacts.apis.io/tmdb/rules/tmdb-rules.yml
  title: Spectral Rules
  type: SpectralRules
  url: rules/tmdb-rules.yml
- group: design
  href: https://artifacts.apis.io/tmdb/vocabulary/tmdb-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/tmdb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tmdb/json-ld/tmdb-context.jsonld
  title: JSON-LD Context
  type: JSONLD
  url: json-ld/tmdb-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/tmdb/terms/tmdb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tmdb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tmdb/privacy/tmdb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tmdb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tmdb/eligibility/tmdb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tmdb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tmdb/ai-preferences/tmdb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tmdb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tmdb/data-license/tmdb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tmdb-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: All attempted OpenAPI endpoints (e.g., https://developer.themoviedb.org/openapi.json, https://api.themoviedb.org/3/openapi.json) returned 404 or were blocked, and the documentation provides only markdown guides without a spec.
  evidence:
  - status: 404
    url: https://developer.themoviedb.org/openapi.json
  - status: error
    url: https://api.themoviedb.org/3/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: The Movie Database (TMDB) is a community-built movie, TV, and people metadata catalog with a free REST API used by streaming apps, recommendation engines, second-screen experiences, fan sites, and AI/ML workflows. The TMDB API v3 exposes ~150 endpoints across movies, TV series, seasons, episodes, people, credits, images, collections, companies, networks, keywords, genres, reviews, lists, certifications, trending, discover/search, watch providers, account/lists, authentication, and configuration. A v4 surface adds OAuth-style user authentication and richer list management. Non-commercial use is free; commercial use requires a separate written agreement with TMDB.
examples:
- key_count: 2
  name: The Movie Database (TMDB) Api Account Add Favorite Response Example
  slug: tmdb-api-account-add-favorite-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Account Add To Watchlist Response Example
  slug: tmdb-api-account-add-to-watchlist-response-example
- key_count: 7
  name: The Movie Database (TMDB) Api Account Details Response Example
  slug: tmdb-api-account-details-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Favorite Tv Response Example
  slug: tmdb-api-account-favorite-tv-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Get Favorites Response Example
  slug: tmdb-api-account-get-favorites-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Lists Response Example
  slug: tmdb-api-account-lists-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Rated Movies Response Example
  slug: tmdb-api-account-rated-movies-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Rated Tv Episodes Response Example
  slug: tmdb-api-account-rated-tv-episodes-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Rated Tv Response Example
  slug: tmdb-api-account-rated-tv-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Watchlist Movies Response Example
  slug: tmdb-api-account-watchlist-movies-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Account Watchlist Tv Response Example
  slug: tmdb-api-account-watchlist-tv-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Alternative Names Copy Response Example
  slug: tmdb-api-alternative-names-copy-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Authentication Create Guest Session Response Example
  slug: tmdb-api-authentication-create-guest-session-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Authentication Create Request Token Response Example
  slug: tmdb-api-authentication-create-request-token-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Authentication Create Session From Login Response Example
  slug: tmdb-api-authentication-create-session-from-login-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Authentication Create Session From V4Token Response Example
  slug: tmdb-api-authentication-create-session-from-v4token-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Authentication Create Session Response Example
  slug: tmdb-api-authentication-create-session-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Authentication Delete Session Response Example
  slug: tmdb-api-authentication-delete-session-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Authentication Validate Key Response Example
  slug: tmdb-api-authentication-validate-key-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Authentication Validate Key401Response Example
  slug: tmdb-api-authentication-validate-key401response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Certification Movie List Response Example
  slug: tmdb-api-certification-movie-list-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Certifications Tv List Response Example
  slug: tmdb-api-certifications-tv-list-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Changes Movie List Response Example
  slug: tmdb-api-changes-movie-list-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Changes People List Response Example
  slug: tmdb-api-changes-people-list-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Changes Tv List Response Example
  slug: tmdb-api-changes-tv-list-response-example
- key_count: 8
  name: The Movie Database (TMDB) Api Collection Details Response Example
  slug: tmdb-api-collection-details-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Collection Images Response Example
  slug: tmdb-api-collection-images-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Collection Translations Response Example
  slug: tmdb-api-collection-translations-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Company Alternative Names Response Example
  slug: tmdb-api-company-alternative-names-response-example
- key_count: 8
  name: The Movie Database (TMDB) Api Company Details Response Example
  slug: tmdb-api-company-details-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Company Images Response Example
  slug: tmdb-api-company-images-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Configuration Details Response Example
  slug: tmdb-api-configuration-details-response-example
- key_count: 7
  name: The Movie Database (TMDB) Api Credit Details Response Example
  slug: tmdb-api-credit-details-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Details Copy Response Example
  slug: tmdb-api-details-copy-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Discover Movie Response Example
  slug: tmdb-api-discover-movie-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Discover Tv Response Example
  slug: tmdb-api-discover-tv-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Error Response Example
  slug: tmdb-api-error-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Find By Id Response Example
  slug: tmdb-api-find-by-id-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Genre Movie List Response Example
  slug: tmdb-api-genre-movie-list-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Genre Tv List Response Example
  slug: tmdb-api-genre-tv-list-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Guest Session Rated Movies Response Example
  slug: tmdb-api-guest-session-rated-movies-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Guest Session Rated Tv Episodes Response Example
  slug: tmdb-api-guest-session-rated-tv-episodes-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Guest Session Rated Tv Response Example
  slug: tmdb-api-guest-session-rated-tv-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Keyword Details Response Example
  slug: tmdb-api-keyword-details-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Keyword Movies Response Example
  slug: tmdb-api-keyword-movies-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api List Add Movie Response Example
  slug: tmdb-api-list-add-movie-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api List Check Item Status Response Example
  slug: tmdb-api-list-check-item-status-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api List Clear Response Example
  slug: tmdb-api-list-clear-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api List Create Response Example
  slug: tmdb-api-list-create-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api List Delete Response Example
  slug: tmdb-api-list-delete-response-example
- key_count: 9
  name: The Movie Database (TMDB) Api List Details Response Example
  slug: tmdb-api-list-details-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api List Remove Movie Response Example
  slug: tmdb-api-list-remove-movie-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Lists Copy Response Example
  slug: tmdb-api-lists-copy-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Movie Account States Response Example
  slug: tmdb-api-movie-account-states-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Add Rating Response Example
  slug: tmdb-api-movie-add-rating-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Alternative Titles Response Example
  slug: tmdb-api-movie-alternative-titles-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Movie Changes Response Example
  slug: tmdb-api-movie-changes-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Movie Credits Response Example
  slug: tmdb-api-movie-credits-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Delete Rating Response Example
  slug: tmdb-api-movie-delete-rating-response-example
- key_count: 26
  name: The Movie Database (TMDB) Api Movie Details Response Example
  slug: tmdb-api-movie-details-response-example
- key_count: 6
  name: The Movie Database (TMDB) Api Movie External Ids Response Example
  slug: tmdb-api-movie-external-ids-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Movie Images Response Example
  slug: tmdb-api-movie-images-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Keywords Response Example
  slug: tmdb-api-movie-keywords-response-example
- key_count: 25
  name: The Movie Database (TMDB) Api Movie Latest Id Response Example
  slug: tmdb-api-movie-latest-id-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Movie Lists Response Example
  slug: tmdb-api-movie-lists-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Movie Now Playing List Response Example
  slug: tmdb-api-movie-now-playing-list-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Movie Popular List Response Example
  slug: tmdb-api-movie-popular-list-response-example
- key_count: 0
  name: The Movie Database (TMDB) Api Movie Recommendations Response Example
  slug: tmdb-api-movie-recommendations-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Release Dates Response Example
  slug: tmdb-api-movie-release-dates-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Movie Reviews Response Example
  slug: tmdb-api-movie-reviews-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Movie Similar Response Example
  slug: tmdb-api-movie-similar-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Movie Top Rated List Response Example
  slug: tmdb-api-movie-top-rated-list-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Translations Response Example
  slug: tmdb-api-movie-translations-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Movie Upcoming List Response Example
  slug: tmdb-api-movie-upcoming-list-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Videos Response Example
  slug: tmdb-api-movie-videos-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Movie Watch Providers Response Example
  slug: tmdb-api-movie-watch-providers-response-example
- key_count: 6
  name: The Movie Database (TMDB) Api Network Details Response Example
  slug: tmdb-api-network-details-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Person Changes Response Example
  slug: tmdb-api-person-changes-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Person Combined Credits Response Example
  slug: tmdb-api-person-combined-credits-response-example
- key_count: 14
  name: The Movie Database (TMDB) Api Person Details Response Example
  slug: tmdb-api-person-details-response-example
- key_count: 11
  name: The Movie Database (TMDB) Api Person External Ids Response Example
  slug: tmdb-api-person-external-ids-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Person Images Response Example
  slug: tmdb-api-person-images-response-example
- key_count: 14
  name: The Movie Database (TMDB) Api Person Latest Id Response Example
  slug: tmdb-api-person-latest-id-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Person Movie Credits Response Example
  slug: tmdb-api-person-movie-credits-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Person Popular List Response Example
  slug: tmdb-api-person-popular-list-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Person Tagged Images Response Example
  slug: tmdb-api-person-tagged-images-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Person Tv Credits Response Example
  slug: tmdb-api-person-tv-credits-response-example
- key_count: 11
  name: The Movie Database (TMDB) Api Review Details Response Example
  slug: tmdb-api-review-details-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Search Collection Response Example
  slug: tmdb-api-search-collection-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Search Company Response Example
  slug: tmdb-api-search-company-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Search Keyword Response Example
  slug: tmdb-api-search-keyword-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Search Movie Response Example
  slug: tmdb-api-search-movie-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Search Multi Response Example
  slug: tmdb-api-search-multi-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Search Person Response Example
  slug: tmdb-api-search-person-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Search Tv Response Example
  slug: tmdb-api-search-tv-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Translations Response Example
  slug: tmdb-api-translations-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Trending All Response Example
  slug: tmdb-api-trending-all-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Trending Movies Response Example
  slug: tmdb-api-trending-movies-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Trending People Response Example
  slug: tmdb-api-trending-people-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Trending Tv Response Example
  slug: tmdb-api-trending-tv-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Episode Account States Response Example
  slug: tmdb-api-tv-episode-account-states-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Episode Add Rating Response Example
  slug: tmdb-api-tv-episode-add-rating-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Tv Episode Changes By Id Response Example
  slug: tmdb-api-tv-episode-changes-by-id-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Episode Credits Response Example
  slug: tmdb-api-tv-episode-credits-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Episode Delete Rating Response Example
  slug: tmdb-api-tv-episode-delete-rating-response-example
- key_count: 13
  name: The Movie Database (TMDB) Api Tv Episode Details Response Example
  slug: tmdb-api-tv-episode-details-response-example
- key_count: 7
  name: The Movie Database (TMDB) Api Tv Episode External Ids Response Example
  slug: tmdb-api-tv-episode-external-ids-response-example
- key_count: 8
  name: The Movie Database (TMDB) Api Tv Episode Group Details Response Example
  slug: tmdb-api-tv-episode-group-details-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Episode Images Response Example
  slug: tmdb-api-tv-episode-images-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Episode Translations Response Example
  slug: tmdb-api-tv-episode-translations-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Episode Videos Response Example
  slug: tmdb-api-tv-episode-videos-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Season Account States Response Example
  slug: tmdb-api-tv-season-account-states-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Tv Season Aggregate Credits Response Example
  slug: tmdb-api-tv-season-aggregate-credits-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Tv Season Changes By Id Response Example
  slug: tmdb-api-tv-season-changes-by-id-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Tv Season Credits Response Example
  slug: tmdb-api-tv-season-credits-response-example
- key_count: 10
  name: The Movie Database (TMDB) Api Tv Season Details Response Example
  slug: tmdb-api-tv-season-details-response-example
- key_count: 6
  name: The Movie Database (TMDB) Api Tv Season External Ids Response Example
  slug: tmdb-api-tv-season-external-ids-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Season Images Response Example
  slug: tmdb-api-tv-season-images-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Season Translations Response Example
  slug: tmdb-api-tv-season-translations-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Season Videos Response Example
  slug: tmdb-api-tv-season-videos-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Season Watch Providers Response Example
  slug: tmdb-api-tv-season-watch-providers-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series Account States Response Example
  slug: tmdb-api-tv-series-account-states-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Add Rating Response Example
  slug: tmdb-api-tv-series-add-rating-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Tv Series Aggregate Credits Response Example
  slug: tmdb-api-tv-series-aggregate-credits-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series Airing Today List Response Example
  slug: tmdb-api-tv-series-airing-today-list-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Alternative Titles Response Example
  slug: tmdb-api-tv-series-alternative-titles-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Tv Series Changes Response Example
  slug: tmdb-api-tv-series-changes-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Content Ratings Response Example
  slug: tmdb-api-tv-series-content-ratings-response-example
- key_count: 3
  name: The Movie Database (TMDB) Api Tv Series Credits Response Example
  slug: tmdb-api-tv-series-credits-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Delete Rating Response Example
  slug: tmdb-api-tv-series-delete-rating-response-example
- key_count: 32
  name: The Movie Database (TMDB) Api Tv Series Details Response Example
  slug: tmdb-api-tv-series-details-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Episode Groups Response Example
  slug: tmdb-api-tv-series-episode-groups-response-example
- key_count: 10
  name: The Movie Database (TMDB) Api Tv Series External Ids Response Example
  slug: tmdb-api-tv-series-external-ids-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series Images Response Example
  slug: tmdb-api-tv-series-images-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Keywords Response Example
  slug: tmdb-api-tv-series-keywords-response-example
- key_count: 32
  name: The Movie Database (TMDB) Api Tv Series Latest Id Response Example
  slug: tmdb-api-tv-series-latest-id-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series On The Air List Response Example
  slug: tmdb-api-tv-series-on-the-air-list-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series Popular List Response Example
  slug: tmdb-api-tv-series-popular-list-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series Recommendations Response Example
  slug: tmdb-api-tv-series-recommendations-response-example
- key_count: 5
  name: The Movie Database (TMDB) Api Tv Series Reviews Response Example
  slug: tmdb-api-tv-series-reviews-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Screened Theatrically Response Example
  slug: tmdb-api-tv-series-screened-theatrically-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series Similar Response Example
  slug: tmdb-api-tv-series-similar-response-example
- key_count: 4
  name: The Movie Database (TMDB) Api Tv Series Top Rated List Response Example
  slug: tmdb-api-tv-series-top-rated-list-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Translations Response Example
  slug: tmdb-api-tv-series-translations-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Videos Response Example
  slug: tmdb-api-tv-series-videos-response-example
- key_count: 2
  name: The Movie Database (TMDB) Api Tv Series Watch Providers Response Example
  slug: tmdb-api-tv-series-watch-providers-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Watch Provider Tv List Response Example
  slug: tmdb-api-watch-provider-tv-list-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Watch Providers Available Regions Response Example
  slug: tmdb-api-watch-providers-available-regions-response-example
- key_count: 1
  name: The Movie Database (TMDB) Api Watch Providers Movie List Response Example
  slug: tmdb-api-watch-providers-movie-list-response-example
finops:
- has_sources: true
  method: generated
  name: The Movie Database (TMDB) Finops
  primary_unit: ''
  service_category: Media + Entertainment Catalog
  slug: tmdb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tmdb.png
json_schemas:
- name: AccountAddFavoriteResponse
  property_count: 2
  slug: tmdb-api-account-add-favorite-response
- name: AccountAddToWatchlistResponse
  property_count: 2
  slug: tmdb-api-account-add-to-watchlist-response
- name: AccountDetailsResponse
  property_count: 7
  slug: tmdb-api-account-details-response
- name: AccountFavoriteTvResponse
  property_count: 4
  slug: tmdb-api-account-favorite-tv-response
- name: AccountGetFavoritesResponse
  property_count: 4
  slug: tmdb-api-account-get-favorites-response
- name: AccountListsResponse
  property_count: 4
  slug: tmdb-api-account-lists-response
- name: AccountRatedMoviesResponse
  property_count: 4
  slug: tmdb-api-account-rated-movies-response
- name: AccountRatedTvEpisodesResponse
  property_count: 4
  slug: tmdb-api-account-rated-tv-episodes-response
- name: AccountRatedTvResponse
  property_count: 4
  slug: tmdb-api-account-rated-tv-response
- name: AccountWatchlistMoviesResponse
  property_count: 4
  slug: tmdb-api-account-watchlist-movies-response
- name: AccountWatchlistTvResponse
  property_count: 4
  slug: tmdb-api-account-watchlist-tv-response
- name: AlternativeNamesCopyResponse
  property_count: 2
  slug: tmdb-api-alternative-names-copy-response
- name: AuthenticationCreateGuestSessionResponse
  property_count: 3
  slug: tmdb-api-authentication-create-guest-session-response
- name: AuthenticationCreateRequestTokenResponse
  property_count: 3
  slug: tmdb-api-authentication-create-request-token-response
- name: AuthenticationCreateSessionFromLoginResponse
  property_count: 3
  slug: tmdb-api-authentication-create-session-from-login-response
- name: AuthenticationCreateSessionFromV4TokenResponse
  property_count: 2
  slug: tmdb-api-authentication-create-session-from-v4token-response
- name: AuthenticationCreateSessionResponse
  property_count: 2
  slug: tmdb-api-authentication-create-session-response
- name: AuthenticationDeleteSessionResponse
  property_count: 1
  slug: tmdb-api-authentication-delete-session-response
- name: AuthenticationValidateKeyResponse
  property_count: 3
  slug: tmdb-api-authentication-validate-key-response
- name: AuthenticationValidateKey401Response
  property_count: 3
  slug: tmdb-api-authentication-validate-key401response
- name: CertificationMovieListResponse
  property_count: 1
  slug: tmdb-api-certification-movie-list-response
- name: CertificationsTvListResponse
  property_count: 1
  slug: tmdb-api-certifications-tv-list-response
- name: ChangesMovieListResponse
  property_count: 4
  slug: tmdb-api-changes-movie-list-response
- name: ChangesPeopleListResponse
  property_count: 4
  slug: tmdb-api-changes-people-list-response
- name: ChangesTvListResponse
  property_count: 4
  slug: tmdb-api-changes-tv-list-response
- name: CollectionDetailsResponse
  property_count: 8
  slug: tmdb-api-collection-details-response
- name: CollectionImagesResponse
  property_count: 3
  slug: tmdb-api-collection-images-response
- name: CollectionTranslationsResponse
  property_count: 2
  slug: tmdb-api-collection-translations-response
- name: CompanyAlternativeNamesResponse
  property_count: 2
  slug: tmdb-api-company-alternative-names-response
- name: CompanyDetailsResponse
  property_count: 8
  slug: tmdb-api-company-details-response
- name: CompanyImagesResponse
  property_count: 2
  slug: tmdb-api-company-images-response
- name: ConfigurationDetailsResponse
  property_count: 2
  slug: tmdb-api-configuration-details-response
- name: CreditDetailsResponse
  property_count: 7
  slug: tmdb-api-credit-details-response
- name: DetailsCopyResponse
  property_count: 2
  slug: tmdb-api-details-copy-response
- name: DiscoverMovieResponse
  property_count: 4
  slug: tmdb-api-discover-movie-response
- name: DiscoverTvResponse
  property_count: 4
  slug: tmdb-api-discover-tv-response
- name: ErrorResponse
  property_count: 3
  slug: tmdb-api-error-response
- name: FindByIdResponse
  property_count: 5
  slug: tmdb-api-find-by-id-response
- name: GenreMovieListResponse
  property_count: 1
  slug: tmdb-api-genre-movie-list-response
- name: GenreTvListResponse
  property_count: 1
  slug: tmdb-api-genre-tv-list-response
- name: GuestSessionRatedMoviesResponse
  property_count: 4
  slug: tmdb-api-guest-session-rated-movies-response
- name: GuestSessionRatedTvEpisodesResponse
  property_count: 4
  slug: tmdb-api-guest-session-rated-tv-episodes-response
- name: GuestSessionRatedTvResponse
  property_count: 4
  slug: tmdb-api-guest-session-rated-tv-response
- name: KeywordDetailsResponse
  property_count: 2
  slug: tmdb-api-keyword-details-response
- name: KeywordMoviesResponse
  property_count: 5
  slug: tmdb-api-keyword-movies-response
- name: ListAddMovieResponse
  property_count: 2
  slug: tmdb-api-list-add-movie-response
- name: ListCheckItemStatusResponse
  property_count: 2
  slug: tmdb-api-list-check-item-status-response
- name: ListClearResponse
  property_count: 2
  slug: tmdb-api-list-clear-response
- name: ListCreateResponse
  property_count: 4
  slug: tmdb-api-list-create-response
- name: ListDeleteResponse
  property_count: 2
  slug: tmdb-api-list-delete-response
- name: ListDetailsResponse
  property_count: 9
  slug: tmdb-api-list-details-response
- name: ListRemoveMovieResponse
  property_count: 2
  slug: tmdb-api-list-remove-movie-response
- name: ListsCopyResponse
  property_count: 5
  slug: tmdb-api-lists-copy-response
- name: MovieAccountStatesResponse
  property_count: 4
  slug: tmdb-api-movie-account-states-response
- name: MovieAddRatingResponse
  property_count: 2
  slug: tmdb-api-movie-add-rating-response
- name: MovieAlternativeTitlesResponse
  property_count: 2
  slug: tmdb-api-movie-alternative-titles-response
- name: MovieChangesResponse
  property_count: 1
  slug: tmdb-api-movie-changes-response
- name: MovieCreditsResponse
  property_count: 3
  slug: tmdb-api-movie-credits-response
- name: MovieDeleteRatingResponse
  property_count: 2
  slug: tmdb-api-movie-delete-rating-response
- name: MovieDetailsResponse
  property_count: 26
  slug: tmdb-api-movie-details-response
- name: MovieExternalIdsResponse
  property_count: 6
  slug: tmdb-api-movie-external-ids-response
- name: MovieImagesResponse
  property_count: 4
  slug: tmdb-api-movie-images-response
- name: MovieKeywordsResponse
  property_count: 2
  slug: tmdb-api-movie-keywords-response
- name: MovieLatestIdResponse
  property_count: 25
  slug: tmdb-api-movie-latest-id-response
- name: MovieListsResponse
  property_count: 5
  slug: tmdb-api-movie-lists-response
- name: MovieNowPlayingListResponse
  property_count: 5
  slug: tmdb-api-movie-now-playing-list-response
- name: MoviePopularListResponse
  property_count: 4
  slug: tmdb-api-movie-popular-list-response
- name: MovieRecommendationsResponse
  property_count: 0
  slug: tmdb-api-movie-recommendations-response
- name: MovieReleaseDatesResponse
  property_count: 2
  slug: tmdb-api-movie-release-dates-response
- name: MovieReviewsResponse
  property_count: 5
  slug: tmdb-api-movie-reviews-response
- name: MovieSimilarResponse
  property_count: 4
  slug: tmdb-api-movie-similar-response
- name: MovieTopRatedListResponse
  property_count: 4
  slug: tmdb-api-movie-top-rated-list-response
- name: MovieTranslationsResponse
  property_count: 2
  slug: tmdb-api-movie-translations-response
- name: MovieUpcomingListResponse
  property_count: 5
  slug: tmdb-api-movie-upcoming-list-response
- name: MovieVideosResponse
  property_count: 2
  slug: tmdb-api-movie-videos-response
- name: MovieWatchProvidersResponse
  property_count: 2
  slug: tmdb-api-movie-watch-providers-response
- name: NetworkDetailsResponse
  property_count: 6
  slug: tmdb-api-network-details-response
- name: PersonChangesResponse
  property_count: 1
  slug: tmdb-api-person-changes-response
- name: PersonCombinedCreditsResponse
  property_count: 3
  slug: tmdb-api-person-combined-credits-response
- name: PersonDetailsResponse
  property_count: 14
  slug: tmdb-api-person-details-response
- name: PersonExternalIdsResponse
  property_count: 11
  slug: tmdb-api-person-external-ids-response
- name: PersonImagesResponse
  property_count: 2
  slug: tmdb-api-person-images-response
- name: PersonLatestIdResponse
  property_count: 14
  slug: tmdb-api-person-latest-id-response
- name: PersonMovieCreditsResponse
  property_count: 3
  slug: tmdb-api-person-movie-credits-response
- name: PersonPopularListResponse
  property_count: 4
  slug: tmdb-api-person-popular-list-response
- name: PersonTaggedImagesResponse
  property_count: 5
  slug: tmdb-api-person-tagged-images-response
- name: PersonTvCreditsResponse
  property_count: 3
  slug: tmdb-api-person-tv-credits-response
- name: ReviewDetailsResponse
  property_count: 11
  slug: tmdb-api-review-details-response
- name: SearchCollectionResponse
  property_count: 4
  slug: tmdb-api-search-collection-response
- name: SearchCompanyResponse
  property_count: 4
  slug: tmdb-api-search-company-response
- name: SearchKeywordResponse
  property_count: 4
  slug: tmdb-api-search-keyword-response
- name: SearchMovieResponse
  property_count: 4
  slug: tmdb-api-search-movie-response
- name: SearchMultiResponse
  property_count: 4
  slug: tmdb-api-search-multi-response
- name: SearchPersonResponse
  property_count: 4
  slug: tmdb-api-search-person-response
- name: SearchTvResponse
  property_count: 4
  slug: tmdb-api-search-tv-response
- name: TranslationsResponse
  property_count: 2
  slug: tmdb-api-translations-response
- name: TrendingAllResponse
  property_count: 4
  slug: tmdb-api-trending-all-response
- name: TrendingMoviesResponse
  property_count: 4
  slug: tmdb-api-trending-movies-response
- name: TrendingPeopleResponse
  property_count: 4
  slug: tmdb-api-trending-people-response
- name: TrendingTvResponse
  property_count: 4
  slug: tmdb-api-trending-tv-response
- name: TvEpisodeAccountStatesResponse
  property_count: 4
  slug: tmdb-api-tv-episode-account-states-response
- name: TvEpisodeAddRatingResponse
  property_count: 2
  slug: tmdb-api-tv-episode-add-rating-response
- name: TvEpisodeChangesByIdResponse
  property_count: 1
  slug: tmdb-api-tv-episode-changes-by-id-response
- name: TvEpisodeCreditsResponse
  property_count: 4
  slug: tmdb-api-tv-episode-credits-response
- name: TvEpisodeDeleteRatingResponse
  property_count: 2
  slug: tmdb-api-tv-episode-delete-rating-response
- name: TvEpisodeDetailsResponse
  property_count: 13
  slug: tmdb-api-tv-episode-details-response
- name: TvEpisodeExternalIdsResponse
  property_count: 7
  slug: tmdb-api-tv-episode-external-ids-response
- name: TvEpisodeGroupDetailsResponse
  property_count: 8
  slug: tmdb-api-tv-episode-group-details-response
- name: TvEpisodeImagesResponse
  property_count: 2
  slug: tmdb-api-tv-episode-images-response
- name: TvEpisodeTranslationsResponse
  property_count: 2
  slug: tmdb-api-tv-episode-translations-response
- name: TvEpisodeVideosResponse
  property_count: 2
  slug: tmdb-api-tv-episode-videos-response
- name: TvSeasonAccountStatesResponse
  property_count: 2
  slug: tmdb-api-tv-season-account-states-response
- name: TvSeasonAggregateCreditsResponse
  property_count: 3
  slug: tmdb-api-tv-season-aggregate-credits-response
- name: TvSeasonChangesByIdResponse
  property_count: 1
  slug: tmdb-api-tv-season-changes-by-id-response
- name: TvSeasonCreditsResponse
  property_count: 3
  slug: tmdb-api-tv-season-credits-response
- name: TvSeasonDetailsResponse
  property_count: 10
  slug: tmdb-api-tv-season-details-response
- name: TvSeasonExternalIdsResponse
  property_count: 6
  slug: tmdb-api-tv-season-external-ids-response
- name: TvSeasonImagesResponse
  property_count: 2
  slug: tmdb-api-tv-season-images-response
- name: TvSeasonTranslationsResponse
  property_count: 2
  slug: tmdb-api-tv-season-translations-response
- name: TvSeasonVideosResponse
  property_count: 2
  slug: tmdb-api-tv-season-videos-response
- name: TvSeasonWatchProvidersResponse
  property_count: 2
  slug: tmdb-api-tv-season-watch-providers-response
- name: TvSeriesAccountStatesResponse
  property_count: 4
  slug: tmdb-api-tv-series-account-states-response
- name: TvSeriesAddRatingResponse
  property_count: 2
  slug: tmdb-api-tv-series-add-rating-response
- name: TvSeriesAggregateCreditsResponse
  property_count: 3
  slug: tmdb-api-tv-series-aggregate-credits-response
- name: TvSeriesAiringTodayListResponse
  property_count: 4
  slug: tmdb-api-tv-series-airing-today-list-response
- name: TvSeriesAlternativeTitlesResponse
  property_count: 2
  slug: tmdb-api-tv-series-alternative-titles-response
- name: TvSeriesChangesResponse
  property_count: 1
  slug: tmdb-api-tv-series-changes-response
- name: TvSeriesContentRatingsResponse
  property_count: 2
  slug: tmdb-api-tv-series-content-ratings-response
- name: TvSeriesCreditsResponse
  property_count: 3
  slug: tmdb-api-tv-series-credits-response
- name: TvSeriesDeleteRatingResponse
  property_count: 2
  slug: tmdb-api-tv-series-delete-rating-response
- name: TvSeriesDetailsResponse
  property_count: 32
  slug: tmdb-api-tv-series-details-response
- name: TvSeriesEpisodeGroupsResponse
  property_count: 2
  slug: tmdb-api-tv-series-episode-groups-response
- name: TvSeriesExternalIdsResponse
  property_count: 10
  slug: tmdb-api-tv-series-external-ids-response
- name: TvSeriesImagesResponse
  property_count: 4
  slug: tmdb-api-tv-series-images-response
- name: TvSeriesKeywordsResponse
  property_count: 2
  slug: tmdb-api-tv-series-keywords-response
- name: TvSeriesLatestIdResponse
  property_count: 32
  slug: tmdb-api-tv-series-latest-id-response
- name: TvSeriesOnTheAirListResponse
  property_count: 4
  slug: tmdb-api-tv-series-on-the-air-list-response
- name: TvSeriesPopularListResponse
  property_count: 4
  slug: tmdb-api-tv-series-popular-list-response
- name: TvSeriesRecommendationsResponse
  property_count: 4
  slug: tmdb-api-tv-series-recommendations-response
- name: TvSeriesReviewsResponse
  property_count: 5
  slug: tmdb-api-tv-series-reviews-response
- name: TvSeriesScreenedTheatricallyResponse
  property_count: 2
  slug: tmdb-api-tv-series-screened-theatrically-response
- name: TvSeriesSimilarResponse
  property_count: 4
  slug: tmdb-api-tv-series-similar-response
- name: TvSeriesTopRatedListResponse
  property_count: 4
  slug: tmdb-api-tv-series-top-rated-list-response
- name: TvSeriesTranslationsResponse
  property_count: 2
  slug: tmdb-api-tv-series-translations-response
- name: TvSeriesVideosResponse
  property_count: 2
  slug: tmdb-api-tv-series-videos-response
- name: TvSeriesWatchProvidersResponse
  property_count: 2
  slug: tmdb-api-tv-series-watch-providers-response
- name: WatchProviderTvListResponse
  property_count: 1
  slug: tmdb-api-watch-provider-tv-list-response
- name: WatchProvidersAvailableRegionsResponse
  property_count: 1
  slug: tmdb-api-watch-providers-available-regions-response
- name: WatchProvidersMovieListResponse
  property_count: 1
  slug: tmdb-api-watch-providers-movie-list-response
json_structures:
- name: The Movie Database (TMDB) Api Account Add Favorite Response Structure
  property_count: 2
  slug: tmdb-api-account-add-favorite-response-structure
- name: The Movie Database (TMDB) Api Account Add To Watchlist Response Structure
  property_count: 2
  slug: tmdb-api-account-add-to-watchlist-response-structure
- name: The Movie Database (TMDB) Api Account Details Response Structure
  property_count: 7
  slug: tmdb-api-account-details-response-structure
- name: The Movie Database (TMDB) Api Account Favorite Tv Response Structure
  property_count: 4
  slug: tmdb-api-account-favorite-tv-response-structure
- name: The Movie Database (TMDB) Api Account Get Favorites Response Structure
  property_count: 4
  slug: tmdb-api-account-get-favorites-response-structure
- name: The Movie Database (TMDB) Api Account Lists Response Structure
  property_count: 4
  slug: tmdb-api-account-lists-response-structure
- name: The Movie Database (TMDB) Api Account Rated Movies Response Structure
  property_count: 4
  slug: tmdb-api-account-rated-movies-response-structure
- name: The Movie Database (TMDB) Api Account Rated Tv Episodes Response Structure
  property_count: 4
  slug: tmdb-api-account-rated-tv-episodes-response-structure
- name: The Movie Database (TMDB) Api Account Rated Tv Response Structure
  property_count: 4
  slug: tmdb-api-account-rated-tv-response-structure
- name: The Movie Database (TMDB) Api Account Watchlist Movies Response Structure
  property_count: 4
  slug: tmdb-api-account-watchlist-movies-response-structure
- name: The Movie Database (TMDB) Api Account Watchlist Tv Response Structure
  property_count: 4
  slug: tmdb-api-account-watchlist-tv-response-structure
- name: The Movie Database (TMDB) Api Alternative Names Copy Response Structure
  property_count: 2
  slug: tmdb-api-alternative-names-copy-response-structure
- name: The Movie Database (TMDB) Api Authentication Create Guest Session Response Structure
  property_count: 3
  slug: tmdb-api-authentication-create-guest-session-response-structure
- name: The Movie Database (TMDB) Api Authentication Create Request Token Response Structure
  property_count: 3
  slug: tmdb-api-authentication-create-request-token-response-structure
- name: The Movie Database (TMDB) Api Authentication Create Session From Login Response Structure
  property_count: 3
  slug: tmdb-api-authentication-create-session-from-login-response-structure
- name: The Movie Database (TMDB) Api Authentication Create Session From V4Token Response Structure
  property_count: 2
  slug: tmdb-api-authentication-create-session-from-v4token-response-structure
- name: The Movie Database (TMDB) Api Authentication Create Session Response Structure
  property_count: 2
  slug: tmdb-api-authentication-create-session-response-structure
- name: The Movie Database (TMDB) Api Authentication Delete Session Response Structure
  property_count: 1
  slug: tmdb-api-authentication-delete-session-response-structure
- name: The Movie Database (TMDB) Api Authentication Validate Key Response Structure
  property_count: 3
  slug: tmdb-api-authentication-validate-key-response-structure
- name: The Movie Database (TMDB) Api Authentication Validate Key401Response Structure
  property_count: 3
  slug: tmdb-api-authentication-validate-key401response-structure
- name: The Movie Database (TMDB) Api Certification Movie List Response Structure
  property_count: 1
  slug: tmdb-api-certification-movie-list-response-structure
- name: The Movie Database (TMDB) Api Certifications Tv List Response Structure
  property_count: 1
  slug: tmdb-api-certifications-tv-list-response-structure
- name: The Movie Database (TMDB) Api Changes Movie List Response Structure
  property_count: 4
  slug: tmdb-api-changes-movie-list-response-structure
- name: The Movie Database (TMDB) Api Changes People List Response Structure
  property_count: 4
  slug: tmdb-api-changes-people-list-response-structure
- name: The Movie Database (TMDB) Api Changes Tv List Response Structure
  property_count: 4
  slug: tmdb-api-changes-tv-list-response-structure
- name: The Movie Database (TMDB) Api Collection Details Response Structure
  property_count: 8
  slug: tmdb-api-collection-details-response-structure
- name: The Movie Database (TMDB) Api Collection Images Response Structure
  property_count: 3
  slug: tmdb-api-collection-images-response-structure
- name: The Movie Database (TMDB) Api Collection Translations Response Structure
  property_count: 2
  slug: tmdb-api-collection-translations-response-structure
- name: The Movie Database (TMDB) Api Company Alternative Names Response Structure
  property_count: 2
  slug: tmdb-api-company-alternative-names-response-structure
- name: The Movie Database (TMDB) Api Company Details Response Structure
  property_count: 8
  slug: tmdb-api-company-details-response-structure
- name: The Movie Database (TMDB) Api Company Images Response Structure
  property_count: 2
  slug: tmdb-api-company-images-response-structure
- name: The Movie Database (TMDB) Api Configuration Details Response Structure
  property_count: 2
  slug: tmdb-api-configuration-details-response-structure
- name: The Movie Database (TMDB) Api Credit Details Response Structure
  property_count: 7
  slug: tmdb-api-credit-details-response-structure
- name: The Movie Database (TMDB) Api Details Copy Response Structure
  property_count: 2
  slug: tmdb-api-details-copy-response-structure
- name: The Movie Database (TMDB) Api Discover Movie Response Structure
  property_count: 4
  slug: tmdb-api-discover-movie-response-structure
- name: The Movie Database (TMDB) Api Discover Tv Response Structure
  property_count: 4
  slug: tmdb-api-discover-tv-response-structure
- name: The Movie Database (TMDB) Api Error Response Structure
  property_count: 3
  slug: tmdb-api-error-response-structure
- name: The Movie Database (TMDB) Api Find By Id Response Structure
  property_count: 5
  slug: tmdb-api-find-by-id-response-structure
- name: The Movie Database (TMDB) Api Genre Movie List Response Structure
  property_count: 1
  slug: tmdb-api-genre-movie-list-response-structure
- name: The Movie Database (TMDB) Api Genre Tv List Response Structure
  property_count: 1
  slug: tmdb-api-genre-tv-list-response-structure
- name: The Movie Database (TMDB) Api Guest Session Rated Movies Response Structure
  property_count: 4
  slug: tmdb-api-guest-session-rated-movies-response-structure
- name: The Movie Database (TMDB) Api Guest Session Rated Tv Episodes Response Structure
  property_count: 4
  slug: tmdb-api-guest-session-rated-tv-episodes-response-structure
- name: The Movie Database (TMDB) Api Guest Session Rated Tv Response Structure
  property_count: 4
  slug: tmdb-api-guest-session-rated-tv-response-structure
- name: The Movie Database (TMDB) Api Keyword Details Response Structure
  property_count: 2
  slug: tmdb-api-keyword-details-response-structure
- name: The Movie Database (TMDB) Api Keyword Movies Response Structure
  property_count: 5
  slug: tmdb-api-keyword-movies-response-structure
- name: The Movie Database (TMDB) Api List Add Movie Response Structure
  property_count: 2
  slug: tmdb-api-list-add-movie-response-structure
- name: The Movie Database (TMDB) Api List Check Item Status Response Structure
  property_count: 2
  slug: tmdb-api-list-check-item-status-response-structure
- name: The Movie Database (TMDB) Api List Clear Response Structure
  property_count: 2
  slug: tmdb-api-list-clear-response-structure
- name: The Movie Database (TMDB) Api List Create Response Structure
  property_count: 4
  slug: tmdb-api-list-create-response-structure
- name: The Movie Database (TMDB) Api List Delete Response Structure
  property_count: 2
  slug: tmdb-api-list-delete-response-structure
- name: The Movie Database (TMDB) Api List Details Response Structure
  property_count: 9
  slug: tmdb-api-list-details-response-structure
- name: The Movie Database (TMDB) Api List Remove Movie Response Structure
  property_count: 2
  slug: tmdb-api-list-remove-movie-response-structure
- name: The Movie Database (TMDB) Api Lists Copy Response Structure
  property_count: 5
  slug: tmdb-api-lists-copy-response-structure
- name: The Movie Database (TMDB) Api Movie Account States Response Structure
  property_count: 4
  slug: tmdb-api-movie-account-states-response-structure
- name: The Movie Database (TMDB) Api Movie Add Rating Response Structure
  property_count: 2
  slug: tmdb-api-movie-add-rating-response-structure
- name: The Movie Database (TMDB) Api Movie Alternative Titles Response Structure
  property_count: 2
  slug: tmdb-api-movie-alternative-titles-response-structure
- name: The Movie Database (TMDB) Api Movie Changes Response Structure
  property_count: 1
  slug: tmdb-api-movie-changes-response-structure
- name: The Movie Database (TMDB) Api Movie Credits Response Structure
  property_count: 3
  slug: tmdb-api-movie-credits-response-structure
- name: The Movie Database (TMDB) Api Movie Delete Rating Response Structure
  property_count: 2
  slug: tmdb-api-movie-delete-rating-response-structure
- name: The Movie Database (TMDB) Api Movie Details Response Structure
  property_count: 26
  slug: tmdb-api-movie-details-response-structure
- name: The Movie Database (TMDB) Api Movie External Ids Response Structure
  property_count: 6
  slug: tmdb-api-movie-external-ids-response-structure
- name: The Movie Database (TMDB) Api Movie Images Response Structure
  property_count: 4
  slug: tmdb-api-movie-images-response-structure
- name: The Movie Database (TMDB) Api Movie Keywords Response Structure
  property_count: 2
  slug: tmdb-api-movie-keywords-response-structure
- name: The Movie Database (TMDB) Api Movie Latest Id Response Structure
  property_count: 25
  slug: tmdb-api-movie-latest-id-response-structure
- name: The Movie Database (TMDB) Api Movie Lists Response Structure
  property_count: 5
  slug: tmdb-api-movie-lists-response-structure
- name: The Movie Database (TMDB) Api Movie Now Playing List Response Structure
  property_count: 5
  slug: tmdb-api-movie-now-playing-list-response-structure
- name: The Movie Database (TMDB) Api Movie Popular List Response Structure
  property_count: 4
  slug: tmdb-api-movie-popular-list-response-structure
- name: The Movie Database (TMDB) Api Movie Recommendations Response Structure
  property_count: 0
  slug: tmdb-api-movie-recommendations-response-structure
- name: The Movie Database (TMDB) Api Movie Release Dates Response Structure
  property_count: 2
  slug: tmdb-api-movie-release-dates-response-structure
- name: The Movie Database (TMDB) Api Movie Reviews Response Structure
  property_count: 5
  slug: tmdb-api-movie-reviews-response-structure
- name: The Movie Database (TMDB) Api Movie Similar Response Structure
  property_count: 4
  slug: tmdb-api-movie-similar-response-structure
- name: The Movie Database (TMDB) Api Movie Top Rated List Response Structure
  property_count: 4
  slug: tmdb-api-movie-top-rated-list-response-structure
- name: The Movie Database (TMDB) Api Movie Translations Response Structure
  property_count: 2
  slug: tmdb-api-movie-translations-response-structure
- name: The Movie Database (TMDB) Api Movie Upcoming List Response Structure
  property_count: 5
  slug: tmdb-api-movie-upcoming-list-response-structure
- name: The Movie Database (TMDB) Api Movie Videos Response Structure
  property_count: 2
  slug: tmdb-api-movie-videos-response-structure
- name: The Movie Database (TMDB) Api Movie Watch Providers Response Structure
  property_count: 2
  slug: tmdb-api-movie-watch-providers-response-structure
- name: The Movie Database (TMDB) Api Network Details Response Structure
  property_count: 6
  slug: tmdb-api-network-details-response-structure
- name: The Movie Database (TMDB) Api Person Changes Response Structure
  property_count: 1
  slug: tmdb-api-person-changes-response-structure
- name: The Movie Database (TMDB) Api Person Combined Credits Response Structure
  property_count: 3
  slug: tmdb-api-person-combined-credits-response-structure
- name: The Movie Database (TMDB) Api Person Details Response Structure
  property_count: 14
  slug: tmdb-api-person-details-response-structure
- name: The Movie Database (TMDB) Api Person External Ids Response Structure
  property_count: 11
  slug: tmdb-api-person-external-ids-response-structure
- name: The Movie Database (TMDB) Api Person Images Response Structure
  property_count: 2
  slug: tmdb-api-person-images-response-structure
- name: The Movie Database (TMDB) Api Person Latest Id Response Structure
  property_count: 14
  slug: tmdb-api-person-latest-id-response-structure
- name: The Movie Database (TMDB) Api Person Movie Credits Response Structure
  property_count: 3
  slug: tmdb-api-person-movie-credits-response-structure
- name: The Movie Database (TMDB) Api Person Popular List Response Structure
  property_count: 4
  slug: tmdb-api-person-popular-list-response-structure
- name: The Movie Database (TMDB) Api Person Tagged Images Response Structure
  property_count: 5
  slug: tmdb-api-person-tagged-images-response-structure
- name: The Movie Database (TMDB) Api Person Tv Credits Response Structure
  property_count: 3
  slug: tmdb-api-person-tv-credits-response-structure
- name: The Movie Database (TMDB) Api Review Details Response Structure
  property_count: 11
  slug: tmdb-api-review-details-response-structure
- name: The Movie Database (TMDB) Api Search Collection Response Structure
  property_count: 4
  slug: tmdb-api-search-collection-response-structure
- name: The Movie Database (TMDB) Api Search Company Response Structure
  property_count: 4
  slug: tmdb-api-search-company-response-structure
- name: The Movie Database (TMDB) Api Search Keyword Response Structure
  property_count: 4
  slug: tmdb-api-search-keyword-response-structure
- name: The Movie Database (TMDB) Api Search Movie Response Structure
  property_count: 4
  slug: tmdb-api-search-movie-response-structure
- name: The Movie Database (TMDB) Api Search Multi Response Structure
  property_count: 4
  slug: tmdb-api-search-multi-response-structure
- name: The Movie Database (TMDB) Api Search Person Response Structure
  property_count: 4
  slug: tmdb-api-search-person-response-structure
- name: The Movie Database (TMDB) Api Search Tv Response Structure
  property_count: 4
  slug: tmdb-api-search-tv-response-structure
- name: The Movie Database (TMDB) Api Translations Response Structure
  property_count: 2
  slug: tmdb-api-translations-response-structure
- name: The Movie Database (TMDB) Api Trending All Response Structure
  property_count: 4
  slug: tmdb-api-trending-all-response-structure
- name: The Movie Database (TMDB) Api Trending Movies Response Structure
  property_count: 4
  slug: tmdb-api-trending-movies-response-structure
- name: The Movie Database (TMDB) Api Trending People Response Structure
  property_count: 4
  slug: tmdb-api-trending-people-response-structure
- name: The Movie Database (TMDB) Api Trending Tv Response Structure
  property_count: 4
  slug: tmdb-api-trending-tv-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Account States Response Structure
  property_count: 4
  slug: tmdb-api-tv-episode-account-states-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Add Rating Response Structure
  property_count: 2
  slug: tmdb-api-tv-episode-add-rating-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Changes By Id Response Structure
  property_count: 1
  slug: tmdb-api-tv-episode-changes-by-id-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Credits Response Structure
  property_count: 4
  slug: tmdb-api-tv-episode-credits-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Delete Rating Response Structure
  property_count: 2
  slug: tmdb-api-tv-episode-delete-rating-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Details Response Structure
  property_count: 13
  slug: tmdb-api-tv-episode-details-response-structure
- name: The Movie Database (TMDB) Api Tv Episode External Ids Response Structure
  property_count: 7
  slug: tmdb-api-tv-episode-external-ids-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Group Details Response Structure
  property_count: 8
  slug: tmdb-api-tv-episode-group-details-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Images Response Structure
  property_count: 2
  slug: tmdb-api-tv-episode-images-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Translations Response Structure
  property_count: 2
  slug: tmdb-api-tv-episode-translations-response-structure
- name: The Movie Database (TMDB) Api Tv Episode Videos Response Structure
  property_count: 2
  slug: tmdb-api-tv-episode-videos-response-structure
- name: The Movie Database (TMDB) Api Tv Season Account States Response Structure
  property_count: 2
  slug: tmdb-api-tv-season-account-states-response-structure
- name: The Movie Database (TMDB) Api Tv Season Aggregate Credits Response Structure
  property_count: 3
  slug: tmdb-api-tv-season-aggregate-credits-response-structure
- name: The Movie Database (TMDB) Api Tv Season Changes By Id Response Structure
  property_count: 1
  slug: tmdb-api-tv-season-changes-by-id-response-structure
- name: The Movie Database (TMDB) Api Tv Season Credits Response Structure
  property_count: 3
  slug: tmdb-api-tv-season-credits-response-structure
- name: The Movie Database (TMDB) Api Tv Season Details Response Structure
  property_count: 10
  slug: tmdb-api-tv-season-details-response-structure
- name: The Movie Database (TMDB) Api Tv Season External Ids Response Structure
  property_count: 6
  slug: tmdb-api-tv-season-external-ids-response-structure
- name: The Movie Database (TMDB) Api Tv Season Images Response Structure
  property_count: 2
  slug: tmdb-api-tv-season-images-response-structure
- name: The Movie Database (TMDB) Api Tv Season Translations Response Structure
  property_count: 2
  slug: tmdb-api-tv-season-translations-response-structure
- name: The Movie Database (TMDB) Api Tv Season Videos Response Structure
  property_count: 2
  slug: tmdb-api-tv-season-videos-response-structure
- name: The Movie Database (TMDB) Api Tv Season Watch Providers Response Structure
  property_count: 2
  slug: tmdb-api-tv-season-watch-providers-response-structure
- name: The Movie Database (TMDB) Api Tv Series Account States Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-account-states-response-structure
- name: The Movie Database (TMDB) Api Tv Series Add Rating Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-add-rating-response-structure
- name: The Movie Database (TMDB) Api Tv Series Aggregate Credits Response Structure
  property_count: 3
  slug: tmdb-api-tv-series-aggregate-credits-response-structure
- name: The Movie Database (TMDB) Api Tv Series Airing Today List Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-airing-today-list-response-structure
- name: The Movie Database (TMDB) Api Tv Series Alternative Titles Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-alternative-titles-response-structure
- name: The Movie Database (TMDB) Api Tv Series Changes Response Structure
  property_count: 1
  slug: tmdb-api-tv-series-changes-response-structure
- name: The Movie Database (TMDB) Api Tv Series Content Ratings Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-content-ratings-response-structure
- name: The Movie Database (TMDB) Api Tv Series Credits Response Structure
  property_count: 3
  slug: tmdb-api-tv-series-credits-response-structure
- name: The Movie Database (TMDB) Api Tv Series Delete Rating Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-delete-rating-response-structure
- name: The Movie Database (TMDB) Api Tv Series Details Response Structure
  property_count: 32
  slug: tmdb-api-tv-series-details-response-structure
- name: The Movie Database (TMDB) Api Tv Series Episode Groups Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-episode-groups-response-structure
- name: The Movie Database (TMDB) Api Tv Series External Ids Response Structure
  property_count: 10
  slug: tmdb-api-tv-series-external-ids-response-structure
- name: The Movie Database (TMDB) Api Tv Series Images Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-images-response-structure
- name: The Movie Database (TMDB) Api Tv Series Keywords Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-keywords-response-structure
- name: The Movie Database (TMDB) Api Tv Series Latest Id Response Structure
  property_count: 32
  slug: tmdb-api-tv-series-latest-id-response-structure
- name: The Movie Database (TMDB) Api Tv Series On The Air List Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-on-the-air-list-response-structure
- name: The Movie Database (TMDB) Api Tv Series Popular List Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-popular-list-response-structure
- name: The Movie Database (TMDB) Api Tv Series Recommendations Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-recommendations-response-structure
- name: The Movie Database (TMDB) Api Tv Series Reviews Response Structure
  property_count: 5
  slug: tmdb-api-tv-series-reviews-response-structure
- name: The Movie Database (TMDB) Api Tv Series Screened Theatrically Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-screened-theatrically-response-structure
- name: The Movie Database (TMDB) Api Tv Series Similar Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-similar-response-structure
- name: The Movie Database (TMDB) Api Tv Series Top Rated List Response Structure
  property_count: 4
  slug: tmdb-api-tv-series-top-rated-list-response-structure
- name: The Movie Database (TMDB) Api Tv Series Translations Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-translations-response-structure
- name: The Movie Database (TMDB) Api Tv Series Videos Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-videos-response-structure
- name: The Movie Database (TMDB) Api Tv Series Watch Providers Response Structure
  property_count: 2
  slug: tmdb-api-tv-series-watch-providers-response-structure
- name: The Movie Database (TMDB) Api Watch Provider Tv List Response Structure
  property_count: 1
  slug: tmdb-api-watch-provider-tv-list-response-structure
- name: The Movie Database (TMDB) Api Watch Providers Available Regions Response Structure
  property_count: 1
  slug: tmdb-api-watch-providers-available-regions-response-structure
- name: The Movie Database (TMDB) Api Watch Providers Movie List Response Structure
  property_count: 1
  slug: tmdb-api-watch-providers-movie-list-response-structure
jsonld:
- class_count: 149
  name: Tmdb Context
  property_count: 324
  slug: tmdb-context
layout: provider
modified: '2026-05-30'
name: The Movie Database (TMDB)
nav: Providers
network: true
overview: 'The Movie Database (TMDB) publishes 21 API contracts indexed on the [APIs.io](https://apis.io/) network, including The Movie Database Account API, The Movie Database Authentication API, The Movie Database Certification API, and 18 more. Tagged areas include Catalog, Discovery, Entertainment, Image, and Media.


  The The Movie Database (TMDB) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Movie Database (TMDB)''s developer surface includes authentication, documentation, signup flow, support, tooling, and 48 more developer resources.'
plans:
- name: The Movie Database (TMDB) Plans Pricing
  plan_count: 2
  slug: tmdb-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: The Movie Database (TMDB) Rate Limits
  slug: tmdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Movie Database (TMDB) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tmdb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: The Movie Database (TMDB) API Rules
  rule_count: 42
  severity_counts:
    error: 16
    hint: 0
    info: 4
    warn: 22
  slug: tmdb-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.52
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 65.5
    developer_ergonomics: 56.4
    discoverability: 89.3
    operational_transparency: 40.5
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tmdb/tmdb-2026-06-20T195425.png
security:
- kind: authentication
  name: The Movie Database (TMDB) Authentication
  slug: tmdb-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Movie Database (TMDB) Domain Security
  slug: tmdb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: tmdb-authentication-create-session-from-login
  slug: tmdb-authentication-create-session-from-login
  url: https://artifacts.apis.io/tmdb/skills/tmdb-authentication-create-session-from-login.md
- name: tmdb-list-create-and-add-movie
  slug: tmdb-list-create-and-add-movie
  url: https://artifacts.apis.io/tmdb/skills/tmdb-list-create-and-add-movie.md
- name: tmdb-manage-favorites
  slug: tmdb-manage-favorites
  url: https://artifacts.apis.io/tmdb/skills/tmdb-manage-favorites.md
- name: tmdb-movie-full-info
  slug: tmdb-movie-full-info
  url: https://artifacts.apis.io/tmdb/skills/tmdb-movie-full-info.md
- name: tmdb-tv-popular-details
  slug: tmdb-tv-popular-details
  url: https://artifacts.apis.io/tmdb/skills/tmdb-tv-popular-details.md
slug: tmdb
tags:
- Catalog
- Discovery
- Entertainment
- Image
- Media
- Metadata
- Movies
- People
- Recommendations
- Reviews
- Search
- Streaming
- Trending
- TV
- Video
- Watch Providers
website: https://www.themoviedb.org
---
