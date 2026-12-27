---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: searlo-tech Agentic Access
  operation_count: 59
  slug: searlo-tech-agentic-access
  summary_line: 59 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: Balance, usage and capability endpoints. Free — do not consume credits.
  name: searlo-tech Account API
  phrasing_intents:
  - id: getCreditsBalance
    intent: Check the account's credit balance
    question: How many credits does my account have left?
  - id: getCreditBalance
    intent: Get the credit balance with expiry details
    question: When do my credits expire?
  - id: getSearchCountries
    intent: List countries the AI answer endpoints accept
    question: Which countries can I set as the results country for AI answers?
  - id: getSearchStates
    intent: List US states with Google location tokens
    question: What Google location tokens exist for US states?
  - id: getSearchCapabilities
    intent: List every endpoint this API serves
    question: Which endpoints does this API deployment serve, and at what price?
  - id: getSearchAnalytics
    intent: Get search history and usage analytics
    question: How much have I used the API this month?
  - id: getCreditTransactions
    intent: List credit transaction history
    question: Where did my credits come from and go?
  phrasing_ops: 7
  slug: searlo-tech-account-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: Answers and citations from ChatGPT, Microsoft Copilot and Gemini, as their users see them.
  name: searlo-tech AI Answers API
  phrasing_intents:
  - id: getSearchAiByEngine
    intent: Get an AI answer from a search engine
    question: Can I get a live answer from ChatGPT, Copilot or Gemini through Searlo?
  phrasing_ops: 1
  slug: searlo-tech-ai-answers-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: Queue work and collect it later, by polling or webhook.
  name: searlo-tech Async API
  phrasing_intents:
  - id: postAsyncTask
    intent: Queue a search task
    question: How do I queue a search task without holding a connection open?
  - id: postAsyncTaskBatch
    intent: Queue many tasks at once
    question: Can I queue up to 500 tasks in a single request?
  - id: getAsyncTaskByTaskId
    intent: Get a queued task's result
    question: How do I fetch the result of a task I queued earlier?
  - id: getAsyncStatus
    intent: Check the queue depth
    question: How many tasks are waiting in my queue right now?
  - id: deleteAsyncQueue
    intent: Cancel every queued task
    question: Can I cancel all my queued tasks and get the credits back?
  phrasing_ops: 5
  slug: searlo-tech-async-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: 'CURRENTLY UNAVAILABLE (coming soon): these endpoints return 403 FEATURE_NOT_AVAILABLE (not retryable, not charged) until their keyword data source is re-enabled. Domain-level SEO reports — keyword foo'
  name: searlo-tech Domain API
  phrasing_intents:
  - id: getDomainKeywords
    intent: Get a domain's keyword footprint
    question: Which keywords is my domain showing up for in Google Ads?
  - id: getDomainTopPages
    intent: List the pages that rank for a domain
    question: Which pages on my domain actually rank in Google?
  - id: getDomainCompetitors
    intent: Find domains that rank with a domain
    question: Who are the domains that share SERP positions with mine?
  - id: getDomainGaps
    intent: Find keywords a domain is missing
    question: What keywords are my competitors ranking for that I'm not?
  - id: postDomainGaps
    intent: Find keyword gaps with a JSON body
    question: Can I send the target and competitor domains in a JSON body for keyword gaps?
  - id: getDomainOverview
    intent: Get a domain's keyword footprint and topics
    question: What keywords is this domain ranking for?
  phrasing_ops: 6
  slug: searlo-tech-domain-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: Where a domain ranks for a keyword, from a live SERP read, with stored history.
  name: searlo-tech Rankings API
  phrasing_intents:
  - id: postRankingsCheck
    intent: Check where a domain ranks for a keyword
    question: Where does my domain rank for a given keyword?
  - id: postRankingsBatch
    intent: Check rankings for several keywords at once
    question: Can I run rank checks for many keywords in one request?
  - id: getRankingsHistory
    intent: List a domain's stored rank checks
    question: What rank checks have I run for a domain?
  phrasing_ops: 3
  slug: searlo-tech-rankings-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: Query endpoints. Each successful call deducts credits per the pricing page.
  name: searlo-tech Search API
  phrasing_intents:
  - id: getSearchWeb
    intent: Search the web for a query
    question: How do I get Google-style web results for a keyword?
  - id: getSearchImages
    intent: Search images for a keyword
    question: How do I find images for a keyword?
  - id: getSearchNews
    intent: Search news articles for a keyword
    question: How do I find news articles about a topic?
  - id: getSearchVideos
    intent: Search videos for a keyword
    question: How do I find videos for a keyword?
  - id: getSearchSite
    intent: Search one website for a keyword
    question: How do I search a single website for a keyword?
  - id: getSearchAdvanced
    intent: Search with dork-style operators
    question: 'How do I search with advanced operators like site: or filetype:?'
  - id: postSearchAdvanced
    intent: Run an advanced search with dork-style operators
    question: Can I search only within a site or file type with advanced dork operators?
  - id: getCustomsearchV1
    intent: Drop-in for Google Custom Search JSON
    question: Is there a drop-in replacement for Google Custom Search JSON?
  phrasing_ops: 20
  slug: searlo-tech-search-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: 'The full Google results page: ads, People Also Ask, related searches, knowledge graph and AI Overview, 3 credits per page. From 2026-11-01, a request whose AI Overview had to be completed by rendering'
  name: searlo-tech SERP API
  phrasing_intents:
  - id: getSerp
    intent: Get the full Google results page with ads and AI Overview
    question: How do I get the whole Google results page with ads, People Also Ask and the AI Overview?
  - id: getSerpHtml
    intent: Get the raw Google results page HTML
    question: Can I get the Google results page exactly as Google sent it, without any extraction?
  - id: postSerpBatch
    intent: Run a batch of full SERPs for many keywords
    question: Can I get full Google SERP results for up to 20 keywords in one request?
  - id: getSerpFeatures
    intent: Check which SERP features a query shows
    question: Which SERP features appear on a Google results page for a given query?
  - id: getSearchNewsSerp
    intent: Get the Google News results page
    question: How do I get the Google News tab results page?
  phrasing_ops: 5
  slug: searlo-tech-serp-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Email verification and the MCP server descriptor.
  name: searlo-tech Tools API
  phrasing_intents:
  - id: postEmailVerifierVerify
    intent: Verify an email address
    question: Is this email address valid and deliverable?
  - id: getMcpInfo
    intent: Describe the MCP server
    question: What tools does the MCP server expose?
  phrasing_ops: 2
  slug: searlo-tech-tools-api
- baseURL: https://api.searlo.tech/api/v1
  baseurl_source: declared
  description: Retrieval. Search finds the pages; these read them — scrape one, map a site, crawl it, or extract structured records. A fetched page costs 1 credit; from 2026-11-01, a page that had to be rendered (re
  name: searlo-tech Web Data API
  phrasing_intents:
  - id: postScrape
    intent: Scrape a single page
    question: How do I get the text, links and images from one web page?
  - id: postMap
    intent: List a site's URLs
    question: What pages exist on a website before I crawl it?
  - id: postScrapeBatch
    intent: Scrape many pages in one job
    question: How do I scrape a long list of URLs at once?
  - id: postCrawl
    intent: Start a site crawl
    question: How do I crawl a whole website?
  - id: getCrawl
    intent: List my crawls
    question: Which site crawls have I run?
  - id: getCrawlByJobId
    intent: Check a crawl's status
    question: How many pages has my crawl fetched so far?
  - id: deleteCrawlByJobId
    intent: Cancel a crawl
    question: Can I stop a crawl I no longer want?
  - id: getCrawlByJobIdResults
    intent: Get a crawl's results
    question: What pages did my crawl fetch?
  phrasing_ops: 10
  slug: searlo-tech-web-data-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/searlo-tech/capabilities/searlo-tech-capability-edges.yml
  title: searlo-tech Business Capability Map
  type: CapabilityMap
  url: capabilities/searlo-tech-capability-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://searlo.tech/llms.txt
- group: agent
  href: https://artifacts.apis.io/searlo-tech/agentic-access/searlo-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/searlo-tech-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/searlo-tech/rate-limits/searlo-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/searlo-tech-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/searlo-tech/rules/searlo-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/searlo-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/searlo-tech/json-ld/searlo-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/searlo-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/searlo-tech/vocabulary/searlo-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/searlo-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/searlo-tech/data-model/searlo-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/searlo-tech-data-model.yml
- group: auth
  href: https://artifacts.apis.io/searlo-tech/authentication/searlo-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/searlo-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/searlo-tech/errors/searlo-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/searlo-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/searlo-tech/conformance/searlo-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/searlo-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/searlo-tech/llms/searlo-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searlo-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/searlo-tech/mcp/searlo-tech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/searlo-tech-mcp.yml
- group: other
  href: https://artifacts.apis.io/searlo-tech/hosts/searlo-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searlo-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/searlo-tech/vendors/searlo-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/searlo-tech-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.searlo.tech
- group: auth
  title: ''
  type: Security
  url: https://searlo.tech/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/searlo
- group: operate
  title: ''
  type: ChangeLog
  url: https://searlo.tech/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://searlo.tech/blog/crewai-web-search-tool-setup
- group: auth
  href: https://artifacts.apis.io/searlo-tech/security/searlo-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/searlo-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/searlo-tech/security/searlo-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searlo-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searlo.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://searlo.tech/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://searlo.tech/pricing
- group: company
  title: ''
  type: Blog
  url: https://searlo.tech/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searlo.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searlo.tech/privacy
- group: commercial
  href: https://artifacts.apis.io/searlo-tech/terms/searlo-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/searlo-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/searlo-tech/privacy/searlo-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/searlo-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/searlo-tech/eligibility/searlo-tech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/searlo-tech-eligibility.yml
created: '2026-10-31'
description: Searlo provides a SERP API that delivers live search results in clean JSON format across web, news, images, maps, shopping, and AI-generated answers. The platform offers a single API key and credit pool, with a free tier of 3,000 credits and paid usage starting at $3.99 per 1,000 queries. It includes additional tools such as email verification, rank tracking, and AI assistance, targeting developers, marketers, and businesses needing up‑to‑date search data.
image: https://searlo.tech/og
json_schemas:
- name: AsyncTaskSpec
  property_count: 5
  slug: searlo-tech-async-task-spec
- name: CreditsBalance
  property_count: 2
  slug: searlo-tech-credits-balance
- name: ExtractResponse
  property_count: 8
  slug: searlo-tech-extract-response
- name: PlacesResponse
  property_count: 7
  slug: searlo-tech-places-response
- name: RankCheckResult
  property_count: 16
  slug: searlo-tech-rank-check-result
- name: ReviewsResponse
  property_count: 9
  slug: searlo-tech-reviews-response
- name: SerpHtmlResult
  property_count: 12
  slug: searlo-tech-serp-html-result
- name: SerpResult
  property_count: 17
  slug: searlo-tech-serp-result
jsonld:
- class_count: 24
  name: Searlo Tech Context
  property_count: 128
  slug: searlo-tech-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.searlo.tech.
  name: searlo-tech MCP Server
  slug: searlo-tech-mcp-yml
modified: '2026-10-31'
name: searlo-tech
nav: Providers
network: true
overview: 'searlo-tech publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, AI Answers API, Async API, and 6 more. Tagged areas include Search, SERP, Artificial Intelligence, and Data.


  The searlo-tech catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  searlo-tech''s developer surface includes API reference, authentication, changelog, getting-started guide, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: searlo-tech Plans Pricing
  plan_count: 0
  slug: searlo-tech-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 16
  name: searlo-tech Rate Limits
  slug: searlo-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: searlo-tech API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: searlo-tech-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.25
  coverage:
    artifact_dirs: 40
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 41.9
    discoverability: 66.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/searlo-tech/searlo-tech-2026-11-03T142923.png
security:
- kind: authentication
  name: searlo-tech Authentication
  slug: searlo-tech-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: searlo-tech Domain Security
  slug: searlo-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: searlo-tech Vulnerability Disclosure
  slug: searlo-tech-vulnerability-disclosure
  summary_line: no policy recorded
slug: searlo-tech
tags:
- Search
- SERP
- Artificial Intelligence
- Data
website: https://searlo.tech/
---
