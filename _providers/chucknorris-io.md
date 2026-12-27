---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: chucknorris.io Agentic Access
  operation_count: 4
  slug: chucknorris-io-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- baseURL: https://api.chucknorris.io
  baseurl_source: spec
  conformant_ops: 0
  description: Joke category metadata.
  name: chucknorris.io Categories API
  slug: chucknorris-io-categories-api
- baseURL: https://api.chucknorris.io
  baseurl_source: spec
  conformant_ops: 2
  description: Chuck Norris jokes (facts) endpoints.
  name: chucknorris.io Jokes API
  slug: chucknorris-io-jokes-api
- baseURL: https://api.chucknorris.io
  baseurl_source: spec
  conformant_ops: 1
  description: Full-text search across the joke corpus.
  name: chucknorris.io Search API
  slug: chucknorris-io-search-api
artifact_total: 51
collections:
- collection_type: open
  name: Chuck Norris Jokes Categories API
  slug: open-chucknorris-io-categories-api
- collection_type: open
  name: Chuck Norris Categories Jokes API
  slug: open-chucknorris-io-jokes-api
- collection_type: open
  name: Chuck Norris Jokes Categories Search API
  slug: open-chucknorris-io-search-api
- collection_type: open
  name: Chuck Norris Jokes API
  slug: open-chucknorris-io
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/chucknorris-io/chuck-api/issues
- group: agent
  href: https://artifacts.apis.io/chucknorris-io/agentic-access/chucknorris-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chucknorris-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chucknorris-io/security/chucknorris-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chucknorris-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.chucknorris.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chucknorris-io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/chucknorris-io/chuck-api
- group: commercial
  title: ''
  type: License
  url: https://github.com/chucknorris-io/chuck-api/blob/master/LICENSE
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/chucknorris-io/rules/chucknorris-io-rules.yml
  title: ''
  type: SpectralRules
  url: rules/chucknorris-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chucknorris-io/vocabulary/chucknorris-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chucknorris-io-vocabulary.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/chucknorris-io/client-nodejs
- group: build
  title: ''
  type: SDKs
  url: https://github.com/chucknorris-io/client-java
- group: build
  title: ''
  type: Tools
  url: ''
- group: docs
  title: ''
  type: Documentation
  url: https://api.chucknorris.io
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/chucknorris-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chucknorris-io
- group: company
  title: ''
  type: Blog
  url: https://api.chucknorris.io
- group: commercial
  title: ''
  type: Pricing
  url: https://api.chucknorris.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chucknorris.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/MatChilling
- group: commercial
  href: https://artifacts.apis.io/chucknorris-io/plans/chucknorris-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chucknorris-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chucknorris-io/rate-limits/chucknorris-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chucknorris-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chucknorris-io/finops/chucknorris-io-finops.yml
  title: ''
  type: FinOps
  url: finops/chucknorris-io-finops.yml
created: '2026-05-28'
description: Free JSON REST API for hand-curated Chuck Norris jokes (facts) maintained by @matchilling. Supports random retrieval, category filtering, full-text search, and direct lookup by joke identifier. Hosted at api.chucknorris.io with an open-source Spring Boot service (chuck-api), official Node.js and Java client SDKs, a Chrome extension, a Storybook addon, and Messenger / Alexa companion apps published under the chucknorris-io GitHub organization.
examples:
- key_count: 4
  name: chucknorris.io Error Example
  slug: chucknorris-io-error-example
- key_count: 5
  name: chucknorris.io Getjokebyid Example
  slug: chucknorris-io-getJokeById-example
- key_count: 5
  name: chucknorris.io Getrandomjoke By Category Example
  slug: chucknorris-io-getRandomJoke-by-category-example
- key_count: 5
  name: chucknorris.io Getrandomjoke Example
  slug: chucknorris-io-getRandomJoke-example
- key_count: 7
  name: chucknorris.io Joke Example
  slug: chucknorris-io-joke-example
- key_count: 5
  name: chucknorris.io Listcategories Example
  slug: chucknorris-io-listCategories-example
- key_count: 2
  name: chucknorris.io Search Result Example
  slug: chucknorris-io-search-result-example
- key_count: 5
  name: chucknorris.io Searchjokes Example
  slug: chucknorris-io-searchJokes-example
- key_count: 7
  name: Random Joke
  slug: random-joke
- key_count: 2
  name: Search Result
  slug: search-result
features:
- description: GET /jokes/random returns a single random Chuck Norris fact.
  name: Random Joke
- description: GET /jokes/random?category={category} constrains random selection.
  name: Random Joke By Category
- description: GET /jokes/categories returns the 16 supported category identifiers.
  name: List Categories
- description: GET /jokes/search?query={query} returns matching jokes with a total count.
  name: Free-Text Search
- description: GET /jokes/{id} retrieves a single joke by its identifier.
  name: Lookup By Id
- description: All endpoints honor Accept text/plain for shell-friendly output.
  name: Plain-Text Variant
finops:
- has_sources: false
  method: generated
  name: chucknorris.io Finops
  primary_unit: ''
  service_category: ''
  slug: chucknorris-io-finops
  template: true
image: https://api.chucknorris.io/img/avatar/chuck-norris.png
integrations:
- description: Slack slash command integration referenced in the public docs.
  name: Slack
- description: Companion Messenger bot (chucknorris-io/app-facebook-messenger).
  name: Facebook Messenger
- description: Companion Alexa skill (chucknorris-io/app-alexa-skill).
  name: Alexa
- description: Official Chrome extension surfacing facts in the browser.
  name: Google Chrome
- description: Storybook addon injecting Chuck Norris facts into dev workflows.
  name: Storybook
json_schemas:
- name: CategoryList
  property_count: 0
  slug: chucknorris-io-category-list
- name: Error
  property_count: 5
  slug: chucknorris-io-error
- name: Joke
  property_count: 7
  slug: chucknorris-io-joke
- name: SearchResult
  property_count: 2
  slug: chucknorris-io-search-result
- name: JokeSearchResult
  property_count: 2
  slug: joke-search-result
- name: Joke
  property_count: 7
  slug: joke
json_structures:
- name: chucknorris.io Category List Structure
  property_count: 0
  slug: chucknorris-io-category-list-structure
- name: chucknorris.io Error Structure
  property_count: 5
  slug: chucknorris-io-error-structure
- name: chucknorris.io Joke Structure
  property_count: 7
  slug: chucknorris-io-joke-structure
- name: chucknorris.io Search Result Structure
  property_count: 2
  slug: chucknorris-io-search-result-structure
jsonld:
- class_count: 5
  name: Chucknorris Io Context
  property_count: 8
  slug: chucknorris-io-context
- class_count: 4
  name: context Context
  property_count: 8
  slug: context
layout: provider
modified: '2026-08-08'
name: chucknorris.io
nav: Providers
network: true
overview: 'chucknorris.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Categories API, Jokes API, and Search API. Tagged areas include Entertainment, Jokes, Chuck Norris, Open Source, and Public APIs.


  The chucknorris.io catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  chucknorris.io''s developer surface includes tooling, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: chucknorris.io Plans Pricing
  plan_count: 1
  slug: chucknorris-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: chucknorris.io Rate Limits
  slug: chucknorris-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: chucknorris.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: chucknorris-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: chucknorris.io API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: chucknorris-io-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 70.7
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chucknorris-io/chucknorris-io-2026-06-20T174333.png
security:
- kind: domain-security
  name: chucknorris.io Domain Security
  slug: chucknorris-io-domain-security
  summary_line: TLSv1.3
slug: chucknorris-io
tags:
- Entertainment
- Jokes
- Chuck Norris
- Open Source
- Public APIs
use_cases:
- description: Tutorial-friendly free public API for learning HTTP clients, SDKs, and AI tool patterns.
  name: Demo Data Source
- description: Slack, Messenger, and Alexa surfaces inject random facts on demand.
  name: Chat & Bot Surfaces
- description: Storybook addon and Chrome extension use the API to entertain developers.
  name: Developer Toy
- description: Lightweight, no-auth endpoints are useful targets for HTTP client smoke tests.
  name: Load & Reliability Testing
website: https://api.chucknorris.io
---
