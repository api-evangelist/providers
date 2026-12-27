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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: smry-ai Agentic Access
  operation_count: 67
  slug: smry-ai-agentic-access
  summary_line: 67 operations · 37 acting
api_count: 3
apis:
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: What this credential can do right now, and the limits that apply to it.
  name: smry-ai Account API
  phrasing_intents:
  - id: getAccountCapabilities
    intent: Check my account plan and limits
    question: What plan tier am I on and what limits apply to my account?
  phrasing_ops: 1
  slug: smry-ai-account-api
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: Read any public URL. Extract the whole text, page through a token-budgeted window, or search it for just the passages that answer a question.
  name: smry-ai Articles API
  phrasing_intents:
  - id: extractArticle
    intent: Extract the full text of a web article
    question: How do I get the complete clean text of a web page for my own processing?
  - id: readArticle
    intent: Read an article within a token budget
    question: How do I read a long article a few tokens at a time with a cursor?
  - id: searchArticle
    intent: Find passages in an article matching a query
    question: Can I find specific passages in an article without loading the whole thing?
  phrasing_ops: 3
  slug: smry-ai-articles-api
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: Group followed sources, and give a group a plain-English filter that decides what belongs in it.
  name: smry-ai Collections API
  phrasing_intents:
  - id: listCollections
    intent: List my content collections
    question: Which collections have I saved for reading?
  - id: createCollection
    intent: Create a new collection
    question: How do I save a new collection of articles?
  - id: updateCollection
    intent: Rename or replace a collection's inputs
    question: How do I rename an existing collection?
  - id: deleteCollection
    intent: Delete a collection
    question: How do I delete a collection I no longer read?
  - id: previewFeedFilter
    intent: Preview a collection filter
    question: Can I test a filter on my feed before applying it?
  - id: applyFeedFilter
    intent: Apply a previously previewed feed filter
    question: How do I apply a feed filter I already previewed?
  phrasing_ops: 6
  slug: smry-ai-collections-api
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: Let smry hold the read position for a processing loop, so a stateless agent never has to store a cursor.
  name: smry-ai Consumers API
  phrasing_intents:
  - id: createFeedConsumer
    intent: Create a feed consumer
    question: How do I save a feed consumer that starts at the current high-water mark?
  - id: listFeedConsumers
    intent: List feed consumers with pending entries
    question: Which feed consumers have entries waiting for them?
  - id: ackFeedConsumer
    intent: Acknowledge a feed consumer batch
    question: How do I acknowledge a batch of feed changes I processed?
  - id: deleteFeedConsumer
    intent: Delete a feed consumer
    question: How do I remove a feed consumer's saved predicate and checkpoint?
  phrasing_ops: 4
  slug: smry-ai-consumers-api
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: Follow sources and read what arrives. Query entries, poll for changes, and apply selector-based writes with a dry run first.
  name: smry-ai Feeds API
  phrasing_intents:
  - id: countFeedViewMembership
    intent: Count entries in a feed view
    question: How many entries in a saved feed filter match my criteria?
  - id: listFeedViews
    intent: List saved feed filters
    question: Which saved feed filters have I saved?
  - id: createFeedView
    intent: Save a feed filter as a Collection
    question: How do I save a feed filter so I can reuse it?
  - id: updateFeedView
    intent: Update a saved feed collection
    question: How do I change the name or filter of a saved collection?
  - id: deleteFeedView
    intent: Delete a saved feed collection
    question: Can I delete a saved collection I no longer need?
  - id: queryFeedView
    intent: Read a saved feed collection
    question: What stories are in my saved collection?
  - id: mutateHighlightTags
    intent: Tag or untag a highlight
    question: How do I add tags to a highlight I highlighted?
  - id: queryFeeds
    intent: Read followed feeds
    question: What's new in the feeds I follow?
  phrasing_ops: 15
  slug: smry-ai-feeds-api
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: The account's saved items, notes, and highlights, plus reading history and the original files behind them.
  name: smry-ai Library API
  phrasing_intents:
  - id: listLibraryObjects
    intent: Search saved items, notes and highlights
    question: How do I find a saved highlight or standalone note in my library?
  - id: getLibraryObject
    intent: Read a saved item by its object ref
    question: How do I read a saved item when I only have its object reference?
  - id: listLibraryItems
    intent: Search and filter saved library items
    question: How do I find saved articles tagged with a particular keyword?
  - id: saveLibraryItem
    intent: Save a web article or upload a file to the library
    question: How do I save a link to my library so I can read it later?
  - id: bulkUpdateLibraryItems
    intent: Update many library items at once
    question: Can I move or tag a batch of saved items in one request?
  - id: getLibraryCounts
    intent: Count saved library items
    question: How many saved library items, articles and clips do I have?
  - id: getLibraryChanges
    intent: Sync library mutations and deletions
    question: How do I sync my library with every change made to it?
  - id: getLibraryItem
    intent: Read one saved library item and its text
    question: How do I read the full text of one saved library item?
  phrasing_ops: 14
  slug: smry-ai-library-api
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: Watch a page that publishes no feed. smry checks it on a schedule and turns each change into a feed entry.
  name: smry-ai Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Monitor a web page for changes
    question: How do I get a web page's changes pushed to my feed?
  phrasing_ops: 1
  slug: smry-ai-monitors-api
- baseURL: https://r.smry.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Credential-free, read-only retrieval of public source material.
  name: smry-ai Public reading API
  phrasing_intents:
  - id: readSandboxFixture
    intent: Read a deterministic reader fixture
    question: Can I test the reader contract without fetching a real source?
  - id: inspectSandboxFixture
    intent: Inspect the reader sandbox fixture
    question: Can I check the sandbox fixture without downloading its body?
  - id: readPublicSource
    intent: Read a public source as clean text
    question: How do I get clean text from a public article URL?
  - id: readPublicSourceFromJson
    intent: Read a public source from a JSON request
    question: Can I send a source URL and query in a JSON body instead of headers?
  - id: inspectPublicSource
    intent: Inspect a public source without fetching its body
    question: Can I check a public source's metadata without downloading the text?
  - id: readPublicSourcesBatch
    intent: Read several public sources in one batch
    question: Can I read multiple public sources in a single request?
  - id: createPublicSourceReadJob
    intent: Start an async read of a public source
    question: How do I read a large public source asynchronously?
  - id: getPublicSourceReadJob
    intent: Poll an async public source read job
    question: Is my async public source read finished?
  phrasing_ops: 8
  slug: smry-ai-public-reading-api
- baseURL: https://api.smry.ai
  baseurl_source: declared
  description: The Scouting API from smry-ai — 11 operation(s) for scouting.
  name: smry-ai Scouting API
  phrasing_intents:
  - id: postV1ScoutingTasks
    intent: Create a scouting task
    question: How do I create a new scouting task?
  - id: getV1ScoutingTasks
    intent: List my scouting tasks
    question: What scouting tasks have I created?
  - id: getV1ScoutingTasksByScoutId
    intent: Get a scouting task
    question: What is the status of one scout task?
  - id: patchV1ScoutingTasksByScoutId
    intent: Update a scouting task
    question: Can I edit the settings of an existing scout task?
  - id: deleteV1ScoutingTasksByScoutId
    intent: Delete a scouting task
    question: How do I delete a scout task I no longer need?
  - id: postV1ScoutingTasksByScoutIdDone
    intent: Mark a scouting task done
    question: How do I mark a scout task as completed?
  - id: postV1ScoutingTasksByScoutIdRestart
    intent: Restart a scouting task
    question: Can I restart a scout task that failed?
  - id: getV1ScoutingTasksByScoutIdUpdates
    intent: Get updates for a scouting task
    question: What changes has a scout task made since my last check?
  phrasing_ops: 15
  slug: smry-ai-scouting-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/smry-ai/capabilities/smry-ai-capability-edges.yml
  title: smry-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/smry-ai-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/smry-ai/integrations/smry-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smry-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/smry-ai/agentic-access/smry-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smry-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smry-ai/plans/smry-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smry-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smry-ai/rules/smry-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/smry-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/smry-ai/json-ld/smry-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smry-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/smry-ai/vocabulary/smry-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smry-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smry-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smry-ai/data-model/smry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smry-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/smry-ai/changelog/smry-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smry-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/smry-ai/authentication/smry-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smry-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smry-ai/scopes/smry-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smry-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/smry-ai/errors/smry-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smry-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smry-ai/conformance/smry-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smry-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smry-ai/llms/smry-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smry-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/smry-ai/a2a/smry-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/smry-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/smry-ai/mcp/smry-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/smry-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/smry-ai/mcp/smry-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smry-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smry-ai/well-known/smry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smry-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/smry-ai/hosts/smry-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smry-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/smry-ai/vendors/smry-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smry-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.smry.ai/
- group: start
  title: ''
  type: Login
  url: https://smry.ai/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://smry.ai/changelog
- group: auth
  href: https://artifacts.apis.io/smry-ai/security/smry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smry-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smry.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://smry.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.smry.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://smry.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://smry.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://smry.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smry.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smry.ai/privacy
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/smry-ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://smry.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://smry.ai/.well-known/skills/index.json
created: '2026-10-30'
description: smry is an AI‑powered news and RSS reader that aggregates articles, newsletters, podcasts, and other content into a single searchable library. Users can save items, ask the AI agent Remy questions about the content, and receive concise summaries with source citations. The service offers browser extensions, mobile apps, and integrations, and provides a developer API (https://api.smry.ai) for programmatic access to reading, summarization, and knowledge‑base features.
finops:
- has_sources: true
  method: derived
  name: smry-ai Finops
  primary_unit: ''
  service_category: ''
  slug: smry-ai-finops
  template: true
image: https://smry.ai/logo-mark.svg
json_schemas:
- name: ArticleDocument
  property_count: 15
  slug: smry-ai-article-document
- name: Article
  property_count: 17
  slug: smry-ai-article
- name: AsyncReadJob
  property_count: 8
  slug: smry-ai-async-read-job
- name: AsyncReadRequest
  property_count: 1
  slug: smry-ai-async-read-request
- name: BatchReadRequest
  property_count: 1
  slug: smry-ai-batch-read-request
- name: BatchReadResponse
  property_count: 2
  slug: smry-ai-batch-read-response
- name: FeedWhere
  property_count: 10
  slug: smry-ai-feed-where
- name: LibraryAsset
  property_count: 8
  slug: smry-ai-library-asset
- name: LibraryItem
  property_count: 23
  slug: smry-ai-library-item
- name: LibraryObjectSummary
  property_count: 9
  slug: smry-ai-library-object-summary
- name: PostReadRequest
  property_count: 5
  slug: smry-ai-post-read-request
jsonld:
- class_count: 14
  name: Smry Ai Context
  property_count: 92
  slug: smry-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.smry.ai requiring an API key.
  name: smry-ai MCP Server
  slug: smry-ai-mcp-yml
modified: '2026-10-30'
name: smry-ai
nav: Providers
network: true
overview: 'smry-ai publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Articles API, Collections API, and 6 more. Tagged areas include Artificial Intelligence, News, RSS, Summarization, and Productivity.


  The smry-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  smry-ai''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: smry-ai Plans Pricing
  plan_count: 5
  slug: smry-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: smry-ai Rate Limits
  slug: smry-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: smry-ai API Rules
  rule_count: 63
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 11
  slug: smry-ai-rules
scopes:
- name: smry-ai Scopes
  scope_count: 2
  slug: smry-ai-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 56.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.07
  coverage:
    artifact_dirs: 47
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 52.8
    discoverability: 90.0
    operational_transparency: 28.6
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/smry-ai/smry-ai-2026-11-03T143353.png
security:
- kind: authentication
  name: smry-ai Authentication
  slug: smry-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: smry-ai Domain Security
  slug: smry-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: smry
  slug: smry-ai-smry
  url: https://artifacts.apis.io/smry-ai/skills/smry-ai-smry.md
slug: smry-ai
tags:
- Artificial Intelligence
- News
- RSS
- Summarization
- Productivity
website: https://smry.ai/
---
