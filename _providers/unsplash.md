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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Unsplash Agentic Access
  operation_count: 29
  slug: unsplash-agentic-access
  summary_line: 29 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.unsplash.com
  baseurl_source: declared
  description: Photo collection management
  name: Unsplash Collections API
  phrasing_intents:
  - id: listCollections
    intent: List featured photo collections
    question: What featured collections are available to curate?
  - id: createCollection
    intent: Create a new photo collection
    question: How do I create a new collection of photos?
  - id: getCollection
    intent: Get a photo collection
    question: How do I look up one collection by ID?
  - id: updateCollection
    intent: Update a photo collection
    question: How do I rename or re-describe an existing collection?
  - id: deleteCollection
    intent: Delete a photo collection
    question: How do I delete a collection I no longer need?
  - id: getCollectionPhotos
    intent: List photos in a collection
    question: Which photos belong to a given collection?
  - id: addPhotoToCollection
    intent: Add a photo to a collection
    question: How do I add a photo to an existing collection?
  - id: removePhotoFromCollection
    intent: Remove a photo from a collection
    question: How do I take a photo out of a collection?
  phrasing_ops: 9
  slug: unsplash-collections-api
- baseURL: https://api.unsplash.com
  baseurl_source: declared
  description: Authenticated user operations
  name: Unsplash Current User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get my own profile
    question: How do I see the profile of the user I'm authenticated as?
  - id: updateCurrentUser
    intent: Update my own profile
    question: How do I change my own bio or location?
  phrasing_ops: 2
  slug: unsplash-current-user-api
- baseURL: https://api.unsplash.com
  baseurl_source: declared
  description: Photo browsing and management operations
  name: Unsplash Photos API
  phrasing_intents:
  - id: listPhotos
    intent: List editorial photos
    question: What's the latest editorial photo feed?
  - id: getPhoto
    intent: Get a photo by ID
    question: How do I fetch one photo from the editorial feed?
  - id: updatePhoto
    intent: Update a photo's metadata
    question: Can I change the description or tags on an editorial photo?
  - id: getRandomPhoto
    intent: Get random photos
    question: Can I get a random photo from a specific collection?
  - id: getPhotoStatistics
    intent: Get a photo's statistics
    question: How many downloads and likes has a photo had?
  - id: trackPhotoDownload
    intent: Track a photo download
    question: How do I track a user downloading an editorial photo?
  phrasing_ops: 6
  slug: unsplash-photos-api
- baseURL: https://api.unsplash.com
  baseurl_source: declared
  description: Search photos, collections, and users
  name: Unsplash Search API
  phrasing_intents:
  - id: searchPhotos
    intent: Search photos by keyword
    question: How do I find photos of a given subject?
  - id: searchCollections
    intent: Search collections by keyword
    question: How do I find collections about a topic?
  - id: searchUsers
    intent: Search users by keyword
    question: How do I find photographers by name?
  phrasing_ops: 3
  slug: unsplash-search-api
- baseURL: https://api.unsplash.com
  baseurl_source: declared
  description: Platform statistics
  name: Unsplash Stats API
  phrasing_intents:
  - id: getStatsTotals
    intent: Get overall platform statistics
    question: How many photos and downloads has Unsplash had in total?
  - id: getStatsMonth
    intent: Get this month's platform statistics
    question: How many downloads did Unsplash get this month?
  phrasing_ops: 2
  slug: unsplash-stats-api
- baseURL: https://api.unsplash.com
  baseurl_source: declared
  description: Editorial topic operations
  name: Unsplash Topics API
  phrasing_intents:
  - id: listTopics
    intent: List editorial topics
    question: What editorial topics are available on Unsplash?
  - id: getTopic
    intent: Get an editorial topic
    question: How do I look up one editorial topic by slug?
  - id: getTopicPhotos
    intent: List photos in an editorial topic
    question: Which photos belong to a given editorial topic?
  phrasing_ops: 3
  slug: unsplash-topics-api
- baseURL: https://api.unsplash.com
  baseurl_source: declared
  description: User profile operations
  name: Unsplash Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user's public profile
    question: What public details are available for a photographer on Unsplash?
  - id: listUserPhotos
    intent: List a user's uploaded photos
    question: Which photos has a particular photographer uploaded?
  - id: listUserCollections
    intent: List a user's collections
    question: What collections has a photographer created?
  - id: getUserStatistics
    intent: Get a user's account statistics
    question: How many downloads, views and likes has a photographer's account received?
  phrasing_ops: 4
  slug: unsplash-users-api
artifact_total: 33
collections:
- collection_type: open
  name: Unsplash Collections API
  slug: open-unsplash-collections-api
- collection_type: open
  name: Unsplash Collections Current User API
  slug: open-unsplash-current-user-api
- collection_type: open
  name: Unsplash Collections Photos API
  slug: open-unsplash-photos-api
- collection_type: open
  name: Unsplash Collections Search API
  slug: open-unsplash-search-api
- collection_type: open
  name: Unsplash Collections Stats API
  slug: open-unsplash-stats-api
- collection_type: open
  name: Unsplash Collections Topics API
  slug: open-unsplash-topics-api
- collection_type: open
  name: Unsplash Collections Users API
  slug: open-unsplash-users-api
- collection_type: open
  name: Unsplash API
  slug: open-unsplash
common:
- group: design
  href: https://artifacts.apis.io/unsplash/rules/unsplash-rules.yml
  title: ''
  type: Spectral
  url: rules/unsplash-rules.yml
- group: design
  href: https://artifacts.apis.io/unsplash/rules/unsplash-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unsplash-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unsplash/json-ld/unsplash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unsplash-context.jsonld
- group: design
  href: https://artifacts.apis.io/unsplash/vocabulary/unsplash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unsplash-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unsplash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unsplash/data-model/unsplash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unsplash-data-model.yml
- group: auth
  href: https://artifacts.apis.io/unsplash/security/unsplash-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/unsplash-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/unsplash/errors/unsplash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unsplash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unsplash/conformance/unsplash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unsplash-conformance.yml
- group: other
  href: https://artifacts.apis.io/unsplash/overlays/unsplash-collections-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unsplash-collections-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unsplash/llms/unsplash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unsplash-llms.txt
- group: agent
  href: https://artifacts.apis.io/unsplash/mcp/unsplash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unsplash-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unsplash/well-known/unsplash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unsplash-well-known.yml
- group: other
  href: https://artifacts.apis.io/unsplash/hosts/unsplash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unsplash-hosts.yml
- group: build
  href: https://artifacts.apis.io/unsplash/integrations/unsplash-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/unsplash-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unsplash/vendors/unsplash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unsplash-vendors.yml
- group: build
  href: https://artifacts.apis.io/unsplash/packages/unsplash-packages.yml
  title: ''
  type: SDKs
  url: packages/unsplash-packages.yml
- group: build
  href: https://artifacts.apis.io/unsplash/packages/unsplash-packages.yml
  title: ''
  type: Packages
  url: packages/unsplash-packages.yml
- group: other
  href: https://artifacts.apis.io/unsplash/capabilities/unsplash-capability-edges.yml
  title: Unsplash Business Capability Map
  type: CapabilityMap
  url: capabilities/unsplash-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unsplash/overview
- group: commercial
  href: https://artifacts.apis.io/unsplash/plans/unsplash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unsplash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unsplash/rate-limits/unsplash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unsplash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unsplash/finops/unsplash-finops.yml
  title: ''
  type: FinOps
  url: finops/unsplash-finops.yml
- group: agent
  href: https://artifacts.apis.io/unsplash/agentic-access/unsplash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unsplash-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unsplash/security/unsplash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unsplash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unsplash/security/unsplash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unsplash-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unsplash/authentication/unsplash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unsplash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unsplash/scopes/unsplash-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unsplash-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unsplash
- group: company
  title: ''
  type: Website
  url: https://unsplash.com
- group: docs
  title: ''
  type: Documentation
  url: https://unsplash.com/documentation
- group: other
  title: ''
  type: Developers
  url: https://unsplash.com/developers
- group: docs
  title: ''
  type: Guidelines
  url: https://help.unsplash.com/en/articles/2511245-unsplash-api-guidelines
- group: build
  title: ''
  type: GitHub
  url: https://github.com/unsplash
- group: operate
  title: ''
  type: ChangeLog
  url: https://unsplash.com/documentation/changelog
- group: company
  title: ''
  type: Blog
  url: https://unsplash.com/blog/rss/
created: '2024-11-13'
description: Unsplash is a platform providing the world's largest collection of high-quality, freely usable photographs. The Unsplash API gives developers programmatic access to search, browse, and retrieve photos, collections, topics, and user profiles. Photos are provided under the Unsplash License. Authentication uses Client-ID for public access or OAuth 2.0 for user-delegated operations.
examples:
- key_count: 2
  name: Unsplash Get Random Photo Example
  slug: unsplash-get-random-photo-example
- key_count: 2
  name: Unsplash Search Photos Example
  slug: unsplash-search-photos-example
finops:
- has_sources: false
  method: generated
  name: Unsplash Finops
  primary_unit: request
  service_category: API
  slug: unsplash-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unsplash.png
json_schemas:
- name: Unsplash Photo
  property_count: 20
  slug: unsplash-photo
json_structures:
- name: Unsplash Photo Structure
  property_count: 0
  slug: unsplash-photo-structure
jsonld:
- class_count: 11
  name: Unsplash Context
  property_count: 42
  slug: unsplash-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.unsplash.com over HTTP.
  name: Unsplash MCP Server
  slug: unsplash
modified: '2026-05-19'
name: Unsplash
nav: Providers
network: true
overview: 'Unsplash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Collections API, Current User API, Photos API, and 4 more. Tagged areas include Photos, Image, Photography, Stock Photos, and Creative.


  The Unsplash catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Unsplash''s developer surface includes authentication, documentation, GitHub presence, changelog, engineering blog, and 31 more developer resources.'
plans:
- name: Unsplash Plans Pricing
  plan_count: 3
  slug: unsplash-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Unsplash Rate Limits
  slug: unsplash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unsplash — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: unsplash-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Unsplash API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: unsplash-rules
scopes:
- name: Unsplash Scopes
  scope_count: 8
  slug: unsplash-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.2
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.9
    catalog_earned_first_party: 0.0
    catalog_gap: 51.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 73.6
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unsplash/unsplash-2026-08-17T082634.png
security:
- kind: authentication
  name: Unsplash Authentication
  slug: unsplash-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Unsplash Domain Security
  slug: unsplash-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unsplash Vulnerability Disclosure
  slug: unsplash-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: list-photos
  slug: unsplash-list-photos
  url: https://artifacts.apis.io/unsplash/skills/unsplash-list-photos.md
- name: search-photos
  slug: unsplash-search-photos
  url: https://artifacts.apis.io/unsplash/skills/unsplash-search-photos.md
slug: unsplash
tags:
- Photos
- Image
- Photography
- Stock Photos
- Creative
- Open Source
- Media
website: https://unsplash.com
---
