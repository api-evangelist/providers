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
    agent_skills: false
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
    openapi_examples: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Keen Agentic Access
  operation_count: 27
  slug: keen-agentic-access
  summary_line: 27 operations · 6 acting
api_count: 3
apis:
- baseURL: https://api.keen.io/3.0
  baseurl_source: spec
  description: The Keen Cached Queries API allows developers to create, manage, and retrieve pre-defined queries that are automatically refreshed on a schedule. Cached queries improve performance for frequently acce
  name: Keen Cached Queries API
  phrasing_intents:
  - id: listCachedQueries
    intent: List cached queries
    question: Which cached queries are defined in my Keen project?
  - id: getCachedQuery
    intent: Get a cached query definition
    question: What underlying query does a named cached query run?
  - id: createOrUpdateCachedQuery
    intent: Create or update a cached query
    question: How do I define a cached query that refreshes on a schedule?
  - id: deleteCachedQuery
    intent: Delete a cached query
    question: How do I remove a cached query from my project?
  - id: getCachedQueryResult
    intent: Get the latest cached query result
    question: What is the most recent result of a cached query?
  phrasing_ops: 5
  slug: cached-queries-api
- baseURL: https://api.keen.io/3.0
  baseurl_source: spec
  description: The Keen Saved Queries API enables developers to create and manage reusable query definitions. Saved queries store query parameters as named resources that can be retrieved and executed later, enablin
  name: Keen Saved Queries API
  phrasing_intents:
  - id: listSavedQueries
    intent: List saved queries in a project
    question: Which saved queries have I defined in my Keen project?
  - id: getSavedQuery
    intent: Get a saved query definition
    question: What underlying query does a saved query run?
  - id: createOrUpdateSavedQuery
    intent: Create or update a saved query
    question: How do I save a frequently run query as a cached query?
  - id: deleteSavedQuery
    intent: Delete a saved query
    question: Can I remove a saved query I no longer need?
  - id: runSavedQuery
    intent: Run a saved query and return its result
    question: How do I get the current result of a saved query?
  phrasing_ops: 5
  slug: saved-queries-api
- baseURL: https://api.keen.io/3.0
  baseurl_source: spec
  description: Inspect event collection schemas and properties for a project.
  name: Keen Collections API
  phrasing_intents:
  - id: inspectCollection
    intent: Inspect the schema of an event collection
    question: What data types have been seen in my events collection?
  - id: listCollections
    intent: List event collections in a project
    question: Which event collections exist in my Keen project?
  - id: inspectProperty
    intent: Inspect a single property in an event collection
    question: What data type is a particular property in my collection?
  phrasing_ops: 3
  slug: keen-collections-api
- baseURL: https://api.keen.io/3.0
  baseurl_source: spec
  description: Record and inspect events stored in Keen event collections.
  name: Keen Events API
  phrasing_intents:
  - id: recordEvent
    intent: Record one event into a collection
    question: How do I send a single event into a Keen collection?
  - id: recordEvents
    intent: Record many events across collections
    question: Can I send several events into different collections in one request?
  phrasing_ops: 2
  slug: keen-events-api
- baseURL: https://api.keen.io/3.0
  baseurl_source: spec
  description: Extract raw event data from Keen event collections.
  name: Keen Extractions API
  phrasing_intents:
  - id: extractEvents
    intent: Extract raw events from a collection
    question: How do I pull the raw events from an event collection that match a filter?
  phrasing_ops: 1
  slug: keen-extractions-api
- baseURL: https://api.keen.io/3.0
  baseurl_source: spec
  description: Run analytical queries against Keen event collections.
  name: Keen Queries API
  phrasing_intents:
  - id: queryCount
    intent: Count events matching a timeframe
    question: How many events did my users trigger against a collection in the last 24 hours?
  - id: queryCountUnique
    intent: Count distinct values of a property
    question: How many unique users showed up in an event collection during a time period?
  - id: querySum
    intent: Sum numeric values of a property
    question: How much money was spent during a time window?
  - id: queryAverage
    intent: Compute the average of a numeric property
    question: What is the average value of a property over a time frame?
  - id: queryMinimum
    intent: Find the lowest value of a property
    question: What is the smallest value of a property in a given timeframe?
  - id: queryMaximum
    intent: Find the highest value of a property
    question: What is the largest value of a property in a given timeframe?
  - id: queryMedian
    intent: Compute the median of a numeric property
    question: What is the median value of a property over a time frame?
  - id: queryPercentile
    intent: Get a percentile value of a property
    question: What is the 95th percentile of a property in a given time window?
  phrasing_ops: 11
  slug: keen-queries-api
artifact_total: 35
collections:
- collection_type: postman
  name: Keen Cached Queries API
  slug: postman-keen-cached-queries-api
- collection_type: postman
  name: Keen Cached Queries Collections API
  slug: postman-keen-collections-api
- collection_type: postman
  name: Keen Cached Queries Events API
  slug: postman-keen-events-api
- collection_type: postman
  name: Keen Cached Queries Extractions API
  slug: postman-keen-extractions-api
- collection_type: postman
  name: Keen Cached Queries API
  slug: postman-keen-queries-api
- collection_type: postman
  name: Keen Cached Queries Saved Queries API
  slug: postman-keen-saved-queries-api
- collection_type: open
  name: Keen Cached Queries API
  slug: open-keen-cached-queries-api
- collection_type: open
  name: Keen Cached Queries Collections API
  slug: open-keen-collections-api
- collection_type: open
  name: Keen Data Extraction API
  slug: open-keen-data-extraction-api
- collection_type: open
  name: Keen Event Collection API
  slug: open-keen-event-collection-api
- collection_type: open
  name: Keen Cached Queries Events API
  slug: open-keen-events-api
- collection_type: open
  name: Keen Cached Queries Extractions API
  slug: open-keen-extractions-api
- collection_type: open
  name: Keen Cached Queries API
  slug: open-keen-queries-api
- collection_type: open
  name: Keen Query API
  slug: open-keen-query-api
- collection_type: open
  name: Keen Cached Queries Saved Queries API
  slug: open-keen-saved-queries-api
common:
- group: commercial
  href: https://artifacts.apis.io/keen/plans/keen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keen/rate-limits/keen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keen/finops/keen-finops.yml
  title: ''
  type: FinOps
  url: finops/keen-finops.yml
- group: other
  href: https://artifacts.apis.io/keen/capabilities/keen-capability-edges.yml
  title: Keen Business Capability Map
  type: CapabilityMap
  url: capabilities/keen-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/keen/overview
- group: agent
  href: https://artifacts.apis.io/keen/agentic-access/keen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keen/security/keen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keen/authentication/keen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keen-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keen-io
- group: company
  title: ''
  type: Website
  url: https://keen.io
- group: docs
  title: ''
  type: Documentation
  url: https://keen.io/docs
- group: docs
  title: ''
  type: APIDocumentation
  url: https://keen.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://keen.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://keen.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://keen.io/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/keen
- group: start
  title: ''
  type: Login
  url: https://keen.io/login
- group: start
  title: ''
  type: Signup
  url: https://keen.io/signup
- group: operate
  title: ''
  type: Support
  url: https://keen.io/support
- group: build
  title: ''
  type: SDKs
  url: https://keen.io/docs/sdks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.keen.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keen.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keen.io/privacy-policy
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: other
  href: https://artifacts.apis.io/keen/privacy/keen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keen-privacy-policy.yml
created: '2026-03-26'
description: Keen is an event analytics platform and API that enables developers to collect, store, analyze, and visualize custom event data. It provides a flexible RESTful API for streaming events, running multi-dimensional queries, and building embedded analytics dashboards for products and internal tools.
finops:
- has_sources: true
  method: derived
  name: Keen Finops
  primary_unit: subscription
  service_category: ''
  slug: keen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keen.png
json_schemas:
- name: CachedQuery
  property_count: 3
  slug: keen-cachedquery
- name: CachedQueryDefinition
  property_count: 2
  slug: keen-cachedquerydefinition
- name: Error
  property_count: 2
  slug: keen-error
- name: SavedQuery
  property_count: 2
  slug: keen-savedquery
- name: SavedQueryDefinition
  property_count: 2
  slug: keen-savedquerydefinition
json_structures:
- name: Keen Structure
  property_count: 0
  slug: keen-structure
layout: provider
modified: '2026-08-08'
name: Keen
nav: Providers
network: true
overview: 'Keen publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cached Queries API, Saved Queries API, Collections API, and 3 more. Tagged areas include Analytics, Custom Events, Data Collection, Embedded Analytics, and Event Analytics.


  The Keen catalog on APIs.io includes 1 Spectral governance ruleset.


  Keen''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, GitHub presence, signup flow, and 18 more developer resources.'
plans:
- name: Keen Plans Pricing
  plan_count: 5
  slug: keen-plans-pricing
- name: Keen Price Estimates
  plan_count: 0
  slug: keen-price-estimates
random_paper: 19
rate_limits:
- limit_count: 13
  name: Keen Rate Limits
  slug: keen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Keen — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: keen-jsonschema-spectral-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 49.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 56.3
    catalog_earned_first_party: 12.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 9.8
    contract_quality: 58.0
    developer_ergonomics: 54.7
    discoverability: 62.5
    operational_transparency: 26.2
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/keen/keen-2026-06-20T183939.png
security:
- kind: authentication
  name: Keen Authentication
  slug: keen-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Keen Domain Security
  slug: keen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: keen
tags:
- Analytics
- Custom Events
- Data Collection
- Embedded Analytics
- Event Analytics
website: https://keen.io
---
