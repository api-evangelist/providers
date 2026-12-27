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
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Search1API Agentic Access
  operation_count: 13
  slug: s1-dev-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- description: Official hosted Streamable HTTP MCP server exposing search, news, crawl, sitemap and trending tools to any MCP client, with OAuth 2.1 (PKCE, dynamic client registration via clerk.s1.dev) or a Search1A
  name: Search1API MCP Server
  slug: search1api-mcp-server
- description: Secondary MCP server on the Search1API blog host exposing four read-only content tools (search_posts, list_posts, get_post, list_tags); an anonymous tools/list answered with the tool schemas. Serves b
  name: Search1API Blog MCP Server
  slug: search1api-blog-mcp-server
- baseURL: https://api.search1api.com
  baseurl_source: declared
  description: The Account API from Search1API — 1 operation(s) for account.
  name: Search1API Account API
  phrasing_intents:
  - id: usage
    intent: Check my API credit balance
    question: How many credits are left on my API key?
  phrasing_ops: 1
  slug: s1-dev-account-api
- baseURL: https://api.search1api.com
  baseurl_source: declared
  description: The Crawl API from Search1API — 5 operation(s) for crawl.
  name: Search1API Crawl API
  phrasing_intents:
  - id: crawl
    intent: Crawl one URL and clean its text
    question: How do I get the readable title and body from a single web page, with navigation stripped?
  - id: sitemap
    intent: Get a site's sitemap URLs
    question: What URLs does a website publish in its sitemap?
  - id: extract
    intent: Extract structured data from a URL
    question: How do I pull prices or specs out of a webpage with a prompt?
  - id: deepcrawl
    intent: Deep crawl a whole website
    question: How do I crawl every page of a site asynchronously?
  - id: deepcrawlStatus
    intent: Check a deep crawl task's status
    question: Has my deep crawl finished yet?
  phrasing_ops: 5
  slug: s1-dev-crawl-api
- baseURL: https://api.search1api.com
  baseurl_source: declared
  description: The Feedback API from Search1API — 1 operation(s) for feedback.
  name: Search1API Feedback API
  phrasing_intents:
  - id: feedback
    intent: Report a Search1 API problem or feature request
    question: How do I report a missing capability in Search1?
  phrasing_ops: 1
  slug: s1-dev-feedback-api
- baseURL: https://api.search1api.com
  baseurl_source: declared
  description: The Screenshot API from Search1API — 1 operation(s) for screenshot.
  name: Search1API Screenshot API
  phrasing_intents:
  - id: screenshot
    intent: Render a web page as an image
    question: How do I take a screenshot of a webpage as a PNG or JPEG?
  phrasing_ops: 1
  slug: s1-dev-screenshot-api
- baseURL: https://api.search1api.com
  baseurl_source: declared
  description: The Search API from Search1API — 4 operation(s) for search.
  name: Search1API Search API
  phrasing_intents:
  - id: search
    intent: Search the live web
    question: How do I find current information that isn't in my model's training data?
  - id: news
    intent: Search recent news articles
    question: How do I find what publishers have reported about a recent event?
  - id: ask
    intent: Ask a natural-language question and get engines chosen
    question: Can an agent decide which engines to search for a question?
  - id: trending
    intent: List trending topics on a platform
    question: What is trending on GitHub right now?
  phrasing_ops: 4
  slug: s1-dev-search-api
- baseURL: https://api.search1api.com
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from Search1API — 1 operation(s) for system.
  name: Search1API System API
  phrasing_intents:
  - id: health
    intent: Check whether the API is serving traffic
    question: Is the API up and serving requests right now?
  phrasing_ops: 1
  slug: s1-dev-system-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/s1-dev/capabilities/s1-dev-capability-edges.yml
  title: Search1API Business Capability Map
  type: CapabilityMap
  url: capabilities/s1-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/s1-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/s1-dev/agentic-access/s1-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/s1-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/s1-dev/rate-limits/s1-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/s1-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/s1-dev/plans/s1-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/s1-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/s1-dev/rules/s1-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/s1-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/s1-dev/json-ld/s1-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/s1-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/s1-dev/vocabulary/s1-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/s1-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/s1-dev/data-model/s1-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/s1-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/s1-dev/cli/s1-dev-cli.yml
  title: ''
  type: CLI
  url: cli/s1-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/s1-dev/changelog/s1-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/s1-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/s1-dev/conventions/s1-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/s1-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/s1-dev/authentication/s1-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/s1-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/s1-dev/scopes/s1-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/s1-dev-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://s1.dev/docs/changelog
- group: design
  href: https://artifacts.apis.io/s1-dev/lifecycle/s1-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/s1-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/s1-dev/errors/s1-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/s1-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/s1-dev/conformance/s1-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/s1-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/s1-dev/overlays/s1-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/s1-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/s1-dev/llms/s1-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/s1-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/s1-dev/mcp/s1-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/s1-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/s1-dev/mcp/s1-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/s1-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/s1-dev/well-known/s1-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/s1-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/s1-dev/hosts/s1-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/s1-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/s1-dev/vendors/s1-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/s1-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/s1-dev/packages/s1-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/s1-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/s1-dev/packages/s1-dev-packages.yml
  title: ''
  type: Packages
  url: packages/s1-dev-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://app.s1.dev/playground/ask
- group: company
  title: ''
  type: Website
  url: https://s1.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://s1.dev/docs
- group: docs
  title: ''
  type: Documentation
  url: https://s1.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://s1.dev/docs/basic/search
- group: start
  title: ''
  type: GettingStarted
  url: https://s1.dev/docs/get-started/quickstart
- group: company
  title: ''
  type: About
  url: https://s1.dev/about
- group: operate
  title: ''
  type: Support
  url: https://s1.dev/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.s1.dev/
- group: operate
  title: ''
  type: ChangeLog
  url: https://s1.dev/docs/changelog
- group: operate
  title: Product changelog (blog)
  type: ChangeLog
  url: https://blog.s1.dev/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superagents-lab
- group: build
  title: Founder GitHub (linked from s1.dev)
  type: GitHubOrganization
  url: https://github.com/fatwang2
- group: commercial
  title: ''
  type: Pricing
  url: https://s1.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://app.s1.dev/
- group: start
  title: ''
  type: SignUp
  url: https://app.s1.dev/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.s1.dev/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s1.dev/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.search1api.com/
- group: auth
  href: https://artifacts.apis.io/s1-dev/security/s1-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/s1-dev-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/s1-dev/terms/s1-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/s1-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/s1-dev/privacy/s1-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/s1-dev-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/s1-dev/deprecation/s1-dev-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/s1-dev-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/s1-dev/eligibility/s1-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/s1-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/s1-dev/data-license/s1-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/s1-dev-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://s1.dev/.well-known/agent-skills/index.json
created: '2026-10-07'
description: Search1API is web access infrastructure for AI agents, operated by SuperAgents, LLC (Delaware). One credit-metered REST API at api.search1api.com provides multi-engine web search (Google, Bing, DuckDuckGo, Yandex, GitHub, arXiv, Reddit, X, Baidu and more), agentic search routed by the TypeSafe Jev model, news search, page crawling, screenshots, sitemap discovery, trending topics, structured extraction and asynchronous deep crawls. The same account reaches it through an OpenAPI 3.1 contract, official TypeScript and Python SDKs, the s1 CLI, a hosted OAuth 2.1 MCP server at mcp.search1api.com, an Agent Skill, and pay-per-request MPP/x402 payment challenges.
finops:
- has_sources: true
  method: derived
  name: Search1API Finops
  primary_unit: subscription
  service_category: ''
  slug: s1-dev-finops
  template: false
image: https://s1.dev/og-home-v2.png
json_schemas:
- name: AskResponse
  property_count: 4
  slug: s1-dev-ask-response
- name: DeepcrawlStatusResponse
  property_count: 7
  slug: s1-dev-deepcrawl-status-response
- name: FeedbackResponse
  property_count: 2
  slug: s1-dev-feedback-response
- name: HealthResponse
  property_count: 3
  slug: s1-dev-health-response
- name: NewsBatchResponse
  property_count: 2
  slug: s1-dev-news-batch-response
- name: NewsResponse
  property_count: 3
  slug: s1-dev-news-response
- name: SearchBatchResponse
  property_count: 2
  slug: s1-dev-search-batch-response
- name: SearchResponse
  property_count: 3
  slug: s1-dev-search-response
- name: UsageResponse
  property_count: 4
  slug: s1-dev-usage-response
jsonld:
- class_count: 26
  name: S1 Dev Context
  property_count: 55
  slug: s1-dev-context
layout: provider
mcp_servers:
- description: Search1API operates an official hosted MCP server (Streamable HTTP) at https://mcp.search1api.com/mcp exposing five tools (search, news, crawl, sitemap, trending) over OAuth 2.1 (PKCE + dynamic client
  name: Search1API MCP Server
  slug: search1api
modified: '2026-10-07'
name: Search1API
nav: Providers
network: true
overview: 'Search1API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Crawl API, Feedback API, and 5 more. Tagged areas include Company, Search, Web Search, Crawling, and Web Scraping.


  The Search1API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Search1API''s developer surface includes CLI, changelog, authentication, sandbox, documentation, API reference, getting-started guide, and 46 more developer resources.'
plans:
- name: Search1API Plans Pricing
  plan_count: 4
  slug: s1-dev-plans-pricing
- name: Search1API Price Estimates
  plan_count: 0
  slug: s1-dev-price-estimates
random_paper: 8
rate_limits:
- limit_count: 3
  name: Search1API Rate Limits
  slug: s1-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Search1API API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 2
    warn: 2
  slug: s1-dev-rules
scopes:
- name: Search1API Scopes
  scope_count: 2
  slug: s1-dev-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 74.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.1
  coverage:
    artifact_dirs: 42
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 66.7
  previous_composite: 74.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/s1-dev/s1-dev-2026-10-11T125455.png
security:
- kind: authentication
  name: Search1API Authentication
  slug: s1-dev-authentication
  summary_line: http/oauth2/payment-challenge · 3 schemes
- kind: domain-security
  name: Search1API Domain Security
  slug: s1-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: agentic-search
  slug: s1-dev-agentic-search
  url: https://artifacts.apis.io/s1-dev/skills/s1-dev-agentic-search.md
- name: deepcrawl-site
  slug: s1-dev-deepcrawl-site
  url: https://artifacts.apis.io/s1-dev/skills/s1-dev-deepcrawl-site.md
- name: news-briefing
  slug: s1-dev-news-briefing
  url: https://artifacts.apis.io/s1-dev/skills/s1-dev-news-briefing.md
- name: search-and-read
  slug: s1-dev-search-and-read
  url: https://artifacts.apis.io/s1-dev/skills/s1-dev-search-and-read.md
- name: search1api
  slug: s1-dev-search1api-cli-skill
  url: https://artifacts.apis.io/s1-dev/skills/s1-dev-search1api-cli-skill.md
slug: s1-dev
tags:
- Company
- Search
- Web Search
- Crawling
- Web Scraping
- News
- AI Agents
- MCP
- Agent Tools
- Data Extraction
- Screenshots
website: https://s1.dev
---
