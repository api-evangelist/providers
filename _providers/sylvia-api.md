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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Live API from Sylvia API — 1 operation(s) for live.
  name: Sylvia API Live API
  phrasing_intents:
  - id: getLiveComments
    intent: Stream real-time Reddit comments
    question: How do I get real-time comments from Reddit as a live stream?
  - id: getSubredditLiveComments
    intent: Stream a subreddit's live comments
    question: How do I get real-time comments for a single subreddit?
  - id: getGlobalLiveComments
    intent: Stream all of Reddit's live comments
    question: Can I get a live firehose of every comment on Reddit?
  phrasing_ops: 3
  slug: sylvia-api-live-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Subreddits API from Sylvia API — 2 operation(s) for subreddits.
  name: Sylvia API Subreddits API
  phrasing_intents:
  - id: getSubreddit
    intent: Get a subreddit's metadata
    question: How many subscribers does a subreddit have and what are its rules?
  - id: getSubredditPosts
    intent: List recent posts from a subreddit
    question: What are the latest posts in a subreddit?
  - id: getSubredditAbout
    intent: Get a subreddit's info
    question: How many members does a subreddit have and when was it created?
  - id: getSubredditRules
    intent: List a subreddit's rules
    question: What are the rules of a subreddit?
  - id: getRedditRBySubredditBySort
    intent: List a subreddit's posts sorted
    question: How do I see the controversial posts in a subreddit?
  - id: getSubredditSticky
    intent: List a subreddit's sticky posts
    question: Which posts are stickied on a subreddit?
  - id: getSubredditWikiPages
    intent: List a subreddit's wiki pages
    question: What wiki pages exist on a subreddit?
  - id: getSubredditWikiPage
    intent: Get a subreddit wiki page
    question: What does a specific subreddit wiki page say?
  phrasing_ops: 8
  slug: sylvia-api-subreddits-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Users API from Sylvia API — 3 operation(s) for users.
  name: Sylvia API Users API
  phrasing_intents:
  - id: getUser
    intent: Get a Reddit user's profile
    question: How do I see a Reddit user's karma, avatar and bio?
  - id: getUserPosts
    intent: List a user's submitted posts
    question: What has a user posted on Reddit?
  - id: getUserComments
    intent: List a user's comments
    question: What has a user commented on Reddit?
  - id: getUserAbout
    intent: Get a user's profile metadata
    question: How old is a Reddit user's account?
  - id: getUserContent
    intent: Browse a Reddit user's posts, comments or overview
    question: Where can I see a Reddit user's posts and comments together in one feed?
  phrasing_ops: 5
  slug: sylvia-api-users-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Account API from Sylvia API — 5 operation(s) for account.
  name: Sylvia API Account API
  phrasing_intents:
  - id: getAccountProfile
    intent: Get my account profile
    question: What profile details are stored for my account?
  - id: getRecentRequests
    intent: List my recent requests
    question: What requests has my account made recently?
  - id: getUsageHistory
    intent: Get my per-day usage history
    question: How much has my account used the API each day?
  - id: listFormats
    intent: List available response formats
    question: Which response formats can I choose from?
  - id: setDefaultFormat
    intent: Set my default response format
    question: How do I choose a default format for my responses?
  phrasing_ops: 5
  slug: sylvia-api-account-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Billing API from Sylvia API — 2 operation(s) for billing.
  name: Sylvia API Billing API
  phrasing_intents:
  - id: createPayment
    intent: Create a crypto deposit payment
    question: How do I deposit crypto to pay for a service?
  - id: getPaymentStatus
    intent: Check a payment's status
    question: Has my payment been processed yet?
  phrasing_ops: 2
  slug: sylvia-api-billing-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Discovery API from Sylvia API — 3 operation(s) for discovery.
  name: Sylvia API Discovery API
  phrasing_intents:
  - id: browseSubreddits
    intent: Browse subreddits in a category
    question: Which popular subreddits exist on Reddit?
  - id: searchSubreddits
    intent: Search subreddits by name or description
    question: How do I find a subreddit by its name or description?
  - id: autocompleteSubreddit
    intent: Autocomplete subreddit names
    question: How do I suggest subreddit names as I type?
  phrasing_ops: 3
  slug: sylvia-api-discovery-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Domains API from Sylvia API — 2 operation(s) for domains.
  name: Sylvia API Domains API
  phrasing_intents:
  - id: getDomainPosts
    intent: List posts that link to a domain
    question: Which Reddit posts link to a particular website?
  - id: getDomainPostsDefault
    intent: List posts linking to a domain (default sort)
    question: What posts mention a domain when I don't pick a sort order?
  phrasing_ops: 2
  slug: sylvia-api-domains-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Health API from Sylvia API — 1 operation(s) for health.
  name: Sylvia API Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the Reddit data API health
    question: Is the Reddit data API up and responding?
  phrasing_ops: 1
  slug: sylvia-api-health-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Keys API from Sylvia API — 2 operation(s) for keys.
  name: Sylvia API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I disable an API key I no longer use?
  phrasing_ops: 3
  slug: sylvia-api-keys-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Posts & Comments API from Sylvia API — 6 operation(s) for posts & comments.
  name: Sylvia API Posts & Comments API
  phrasing_intents:
  - id: getSubmissionByUrl
    intent: Fetch a Reddit post by URL
    question: How do I get the full post from a Reddit permalink?
  - id: getCommentByUrl
    intent: Fetch a Reddit comment by URL
    question: How do I retrieve a single comment from its permalink?
  - id: getFullThread
    intent: Get a post with its full comment thread
    question: How do I get a post together with every comment and its replies?
  - id: getDuplicates
    intent: Find crosspost duplicates of a post
    question: Which other posts crosspost the same submission?
  - id: getMoreChildren
    intent: Expand truncated comment stubs
    question: How do I load the replies hidden behind 'more' stubs?
  - id: getByIds
    intent: Fetch posts, comments or subreddits by fullname
    question: How do I fetch several Reddit items by their fullnames at once?
  phrasing_ops: 6
  slug: sylvia-api-posts-comments-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Search API from Sylvia API — 1 operation(s) for search.
  name: Sylvia API Search API
  phrasing_intents:
  - id: searchReddit
    intent: Search Reddit posts globally
    question: How do I search Reddit posts with a keyword?
  phrasing_ops: 1
  slug: sylvia-api-search-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Templates API from Sylvia API — 2 operation(s) for templates.
  name: Sylvia API Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List custom templates
    question: Which custom templates have I saved?
  - id: createTemplate
    intent: Create a custom template
    question: How do I save a custom template with a schema?
  - id: deleteTemplate
    intent: Delete a custom template
    question: How do I delete a custom template?
  phrasing_ops: 3
  slug: sylvia-api-templates-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Comments API from Sylvia API — 2 operation(s) for comments.
  name: Sylvia API Comments API
  phrasing_intents:
  - id: searchComments
    intent: Search Reddit comments
    question: How do I find comments mentioning a product on Reddit?
  - id: getComment
    intent: Get a single Reddit comment
    question: How do I fetch one Reddit comment by its ID?
  phrasing_ops: 2
  slug: sylvia-api-comments-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Datasets API from Sylvia API — 1 operation(s) for datasets.
  name: Sylvia API Datasets API
  phrasing_intents:
  - id: listTorrents
    intent: List available dataset torrents
    question: Which historical Reddit dataset dumps are available to download?
  phrasing_ops: 1
  slug: sylvia-api-datasets-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Posts API from Sylvia API — 2 operation(s) for posts.
  name: Sylvia API Posts API
  phrasing_intents:
  - id: searchPosts
    intent: Search Reddit posts
    question: How do I find Reddit posts about a given topic?
  - id: getPost
    intent: Get a Reddit post by ID
    question: How do I fetch one Reddit post by its full ID?
  phrasing_ops: 2
  slug: sylvia-api-posts-api
- baseURL: https://api.sylvia-api.com/v1
  baseurl_source: declared
  description: The Usage API from Sylvia API — 1 operation(s) for usage.
  name: Sylvia API Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get usage and billing info
    question: How much of my free credit have I used?
  phrasing_ops: 1
  slug: sylvia-api-usage-api
artifact_total: 25
collections:
- collection_type: postman
  name: Sylvia API
  slug: postman-sylvia-api
common:
- group: auth
  href: https://artifacts.apis.io/sylvia-api/security/sylvia-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sylvia-api-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sylvia-api/capabilities/sylvia-api-capability-edges.yml
  title: Sylvia API Business Capability Map
  type: CapabilityMap
  url: capabilities/sylvia-api-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://sylvia-api.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://sylvia-api.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/sylvia-api/authentication/sylvia-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sylvia-api-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sylvia-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sylvia-api.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://sylvia-api.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://sylvia-api.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/sylvia-api/plans/sylvia-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sylvia-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sylvia-api/rate-limits/sylvia-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sylvia-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sylvia-api/finops/sylvia-api-finops.yml
  title: ''
  type: FinOps
  url: finops/sylvia-api-finops.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://sylvia-api.instatus.com/
- group: design
  href: https://artifacts.apis.io/sylvia-api/lifecycle/sylvia-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sylvia-api-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://sylvia-api.com/changelog/
- group: auth
  title: ''
  type: Security
  url: https://sylvia-api.com/security/
- group: auth
  href: https://artifacts.apis.io/sylvia-api/well-known/sylvia-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sylvia-api-security.txt
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://sylvia-api.com/.well-known/security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sylvia-api.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://sylvia-api.com/blog/
- group: build
  title: ''
  type: SDK
  url: https://sylvia-api.com/sdk/
- group: build
  title: ''
  type: Packages
  url: https://pypi.org/project/sylvia-api/
- group: agent
  title: ''
  type: MCPServer
  url: https://api.sylvia-api.com/mcp
- group: other
  href: https://artifacts.apis.io/sylvia-api/a2a/sylvia-api-agent-card.json
  title: ''
  type: AgentCard
  url: a2a/sylvia-api-agent-card.json
- group: other
  href: https://artifacts.apis.io/sylvia-api/well-known/sylvia-api-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/sylvia-api-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/sylvia-api/well-known/sylvia-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sylvia-api-well-known.yml
- group: other
  title: ''
  type: APIsJSON
  url: https://sylvia-api.com/apis.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://sylvia-api.com/openapi.json
- group: agent
  href: https://artifacts.apis.io/sylvia-api/agentic-access/sylvia-api-agentic-access-contract.json
  title: ''
  type: AgenticAccess
  url: agentic-access/sylvia-api-agentic-access-contract.json
- group: build
  href: https://artifacts.apis.io/sylvia-api/postman/sylvia-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/sylvia-api.postman_collection.json
- group: design
  href: https://artifacts.apis.io/sylvia-api/conformance/sylvia-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sylvia-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sylvia-api/conformance/sylvia-api-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sylvia-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/sylvia-api/overlays/sylvia-api-overlay.json
  title: ''
  type: Overlay
  url: overlays/sylvia-api-overlay.json
- group: operate
  href: https://artifacts.apis.io/sylvia-api/lifecycle/sylvia-api-deprecation.md
  title: ''
  type: Deprecation
  url: lifecycle/sylvia-api-deprecation.md
- group: agent
  href: https://artifacts.apis.io/sylvia-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sylvia-api/errors/sylvia-api-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sylvia-api-error-codes.yml
- group: other
  href: https://artifacts.apis.io/sylvia-api/privacy/sylvia-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sylvia-api-privacy-policy.yml
created: '2026-08-04'
description: 'Sylvia API is a third-party Reddit data API that serves Reddit content as JSON — posts, comments with full recursive threads, subreddit and user surfaces, global search, and a live comment stream. Thirty-six operations across twelve tags cover the read surface (posts, comments, subreddits, users, search, domains, discovery and live feeds) plus account self-service: API key issue and revoke, response-format templates, usage history and crypto billing. Authentication is an API key for data endpoints and a separate account token for account operations. It occupies the gap left by Pushshift, giving researchers and developers queryable Reddit history without going through OAuth on the first-party API.'
finops:
- has_sources: true
  method: searched
  name: Sylvia API Finops
  primary_unit: ''
  service_category: ''
  slug: sylvia-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sylvia-api.png
layout: provider
mcp_servers:
- description: ''
  name: Sylvia API MCP Server
  slug: mcp
modified: '2026-08-20'
name: Sylvia API
nav: Providers
network: true
overview: 'Sylvia API publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Live API, Subreddits API, Users API, and 13 more. Tagged areas include Reddit, Social, Data, Search, and Comments.


  The Sylvia API catalog on APIs.io includes 1 Spectral governance ruleset.


  Sylvia API''s developer surface includes authentication, documentation, API reference, pricing, changelog, engineering blog, SDKs, and 30 more developer resources.'
plans:
- name: Sylvia API Plans Pricing
  plan_count: 7
  slug: sylvia-api-plans-pricing
- name: Sylvia API Price Estimates
  plan_count: 0
  slug: sylvia-api-price-estimates
random_paper: 23
rate_limits:
- limit_count: 0
  name: Sylvia API Rate Limits
  slug: sylvia-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Sylvia API API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: sylvia-api-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 30.0
    contract_quality: 60.1
    developer_ergonomics: 48.4
    discoverability: 83.3
    operational_transparency: 26.2
  previous_composite: 51.9
  provenance:
    conformance: unknown
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 56.3
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sylvia-api/sylvia-api-2026-09-02T161619.png
security:
- kind: authentication
  name: Sylvia API Authentication
  slug: sylvia-api-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sylvia API Domain Security
  slug: sylvia-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sylvia-api
tags:
- Reddit
- Social
- Data
- Search
- Comments
- Research
- Content
- Datasets
- A2A
website: https://sylvia-api.com/
---
