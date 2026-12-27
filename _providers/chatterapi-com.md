---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: chatterapi-com Agentic Access
  operation_count: 42
  slug: chatterapi-com-agentic-access
  summary_line: 42 operations · 5 acting
api_count: 1
apis:
- baseURL: https://chatterapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: Account, usage, health and the generic run alias.
  name: chatterapi-com Account API
  phrasing_intents:
  - id: run_tool
    intent: Run a tool by id
    question: How do I run a Reddit or X tool by its id?
  - id: account
    intent: Check my account and balance
    question: How many credits do I have left on my key?
  - id: usage
    intent: See my daily credit usage
    question: How many credits have I spent each day?
  - id: health
    intent: Check the API server status
    question: Is the ChatterAPI server up?
  phrasing_ops: 4
  slug: chatterapi-com-account-api
- baseURL: https://chatterapi.com
  baseurl_source: declared
  description: Tools that search Reddit and X together.
  name: chatterapi-com Everywhere API
  phrasing_intents:
  - id: everywhere_search
    intent: Search Reddit and X for a keyword
    question: Can I search a keyword across both Reddit and X in one call?
  - id: everywhere_leads
    intent: Find people asking for recommendations
    question: Who on Reddit and X is asking for a tool like mine?
  - id: everywhere_mentions
    intent: Find mentions of a brand across Reddit and X
    question: Where is my brand mentioned on Reddit and X?
  phrasing_ops: 3
  slug: chatterapi-com-everywhere-api
- baseURL: https://chatterapi.com
  baseurl_source: declared
  description: Reddit read tools.
  name: chatterapi-com Reddit API
  phrasing_intents:
  - id: reddit_search
    intent: Search Reddit posts by keyword
    question: How do I find Reddit posts that mention my product or its competitors?
  - id: reddit_nsfw_search
    intent: Search adult Reddit posts
    question: How do I find NSFW Reddit posts about a topic?
  - id: reddit_search_comments
    intent: Search Reddit comments by keyword
    question: Where are people actually recommending or complaining about tools on Reddit?
  - id: reddit_search_media
    intent: Find Reddit image, video and gallery posts
    question: How do I find Reddit image or video posts about a topic?
  - id: reddit_scrape
    intent: Fetch one Reddit post by id or URL
    question: How do I get the full text of a single Reddit post?
  - id: reddit_thread
    intent: Get a Reddit post with its comments
    question: How do I get a Reddit post together with all of its comments?
  - id: reddit_communities
    intent: Find subreddits about a topic
    question: What subreddits exist around a given topic?
  - id: reddit_nsfw_communities
    intent: Find adult subreddits on Reddit
    question: Which of the subreddits about a topic are for adults?
  phrasing_ops: 17
  slug: chatterapi-com-reddit-api
- baseURL: https://chatterapi.com
  baseurl_source: declared
  description: X read tools.
  name: chatterapi-com X API
  phrasing_intents:
  - id: x_user
    intent: Look up an X account by handle
    question: How do I see the bio, follower count and verification status of an X account?
  - id: x_follow_check
    intent: Check whether one X account follows another
    question: Does account A follow account B, and can I DM account B from account A?
  - id: x_user_search
    intent: Search X accounts by keyword in name or bio
    question: How do I find X accounts whose name or bio matches a keyword?
  - id: x_followers
    intent: Export the followers of an X account
    question: How do I get a list of every follower of an X account?
  - id: x_following
    intent: List the accounts an X user follows
    question: Which accounts does a given X user follow?
  - id: x_verified_followers
    intent: Export only the verified followers of an X account
    question: How do I get just the blue-check followers of an X account?
  - id: x_tweets
    intent: Get an X account's recent tweets
    question: How do I scrape the recent tweets of an X account?
  - id: x_mentions
    intent: Get tweets that mention an X handle
    question: How do I monitor when someone mentions an X handle in a tweet?
  phrasing_ops: 18
  slug: chatterapi-com-x-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/chatterapi-com/capabilities/chatterapi-com-capability-edges.yml
  title: chatterapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/chatterapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chatterapi-com/agentic-access/chatterapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chatterapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chatterapi-com/rate-limits/chatterapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatterapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chatterapi-com/plans/chatterapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatterapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/rules/chatterapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/chatterapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/json-ld/chatterapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chatterapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/chatterapi-com/vocabulary/chatterapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chatterapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chatterapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/data-model/chatterapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chatterapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/conventions/chatterapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chatterapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/conventions/chatterapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatterapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chatterapi-com/authentication/chatterapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatterapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/lifecycle/chatterapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatterapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/errors/chatterapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatterapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chatterapi-com/conformance/chatterapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatterapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chatterapi-com/llms/chatterapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatterapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/chatterapi-com/mcp/chatterapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chatterapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chatterapi-com/mcp/chatterapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chatterapi-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/chatterapi-com/hosts/chatterapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatterapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chatterapi-com/vendors/chatterapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatterapi-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://chatterapi.com/status
- group: start
  title: ''
  type: Login
  url: https://chatterapi.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://chatterapi.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://chatterapi.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://chatterapi.com/docs/endpoints
- group: auth
  href: https://artifacts.apis.io/chatterapi-com/security/chatterapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatterapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatterapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://chatterapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://chatterapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://chatterapi.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatterapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatterapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/chatterapi-com/terms/chatterapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatterapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatterapi-com/privacy/chatterapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatterapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatterapi-com/eligibility/chatterapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatterapi-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chatterapi-com/data-license/chatterapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chatterapi-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://chatterapi.com/openapi.json
  - status: null
    url: https://api.chatterapi.com/openapi.json
  - status: 401
    url: https://chatterapi.com/mcp
  - status: 401
    url: https://api.chatterapi.com/mcp
  - status: 200
    url: https://chatterapi.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: ChatterAPI provides a unified API that aggregates data from Reddit and X (formerly Twitter) into a single endpoint. With one API key and a shared credit balance, developers can access posts, comments, user profiles, and real‑time streams via REST endpoints. The platform also offers a hosted MCP server so AI agents can invoke the same tools. Documentation includes quickstart guides, authentication details, credit usage, error handling, and a full reference for every Reddit and X tool.
finops:
- has_sources: true
  method: derived
  name: chatterapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: chatterapi-com-finops
  template: true
image: https://chatterapi.com/opengraph-image?dd6327c3408cfced
json_schemas:
- name: Credits
  property_count: 2
  slug: chatterapi-com-credits
- name: Lead
  property_count: 13
  slug: chatterapi-com-lead
- name: RedditPost
  property_count: 16
  slug: chatterapi-com-reddit-post
- name: RedditThread
  property_count: 4
  slug: chatterapi-com-reddit-thread
- name: RedditUserAnalysis
  property_count: 10
  slug: chatterapi-com-reddit-user-analysis
- name: Subreddit
  property_count: 10
  slug: chatterapi-com-subreddit
- name: Warning
  property_count: 4
  slug: chatterapi-com-warning
- name: XTweet
  property_count: 18
  slug: chatterapi-com-xtweet
jsonld:
- class_count: 15
  name: Chatterapi Com Context
  property_count: 83
  slug: chatterapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.chatterapi.com.
  name: chatterapi-com MCP Server
  slug: chatterapi-com-mcp-yml
modified: '2026-10-30'
name: chatterapi-com
nav: Providers
network: true
overview: 'chatterapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Everywhere API, Reddit API, and 1 more. Tagged areas include Social Media, Reddit, X, Data, and MCP.


  The chatterapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  chatterapi-com''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: chatterapi-com Plans Pricing
  plan_count: 3
  slug: chatterapi-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: chatterapi-com Rate Limits
  slug: chatterapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: chatterapi-com API Rules
  rule_count: 21
  severity_counts:
    error: 14
    hint: 0
    info: 2
    warn: 5
  slug: chatterapi-com-rules
score:
  band: strong
  composite: 57.6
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
    base: 57.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.63
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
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
screenshot: https://apis.io/screenshots/chatterapi-com/chatterapi-com-2026-11-03T123923.png
security:
- kind: authentication
  name: chatterapi-com Authentication
  slug: chatterapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: chatterapi-com Domain Security
  slug: chatterapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: everywhere
  slug: chatterapi-com-everywhere-skill
  url: https://artifacts.apis.io/chatterapi-com/skills/chatterapi-com-everywhere-skill.md
- name: reddit
  slug: chatterapi-com-reddit-skill
  url: https://artifacts.apis.io/chatterapi-com/skills/chatterapi-com-reddit-skill.md
- name: x
  slug: chatterapi-com-x-skill
  url: https://artifacts.apis.io/chatterapi-com/skills/chatterapi-com-x-skill.md
slug: chatterapi-com
tags:
- Social Media
- Reddit
- X
- Data
- MCP
website: https://chatterapi.com/
---
