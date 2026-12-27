---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Pexafy Agentic Access
  operation_count: 37
  slug: pexafy-agentic-access
  summary_line: 37 operations · 8 acting
api_count: 2
apis:
- description: Hosted, OAuth-protected Model Context Protocol server that exposes the Pexafy Stock Photos API to LLM clients, as published under this name in the provider's apis.json (https://pexafy.com/.well-known/
  name: Pexafy Stock Photos MCP Server
  slug: pexafy-stock-photos-mcp-server
- baseURL: https://api.pexafy.com
  baseurl_source: declared
  description: Saved sets, owned by an API key. One resource group of the Pexafy Stock Photos API (the name the provider publishes in its apis.json and OpenAPI).
  name: Pexafy Collections API
  phrasing_intents:
  - id: listCollections
    intent: List collections (v2)
    question: Which saved albums do I have on Pexafy?
  - id: createCollection
    intent: Create a collection (v2)
    question: How do I create a new saved album?
  - id: getCollection
    intent: Get a collection (v2)
    question: What photos are in one of my collections?
  - id: deleteCollection
    intent: Delete a collection (v2)
    question: How do I delete a saved album?
  - id: addPhotoToCollection
    intent: Add a photo to a collection (legacy path)
    question: Can I add a photo to a collection using the older collection path?
  - id: removePhotoFromCollection
    intent: Remove a photo from a collection (v2)
    question: How do I take a photo out of a collection?
  - id: list_collections_api_v1_collections_get
    intent: List my saved photo collections
    question: Which photo albums do I have saved in my account, and how many photos does each hold?
  - id: create_collection_api_v1_collections_post
    intent: Create a saved photo album
    question: How do I save a new album of photos to my account?
  phrasing_ops: 12
  slug: pexafy-collections-api
- baseURL: https://api.pexafy.com
  baseurl_source: declared
  description: What the filters accept. One resource group of the Pexafy Stock Photos API (the name the provider publishes in its apis.json and OpenAPI).
  name: Pexafy Facets API
  phrasing_intents:
  - id: listColors
    intent: List the allowed colour filters
    question: Which colours can I filter photos by?
  - id: listSources
    intent: List the indexed photo libraries
    question: Which photo providers are indexed?
  - id: listOrientations
    intent: List the allowed orientations
    question: What orientations can I filter photos by?
  - id: listLicenses
    intent: List the allowed licence families
    question: Which licence families can I filter photos by?
  - id: suggestPhotographers
    intent: Autocomplete a photographer name
    question: How do I autocomplete a photographer's name as the user types?
  - id: getPhotographer
    intent: Look up a photographer's profiles
    question: How do I see all the profiles for one photographer?
  - id: facet_colors_api_v1_facets_colors_get
    intent: List dominant colours for filtering
    question: What dominant colours can I filter photos by?
  - id: facet_sources_api_v1_facets_sources_get
    intent: List photo provider sources
    question: Which photo providers are available in the library?
  phrasing_ops: 12
  slug: pexafy-facets-api
- baseURL: https://api.pexafy.com
  baseurl_source: declared
  description: One photo at a time. One resource group of the Pexafy Stock Photos API (the name the provider publishes in its apis.json and OpenAPI).
  name: Pexafy Photos API
  phrasing_intents:
  - id: getPhoto
    intent: Get a photo by its ID
    question: How do I fetch the full details of one photo by its photo ID?
  - id: getSimilarPhotos
    intent: Find photos that look like a given photo
    question: How do I find photos that look similar to a given image?
  - id: get_photo_api_v1_photos__photo_id__get
    intent: Get a photo with full details (v1)
    question: How do I get a photo's width, height and original source image URL?
  - id: photo_similar_api_v1_photos__photo_id__similar_get
    intent: Find similar photos (v1)
    question: How do I get a set of photos visually similar to a given one?
  phrasing_ops: 4
  slug: pexafy-photos-api
- baseURL: https://api.pexafy.com
  baseurl_source: declared
  description: Finding photos. One resource group of the Pexafy Stock Photos API (the name the provider publishes in its apis.json and OpenAPI).
  name: Pexafy Search API
  phrasing_intents:
  - id: searchPhotos
    intent: Search photos with a sentence
    question: How do I find photos of a scene described in words?
  - id: searchPhotosByImage
    intent: Search photos by image
    question: Can I upload a picture to find similar photos?
  - id: search_photos_api_v1_search_photos_get
    intent: Search photos with a sentence (v1)
    question: How do I search the photo library with natural language?
  - id: search_photos_by_image_api_v1_search_photos_post
    intent: Search photos by image (v1)
    question: How do I find photos similar to one I already have?
  phrasing_ops: 4
  slug: pexafy-search-api
- baseURL: https://api.pexafy.com
  baseurl_source: declared
  description: Quota counters. One resource group of the Pexafy Stock Photos API (the name the provider publishes in its apis.json and OpenAPI).
  name: Pexafy Usage API
  phrasing_intents:
  - id: get_usage_api_v1_usage_get
    intent: Check current month's API usage
    question: How many API requests have I used this month and how many are left?
  - id: get_daily_usage_api_v1_usage_daily_get
    intent: Get daily API usage over a period
    question: How many requests did I make each day over the last 30 days?
  - id: get_monthly_usage_api_v1_usage_monthly_get
    intent: Get monthly API usage history
    question: What has my total API request volume been each month over the last two years?
  - id: get_usage_by_key_api_v1_usage_by_key_get
    intent: Break down usage by API key
    question: Which of my API keys is responsible for the most requests?
  - id: getUsage
    intent: Check current period quota counters
    question: What do the current period's request counters say?
  phrasing_ops: 5
  slug: pexafy-usage-api
artifact_total: 46
common:
- group: auth
  title: ''
  type: Security
  url: https://pexafy.com/legal/security/
- group: auth
  href: https://artifacts.apis.io/pexafy/security/pexafy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pexafy-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/pexafy/finops/pexafy-finops.yml
  title: ''
  type: FinOps
  url: finops/pexafy-finops.yml
- group: design
  href: https://artifacts.apis.io/pexafy/rules/pexafy-rules.yml
  title: ''
  type: Spectral
  url: rules/pexafy-rules.yml
- group: design
  href: https://artifacts.apis.io/pexafy/json-ld/pexafy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pexafy-context.jsonld
- group: design
  href: https://artifacts.apis.io/pexafy/vocabulary/pexafy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pexafy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pexafy/llms/pexafy-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pexafy-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/pexafy/hosts/pexafy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pexafy-hosts.yml
- group: build
  href: https://artifacts.apis.io/pexafy/integrations/pexafy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pexafy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pexafy/vendors/pexafy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pexafy-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pexafy.com/pricing/
- group: other
  href: https://artifacts.apis.io/pexafy/capabilities/pexafy-capability-edges.yml
  title: Pexafy Business Capability Map
  type: CapabilityMap
  url: capabilities/pexafy-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.pexafy.com/
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.pexafy.com/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pexafy.com
- group: operate
  title: ''
  type: Support
  url: https://pexafy.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://pexafy.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://pexafy.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pexafy
- group: start
  title: ''
  type: Login
  url: https://pexafy.com/auth/login/
- group: agent
  href: https://artifacts.apis.io/pexafy/agentic-access/pexafy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pexafy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pexafy/security/pexafy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pexafy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pexafy/authentication/pexafy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pexafy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pexafy/scopes/pexafy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pexafy-scopes.yml
- group: agent
  href: https://artifacts.apis.io/pexafy/well-known/pexafy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pexafy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pexafy/llms/pexafy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pexafy-llms.txt
- group: agent
  href: https://artifacts.apis.io/pexafy/mcp/pexafy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pexafy-mcp.yml
- group: build
  href: https://artifacts.apis.io/pexafy/packages/pexafy-packages.yml
  title: ''
  type: Packages
  url: packages/pexafy-packages.yml
- group: build
  href: https://artifacts.apis.io/pexafy/packages/pexafy-packages.yml
  title: ''
  type: SDKs
  url: packages/pexafy-packages.yml
- group: build
  href: https://artifacts.apis.io/pexafy/cli/pexafy-cli.yml
  title: ''
  type: CLI
  url: cli/pexafy-cli.yml
- group: design
  href: https://artifacts.apis.io/pexafy/conventions/pexafy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pexafy-conventions.yml
- group: design
  href: https://artifacts.apis.io/pexafy/errors/pexafy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pexafy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pexafy/lifecycle/pexafy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pexafy-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/Pexafy/pexafy-openapi
- group: operate
  href: https://artifacts.apis.io/pexafy/changelog/pexafy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pexafy-changelog.yml
- group: design
  href: https://artifacts.apis.io/pexafy/conformance/pexafy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pexafy-conformance.yml
- group: design
  href: https://artifacts.apis.io/pexafy/data-model/pexafy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pexafy-data-model.yml
- group: other
  href: https://artifacts.apis.io/pexafy/overlays/pexafy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pexafy-api-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/pexafy/rate-limits/pexafy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pexafy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pexafy/plans/pexafy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pexafy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pexafy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pexafy/terms/pexafy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pexafy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pexafy/privacy/pexafy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pexafy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pexafy/eligibility/pexafy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pexafy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pexafy/ai-preferences/pexafy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pexafy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pexafy/data-license/pexafy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pexafy-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pexafy/pexafy-mcp
created: '2026-08-27'
description: Pexafy is a semantic (meaning-based) search engine over free-licence stock photography. One request queries nine free stock-photo libraries — Unsplash, Pexels, Pixabay, StockSnap, Picjumbo, Kaboompics, Burst, Skitterphoto and NegativeSpace, plus Wikimedia Commons since description 1.3.0 — and returns every photo in one normalised JSON schema with dimensions, dominant colour, orientation, photographer, licence and a ready-made attribution string. Queries are written as full sentences in any of 100+ languages and ranked by meaning rather than keyword overlap; an image can be posted instead of text to find visually similar photos, and results can be filtered by colour, orientation, licence, source, photographer or date. The API is self-serve — a key is issued immediately from the dashboard with no application review and no mandatory download-tracking callback — and the same catalogue is exposed to LLM clients through a hosted, OAuth-protected MCP server at mcp.pexafy.com.
finops:
- has_sources: true
  method: derived
  name: Pexafy Finops
  primary_unit: subscription
  service_category: ''
  slug: pexafy-finops
  template: false
image: https://pexafy.com/static/img/favicon.png
json_schemas:
- name: AddPhotoBody
  property_count: 4
  slug: pexafy-add-photo-body
- name: Body_search_photos_by_image_api_v1_search_photos_post
  property_count: 1
  slug: pexafy-body-search-photos-by-image-api-v1-search-photos-post
- name: CollectionCreateBody
  property_count: 3
  slug: pexafy-collection-create-body
- name: CollectionEnvelope
  property_count: 3
  slug: pexafy-collection-envelope
- name: CollectionInput
  property_count: 3
  slug: pexafy-collection-input
- name: CollectionListEnvelope
  property_count: 3
  slug: pexafy-collection-list-envelope
- name: CollectionResponse
  property_count: 4
  slug: pexafy-collection-response
- name: ColorsResponse
  property_count: 4
  slug: pexafy-colors-response
- name: DailyUsageResponse
  property_count: 4
  slug: pexafy-daily-usage-response
- name: LicensesResponse
  property_count: 4
  slug: pexafy-licenses-response
- name: MonthlyUsageResponse
  property_count: 4
  slug: pexafy-monthly-usage-response
- name: Orientation
  property_count: 0
  slug: pexafy-orientation
- name: OrientationsResponse
  property_count: 4
  slug: pexafy-orientations-response
- name: PhotoEnvelope
  property_count: 3
  slug: pexafy-photo-envelope
- name: PhotoListResponse
  property_count: 5
  slug: pexafy-photo-list-response
- name: PhotoResponse
  property_count: 4
  slug: pexafy-photo-response
- name: PhotographerEnvelope
  property_count: 3
  slug: pexafy-photographer-envelope
- name: PhotographerResponse
  property_count: 4
  slug: pexafy-photographer-response
- name: SearchEnvelope
  property_count: 4
  slug: pexafy-search-envelope
- name: Source
  property_count: 0
  slug: pexafy-source
- name: SourcesResponse
  property_count: 4
  slug: pexafy-sources-response
- name: UsageByKeyResponse
  property_count: 4
  slug: pexafy-usage-by-key-response
- name: UsageEnvelope
  property_count: 3
  slug: pexafy-usage-envelope
- name: UsageResponse
  property_count: 4
  slug: pexafy-usage-response
jsonld:
- class_count: 55
  name: Pexafy Context
  property_count: 69
  slug: pexafy-context
layout: provider
mcp_servers:
- description: 'Live MCP, gated: initialize returns 401 with an explicit OAuth prompt ("This MCP server needs to know who you are"). Present and auth-required, not absent. Verified 2026-08-31.'
  name: Pexafy MCP Server
  slug: mcp
modified: '2026-12-03'
name: Pexafy
nav: Providers
network: true
overview: 'Pexafy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Collections API, Facets API, Photos API, and 3 more. Tagged areas include Image, Photos, Stock Photos, Image Search, and Semantic Search.


  The Pexafy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pexafy''s developer surface includes pricing, support, engineering blog, authentication, CLI, changelog, and 41 more developer resources.'
plans:
- name: Pexafy Plans Pricing
  plan_count: 6
  slug: pexafy-plans-pricing
- name: Pexafy Price Estimates
  plan_count: 0
  slug: pexafy-price-estimates
random_paper: 13
rate_limits:
- limit_count: 7
  name: Pexafy Rate Limits
  slug: pexafy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Pexafy API Rules
  rule_count: 72
  severity_counts:
    error: 62
    hint: 0
    info: 6
    warn: 4
  slug: pexafy-rules
scopes:
- name: Pexafy Scopes
  scope_count: 2
  slug: pexafy-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 75.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.63
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 75.9
    developer_ergonomics: 73.8
    discoverability: 81.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pexafy/pexafy-2026-09-02T151126.png
security:
- kind: authentication
  name: Pexafy Authentication
  slug: pexafy-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Pexafy Domain Security
  slug: pexafy-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Pexafy Vulnerability Disclosure
  slug: pexafy-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: curate-a-pexafy-collection
  slug: pexafy-curate-a-collection
  url: https://artifacts.apis.io/pexafy/skills/pexafy-curate-a-collection.md
- name: find-a-usable-photo-with-pexafy
  slug: pexafy-find-a-usable-photo
  url: https://artifacts.apis.io/pexafy/skills/pexafy-find-a-usable-photo.md
- name: pace-a-pexafy-integration-against-its-quota
  slug: pexafy-pace-against-quota
  url: https://artifacts.apis.io/pexafy/skills/pexafy-pace-against-quota.md
- name: search-pexafy-by-image-and-refine
  slug: pexafy-visual-search-and-refine
  url: https://artifacts.apis.io/pexafy/skills/pexafy-visual-search-and-refine.md
slug: pexafy
tags:
- Image
- Photos
- Stock Photos
- Image Search
- Semantic Search
- Computer Vision
- Embeddings
- MCP
- Agent-Native
- Content Licensing
website: https://www.pexafy.com/
---
