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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hacker News Agentic Access
  operation_count: 10
  slug: hacker-news-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://hacker-news.firebaseio.com
  baseurl_source: declared
  description: Stories, comments, jobs, Ask HNs, polls, and pollopts.
  name: Hacker News Items API
  phrasing_intents:
  - id: getItem
    intent: Get a story, comment or job by ID
    question: How do I fetch a Hacker News story by its item ID?
  phrasing_ops: 1
  slug: hacker-news-items-api
- baseURL: https://hacker-news.firebaseio.com
  baseurl_source: declared
  conformant_ops: 0
  description: Top, new, best, ask, show, and job story lists.
  name: Hacker News Lists API
  phrasing_intents:
  - id: getTopStories
    intent: Get the top stories
    question: What are the most upvoted stories on Hacker News right now?
  - id: getNewStories
    intent: Get the newest stories
    question: What are the newest stories on Hacker News?
  - id: getBestStories
    intent: Get the best stories
    question: Which stories are ranked best on Hacker News?
  - id: getAskStories
    intent: Get Ask HN stories
    question: What are the latest Ask HN threads?
  - id: getShowStories
    intent: Get Show HN stories
    question: What are the latest Show HN threads?
  - id: getJobStories
    intent: Get job stories
    question: What jobs are posted on Hacker News?
  phrasing_ops: 6
  slug: hacker-news-lists-api
- baseURL: https://hacker-news.firebaseio.com
  baseurl_source: declared
  conformant_ops: 1
  description: Max item ID and recent updates.
  name: Hacker News Live API
  phrasing_intents:
  - id: getMaxItem
    intent: Get the highest item ID
    question: What is the largest item ID on Hacker News right now?
  - id: getUpdates
    intent: List recently changed items and profiles
    question: Which stories or comments have changed recently?
  phrasing_ops: 2
  slug: hacker-news-live-api
- baseURL: https://hacker-news.firebaseio.com
  baseurl_source: declared
  description: User profiles.
  name: Hacker News Users API
  phrasing_intents:
  - id: getUser
    intent: Get a Hacker News user profile
    question: What karma and submission history does a HN user have?
  phrasing_ops: 1
  slug: hacker-news-users-api
artifact_total: 18
collections:
- collection_type: open
  name: Hacker News Items API
  slug: open-hacker-news-items-api
- collection_type: open
  name: Hacker News Items Lists API
  slug: open-hacker-news-lists-api
- collection_type: open
  name: Hacker News Items Live API
  slug: open-hacker-news-live-api
- collection_type: open
  name: Hacker News Items Users API
  slug: open-hacker-news-users-api
- collection_type: open
  name: Hacker News API
  slug: open-hacker-news
common:
- group: design
  href: https://artifacts.apis.io/hacker-news/lifecycle/hacker-news-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hacker-news-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hacker-news/rules/hacker-news-rules.yml
  title: ''
  type: Spectral
  url: rules/hacker-news-rules.yml
- group: design
  href: https://artifacts.apis.io/hacker-news/json-ld/hacker-news-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hacker-news-context.jsonld
- group: design
  href: https://artifacts.apis.io/hacker-news/vocabulary/hacker-news-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hacker-news-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hacker-news/data-model/hacker-news-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hacker-news-data-model.yml
- group: design
  href: https://artifacts.apis.io/hacker-news/conformance/hacker-news-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hacker-news-conformance.yml
- group: other
  href: https://artifacts.apis.io/hacker-news/overlays/hacker-news-items-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hacker-news-items-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hacker-news/well-known/hacker-news-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hacker-news-well-known.yml
- group: other
  href: https://artifacts.apis.io/hacker-news/hosts/hacker-news-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hacker-news-hosts.yml
- group: build
  href: https://artifacts.apis.io/hacker-news/integrations/hacker-news-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hacker-news-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hacker-news/vendors/hacker-news-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hacker-news-vendors.yml
- group: build
  href: https://artifacts.apis.io/hacker-news/packages/hacker-news-packages.yml
  title: ''
  type: SDKs
  url: packages/hacker-news-packages.yml
- group: build
  href: https://artifacts.apis.io/hacker-news/packages/hacker-news-packages.yml
  title: ''
  type: Packages
  url: packages/hacker-news-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ycombinator.com/press
- group: other
  href: https://artifacts.apis.io/hacker-news/capabilities/hacker-news-capability-edges.yml
  title: Hacker News Business Capability Map
  type: CapabilityMap
  url: capabilities/hacker-news-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hacker-news/plans/hacker-news-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hacker-news-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hacker-news/rate-limits/hacker-news-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hacker-news-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hacker-news/finops/hacker-news-finops.yml
  title: ''
  type: FinOps
  url: finops/hacker-news-finops.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: agent
  href: https://artifacts.apis.io/hacker-news/agentic-access/hacker-news-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hacker-news-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hacker-news/security/hacker-news-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hacker-news-domain-security.yml
- group: company
  title: Hacker News Website
  type: Website
  url: https://news.ycombinator.com/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://github.com/HackerNews/API
- group: docs
  title: Community Guidelines
  type: Guidelines
  url: https://news.ycombinator.com/newsguidelines.html
- group: commercial
  title: Legal
  type: TermsOfService
  url: https://news.ycombinator.com/legal
- group: auth
  title: Security Policy
  type: Security
  url: https://news.ycombinator.com/security.html
- group: start
  title: Lists
  type: Portal
  url: https://news.ycombinator.com/lists
- group: other
  title: RSS Feed
  type: RSS
  url: https://news.ycombinator.com/rss
- group: company
  title: YC Blog
  type: Blog
  url: https://www.ycombinator.com/blog
- group: operate
  title: Ask HN
  type: Forums
  url: https://news.ycombinator.com/ask
- group: other
  title: Show HN
  type: Showcase
  url: https://news.ycombinator.com/show
- group: company
  title: Y Combinator
  type: About
  url: https://www.ycombinator.com/
coverage:
  checked: '2026-12-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.ycombinator.com/openapi.json
  - status: 404
    url: https://api.ycombinator.com/openapi.yaml
  - status: 404
    url: https://api.ycombinator.com/v1/openapi.json
  - status: 301
    url: https://api.ycombinator.com/api-docs
  - status: 404
    url: https://api.firebaseio.com/openapi.json
  - status: 401
    url: https://hacker-news.firebaseio.com/openapi.json
  - status: 404
    url: https://news.ycombinator.com/openapi.json
  - status: 404
    url: https://www.ycombinator.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-24'
description: Hacker News, operated by Y Combinator, is a leading technology news aggregation and discussion platform where developers, entrepreneurs, and tech enthusiasts share and discuss the latest developments in software, hardware, and startups. The public, read‑only API provides real‑time access to stories, comments, jobs, polls, and user profiles, enabling developers to build applications that surface Hacker News content, analyze trends, or integrate community discussions into their services. It is built on a Firebase backend and offers a simple, stable endpoint for retrieving the full HN dataset without authentication.
finops:
- has_sources: false
  method: generated
  name: Hacker News Finops
  primary_unit: request
  service_category: API
  slug: hacker-news-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hacker-news.png
json_schemas:
- name: Item
  property_count: 15
  slug: hacker-news-item
- name: User
  property_count: 6
  slug: hacker-news-user
jsonld:
- class_count: 2
  name: Hacker News Context
  property_count: 20
  slug: hacker-news-context
layout: provider
modified: '2026-05-19'
name: Hacker News
nav: Providers
network: true
overview: 'Hacker News publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Items API, Lists API, Live API, and 1 more. Tagged areas include Developer Community, Technology News, Y Combinator, News Aggregator, and Community Discussion.


  The Hacker News catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hacker News'' developer surface includes documentation, developer portal, engineering blog, and 29 more developer resources.'
plans:
- name: Hacker News Plans Pricing
  plan_count: 3
  slug: hacker-news-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Hacker News Rate Limits
  slug: hacker-news-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Hacker News API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: hacker-news-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 35.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.42
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hacker-news/hacker-news-2026-06-20T182448.png
security:
- kind: domain-security
  name: Hacker News Domain Security
  slug: hacker-news-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hacker-news
tags:
- Developer Community
- Technology News
- Y Combinator
- News Aggregator
- Community Discussion
- Startup Ecosystem
website: https://news.ycombinator.com/
---
