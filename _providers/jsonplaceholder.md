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
    openapi_examples: verified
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: JSONPlaceholder Agentic Access
  operation_count: 49
  slug: jsonplaceholder-agentic-access
  summary_line: 49 operations · 26 acting
api_count: 1
apis:
- baseURL: https://jsonplaceholder.typicode.com
  baseurl_source: spec
  conformant_ops: 4
  description: 100 sample photo albums owned by users
  name: JSONPlaceholder Albums API
  slug: jsonplaceholder-albums-api
- baseURL: https://jsonplaceholder.typicode.com
  baseurl_source: spec
  conformant_ops: 3
  description: 500 sample comments belonging to posts
  name: JSONPlaceholder Comments API
  slug: jsonplaceholder-comments-api
- baseURL: https://jsonplaceholder.typicode.com
  baseurl_source: spec
  conformant_ops: 3
  description: 5000 sample photos belonging to albums
  name: JSONPlaceholder Photos API
  slug: jsonplaceholder-photos-api
- baseURL: https://jsonplaceholder.typicode.com/
  baseurl_source: spec
  conformant_ops: 5
  description: 100 sample blog posts owned by users
  name: JSONPlaceholder Posts API
  slug: jsonplaceholder-posts-api
- baseURL: https://jsonplaceholder.typicode.com
  baseurl_source: spec
  conformant_ops: 5
  description: 10 sample users with profile, address, and company metadata
  name: JSONPlaceholder Users API
  slug: jsonplaceholder-users-api
- description: Fake data for testing and prototyping
  name: JSONPlaceholder
  slug: jsonplaceholder
- baseURL: https://jsonplaceholder.typicode.com
  baseurl_source: spec
  conformant_ops: 3
  description: 200 sample todo items owned by users
  name: JSONPlaceholder To Dos API
  slug: jsonplaceholder-to-dos-api
artifact_total: 65
collections:
- collection_type: open
  name: JSONPlaceholder REST Albums API
  slug: open-jsonplaceholder-albums-api
- collection_type: open
  name: JSONPlaceholder REST Albums Comments API
  slug: open-jsonplaceholder-comments-api
- collection_type: open
  name: JSONPlaceholder REST Albums Photos API
  slug: open-jsonplaceholder-photos-api
- collection_type: open
  name: JSONPlaceholder REST Albums Posts API
  slug: open-jsonplaceholder-posts-api
- collection_type: open
  name: JSONPlaceholder REST Albums Todos API
  slug: open-jsonplaceholder-todos-api
- collection_type: open
  name: JSONPlaceholder REST Albums Users API
  slug: open-jsonplaceholder-users-api
- collection_type: open
  name: JSONPlaceholder REST API
  slug: open-jsonplaceholder
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/typicode/jsonplaceholder/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/typicode/jsonplaceholder/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/jsonplaceholder/agentic-access/jsonplaceholder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jsonplaceholder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jsonplaceholder/security/jsonplaceholder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jsonplaceholder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jsonplaceholder.typicode.com
- group: start
  title: ''
  type: GettingStarted
  url: https://jsonplaceholder.typicode.com/guide/
- group: build
  title: JSONPlaceholder Source
  type: GitHubRepository
  url: https://github.com/typicode/jsonplaceholder
- group: build
  title: json-server (Engine)
  type: GitHubRepository
  url: https://github.com/typicode/json-server
- group: build
  title: lowdb (Storage)
  type: GitHubRepository
  url: https://github.com/typicode/lowdb
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/typicode
- group: company
  title: ''
  type: Blog
  url: https://blog.typicode.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/jsonplaceholder/plans/jsonplaceholder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jsonplaceholder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jsonplaceholder/rate-limits/jsonplaceholder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jsonplaceholder-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/jsonplaceholder/rules/jsonplaceholder-rules.yml
  title: ''
  type: SpectralRules
  url: rules/jsonplaceholder-rules.yml
- group: design
  href: https://artifacts.apis.io/jsonplaceholder/vocabulary/jsonplaceholder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jsonplaceholder-vocabulary.yml
- group: docs
  title: ''
  type: Documentation
  url: https://jsonplaceholder.typicode.com/guide/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/typicode
- group: commercial
  title: ''
  type: Pricing
  url: https://jsonplaceholder.typicode.com
- group: other
  title: ''
  type: X
  url: https://x.com/typicode
- group: commercial
  href: https://artifacts.apis.io/jsonplaceholder/finops/jsonplaceholder-finops.yml
  title: ''
  type: FinOps
  url: finops/jsonplaceholder-finops.yml
- group: company
  title: ''
  type: Website
  url: http://jsonplaceholder.typicode.com/
- group: commercial
  href: https://artifacts.apis.io/jsonplaceholder/data-license/jsonplaceholder-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jsonplaceholder-data-license.yml
created: '2026-05-28'
description: JSONPlaceholder is a free, no-auth fake REST API for prototyping, tutorials, and testing. It exposes six relational resources — posts, comments, albums, photos, todos, and users — over six standard REST routes per resource. All write operations (POST, PUT, PATCH, DELETE) are accepted and respond as if successful, but no changes are persisted. The service is built on the open-source json-server engine (also by typicode) and serves billions of requests per month with no rate limits or authentication.
examples:
- key_count: 3
  name: Create Post Request
  slug: create-post-request
- key_count: 4
  name: Create Post Response
  slug: create-post-response
- key_count: 3
  name: JSONPlaceholder Album Example
  slug: jsonplaceholder-album-example
- key_count: 5
  name: JSONPlaceholder Comment Example
  slug: jsonplaceholder-comment-example
- key_count: 5
  name: JSONPlaceholder Photo Example
  slug: jsonplaceholder-photo-example
- key_count: 4
  name: JSONPlaceholder Post Example
  slug: jsonplaceholder-post-example
- key_count: 4
  name: JSONPlaceholder Todo Example
  slug: jsonplaceholder-todo-example
- key_count: 8
  name: JSONPlaceholder User Example
  slug: jsonplaceholder-user-example
features:
- description: Posts, comments, albums, photos, todos, and users with realistic relationships between them (posts belong to users, comments belong to posts, etc.).
  name: Six Relational Resources
- description: GET, POST, PUT, PATCH, and DELETE methods are accepted on every resource — write operations simulate success without persisting changes.
  name: Full REST Surface
- description: Single-level nested access such as /posts/1/comments, /albums/1/photos, and /users/1/todos for relational queries.
  name: Nested Routes
- description: Basic query-string filtering on any resource field (e.g. /comments?postId=1, /posts?userId=1).
  name: Query Filtering
- description: Open to the public — no API keys, OAuth, or signup required. Use it in tutorials, sandboxes, and frontend demos freely.
  name: No Authentication
- description: The service does not publish or enforce documented rate limits and routinely serves about three billion requests per month.
  name: No Rate Limits
- description: All origins are allowed, making the service usable directly from browser-based applications without a proxy.
  name: CORS Enabled
- description: Served exclusively over HTTPS for safe inclusion in modern web tutorials and demos.
  name: HTTPS Only
finops:
- has_sources: false
  method: generated
  name: JSONPlaceholder Finops
  primary_unit: ''
  service_category: ''
  slug: jsonplaceholder-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jsonplaceholder.png
integrations:
- description: The open-source engine that powers JSONPlaceholder — runs the same fake REST API locally with a single command.
  name: json-server
- description: The tiny local JSON database that json-server uses for storage; ships from the same typicode org.
  name: lowdb
- description: Public collections wrap JSONPlaceholder for quick HTTP exploration and learning.
  name: Postman
- description: Frequently used as the default example endpoint in HTTP clients including Hoppscotch and Insomnia.
  name: Hoppscotch
- description: Often paired with MSW so frontend tests can intercept and stub JSONPlaceholder traffic deterministically.
  name: MSW (Mock Service Worker)
json_schemas:
- name: Album
  property_count: 3
  slug: jsonplaceholder-album
- name: Comment
  property_count: 5
  slug: jsonplaceholder-comment
- name: Photo
  property_count: 5
  slug: jsonplaceholder-photo
- name: Post
  property_count: 4
  slug: jsonplaceholder-post
- name: Todo
  property_count: 4
  slug: jsonplaceholder-todo
- name: User
  property_count: 8
  slug: jsonplaceholder-user
- name: Post
  property_count: 4
  slug: post
json_structures:
- name: JSONPlaceholder Album Structure
  property_count: 3
  slug: jsonplaceholder-album-structure
- name: JSONPlaceholder Comment Structure
  property_count: 5
  slug: jsonplaceholder-comment-structure
- name: JSONPlaceholder Photo Structure
  property_count: 5
  slug: jsonplaceholder-photo-structure
- name: JSONPlaceholder Post Structure
  property_count: 4
  slug: jsonplaceholder-post-structure
- name: JSONPlaceholder Todo Structure
  property_count: 4
  slug: jsonplaceholder-todo-structure
- name: JSONPlaceholder User Structure
  property_count: 8
  slug: jsonplaceholder-user-structure
jsonld:
- class_count: 1
  name: context Context
  property_count: 4
  slug: context
- class_count: 9
  name: Jsonplaceholder Context
  property_count: 26
  slug: jsonplaceholder-context
layout: provider
modified: '2026-08-08'
name: JSONPlaceholder
nav: Providers
network: true
overview: 'JSONPlaceholder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Albums API, Comments API, Photos API, and 4 more. Tagged areas include Development, Testing, Prototyping, Fake API, and Open Source.


  The JSONPlaceholder catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  JSONPlaceholder''s developer surface includes getting-started guide, engineering blog, documentation, pricing, and 19 more developer resources.'
plans:
- name: JSONPlaceholder Plans Pricing
  plan_count: 1
  slug: jsonplaceholder-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: JSONPlaceholder Rate Limits
  slug: jsonplaceholder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: JSONPlaceholder — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: jsonplaceholder-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: JSONPlaceholder API Rules
  rule_count: 34
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 18
  slug: jsonplaceholder-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: -2.67
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 35.2
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  open_source:
    applies: true
    score: 0.0
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 85.7
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jsonplaceholder/jsonplaceholder-2026-06-20T183819.png
security:
- kind: domain-security
  name: JSONPlaceholder Domain Security
  slug: jsonplaceholder-domain-security
  summary_line: TLSv1.3
slug: jsonplaceholder
solutions:
- description: For teams that need write persistence or offline development, install json-server, point it at a local db.json, and reproduce JSONPlaceholder routes verbatim.
  name: Local Mirror via json-server
- description: typicode operates an additional service (My JSON Server) that turns any GitHub-hosted db.json into a personal hosted fake REST API.
  name: My JSON Server
tags:
- Development
- Testing
- Prototyping
- Fake API
- Open Source
- REST
use_cases:
- description: Wire up React, Vue, Angular, or Svelte tutorials against a real HTTP endpoint without standing up a backend.
  name: Frontend Prototyping
- description: Exercise HTTP client libraries (fetch, axios, requests, OkHttp) against a stable public REST surface.
  name: API Client Testing
- description: Power coding tutorials, bootcamp exercises, and conference workshops that need a deterministic JSON API.
  name: Tutorial and Courseware
- description: Drive iOS and Android sample apps that demonstrate networking, list rendering, and CRUD flows.
  name: Mobile App Demos
- description: Smoke-test API generators, codegen tools, SDK builders, and OpenAPI tooling against a stable real-world API.
  name: Tooling QA
- description: Provide a no-signup HTTP API for hands-on workshops where participants cannot wait for credentials.
  name: Workshop Sandboxes
website: https://jsonplaceholder.typicode.com
---
