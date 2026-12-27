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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: SerpKite Agentic Access
  operation_count: 47
  slug: serpkite-com-agentic-access
  summary_line: 47 operations · 32 acting
api_count: 1
apis:
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Account API from SerpKite — 1 operation(s) for account.
  name: SerpKite Account API
  phrasing_intents:
  - id: account
    intent: Check my account balance and usage
    question: How much of my SerpKite quota is left this month?
  phrasing_ops: 1
  slug: serpkite-com-account-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Ai Mode API from SerpKite — 1 operation(s) for ai mode.
  name: SerpKite Ai Mode API
  phrasing_intents:
  - id: aiMode
    intent: Ask Google's AI Mode and cite sources
    question: How do I ask Google's AI Mode a question and get its sources?
  phrasing_ops: 1
  slug: serpkite-com-ai-mode-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Answer API from SerpKite — 1 operation(s) for answer.
  name: SerpKite Answer API
  phrasing_intents:
  - id: answer
    intent: Get a cited answer from live Google results
    question: How do I get a concise answer with sources cited from Google results?
  phrasing_ops: 1
  slug: serpkite-com-answer-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Autocomplete API from SerpKite — 1 operation(s) for autocomplete.
  name: SerpKite Autocomplete API
  phrasing_intents:
  - id: autocomplete
    intent: Get Google autocomplete suggestions
    question: What autocomplete suggestions does Google show for a search term?
  phrasing_ops: 1
  slug: serpkite-com-autocomplete-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Batches API from SerpKite — 2 operation(s) for batches.
  name: SerpKite Batches API
  phrasing_intents:
  - id: createBatches
    intent: Queue many requests for one endpoint at half price
    question: How do I queue up to 100 search requests for one endpoint and get half price?
  - id: getBatch
    intent: Poll a batch job
    question: How do I check the status of a batch I queued?
  phrasing_ops: 2
  slug: serpkite-com-batches-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Brave Ai API from SerpKite — 1 operation(s) for brave ai.
  name: SerpKite Brave Ai API
  phrasing_intents:
  - id: braveAi
    intent: Ask Brave Search's AI a question with sources
    question: Can I ask Brave Search's AI a question and get its sources?
  phrasing_ops: 1
  slug: serpkite-com-brave-ai-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Chatgpt API from SerpKite — 1 operation(s) for chatgpt.
  name: SerpKite Chatgpt API
  phrasing_intents:
  - id: chatgpt
    intent: Ask ChatGPT a question with web search
    question: How do I ask ChatGPT a question as a visitor in a specific country?
  phrasing_ops: 1
  slug: serpkite-com-chatgpt-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Copilot API from SerpKite — 1 operation(s) for copilot.
  name: SerpKite Copilot API
  phrasing_intents:
  - id: copilot
    intent: Ask Copilot Search on Bing
    question: Can my agent ask Bing's Copilot Search a question and get cited sources?
  phrasing_ops: 1
  slug: serpkite-com-copilot-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Crawl API from SerpKite — 2 operation(s) for crawl.
  name: SerpKite Crawl API
  phrasing_intents:
  - id: createCrawl
    intent: Start an async crawl of a website
    question: How do I crawl a whole website for an AI agent?
  - id: getCrawl
    intent: Check a site crawl's progress
    question: Is my site crawl finished yet?
  - id: cancelCrawl
    intent: Cancel a site crawl
    question: How do I stop a site crawl that is still running?
  phrasing_ops: 3
  slug: serpkite-com-crawl-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Extract API from SerpKite — 1 operation(s) for extract.
  name: SerpKite Extract API
  phrasing_intents:
  - id: extract
    intent: Extract text or Markdown from URLs
    question: How do I get the text of a web page or PDF as Markdown?
  phrasing_ops: 1
  slug: serpkite-com-extract-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Gemini API from SerpKite — 1 operation(s) for gemini.
  name: SerpKite Gemini API
  phrasing_intents:
  - id: gemini
    intent: Ask Gemini as a logged-out user
    question: Can I ask Google Gemini a question without logging in?
  phrasing_ops: 1
  slug: serpkite-com-gemini-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Healthz API from SerpKite — 1 operation(s) for healthz.
  name: SerpKite Healthz API
  phrasing_intents:
  - id: getHealthz
    intent: Check service health
    question: Is the SerpKite service up right now?
  phrasing_ops: 1
  slug: serpkite-com-healthz-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Images API from SerpKite — 1 operation(s) for images.
  name: SerpKite Images API
  phrasing_intents:
  - id: images
    intent: Search Google Images
    question: How do I search Google Images for a keyword?
  phrasing_ops: 1
  slug: serpkite-com-images-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Livez API from SerpKite — 1 operation(s) for livez.
  name: SerpKite Livez API
  phrasing_intents:
  - id: getLivez
    intent: Check the API is up
    question: Is the SerpKite API up right now?
  phrasing_ops: 1
  slug: serpkite-com-livez-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Map API from SerpKite — 1 operation(s) for map.
  name: SerpKite Map API
  phrasing_intents:
  - id: map
    intent: Map a site's URLs from sitemaps and links
    question: How do I get the sitemap URLs of a site?
  phrasing_ops: 1
  slug: serpkite-com-map-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Maps API from SerpKite — 1 operation(s) for maps.
  name: SerpKite Maps API
  phrasing_intents:
  - id: maps
    intent: Search Google Maps for places with coordinates
    question: How do I get a place's coordinates and categories from a Google Maps search?
  phrasing_ops: 1
  slug: serpkite-com-maps-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Mcp API from SerpKite — 1 operation(s) for mcp.
  name: SerpKite MCP API
  phrasing_intents:
  - id: mcp
    intent: Connect to the remote MCP server
    question: How do I connect to the remote MCP server over JSON-RPC 2.0?
  phrasing_ops: 1
  slug: serpkite-com-mcp-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Monitors API from SerpKite — 4 operation(s) for monitors.
  name: SerpKite Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Create a saved search monitor
    question: How do I save a search so it runs automatically?
  - id: listMonitors
    intent: List saved search monitors
    question: Which saved monitors does my account have?
  - id: getMonitor
    intent: Get a monitor
    question: What are the settings of one monitor?
  - id: updateMonitor
    intent: Update a monitor
    question: Can I change a monitor's interval or webhook?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I delete a monitor I no longer need?
  - id: listMonitorRuns
    intent: List a monitor's run history
    question: Did my monitor run successfully?
  - id: runMonitor
    intent: Run a monitor now
    question: Can I trigger a monitor immediately instead of waiting for its schedule?
  phrasing_ops: 7
  slug: serpkite-com-monitors-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The News API from SerpKite — 1 operation(s) for news.
  name: SerpKite News API
  phrasing_intents:
  - id: news
    intent: Search news headlines
    question: How do I get the latest news headlines for a topic?
  phrasing_ops: 1
  slug: serpkite-com-news-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Patents API from SerpKite — 1 operation(s) for patents.
  name: SerpKite Patents API
  phrasing_intents:
  - id: patents
    intent: Search Google Patents
    question: How do I search patent filings with SerpKite?
  phrasing_ops: 1
  slug: serpkite-com-patents-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Place API from SerpKite — 1 operation(s) for place.
  name: SerpKite Place API
  phrasing_intents:
  - id: place
    intent: Get full details of one place
    question: How do I get the address, phone and hours of a business from its place ID?
  phrasing_ops: 1
  slug: serpkite-com-place-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Places API from SerpKite — 1 operation(s) for places.
  name: SerpKite Places API
  phrasing_intents:
  - id: places
    intent: Search local places and businesses
    question: How do I find restaurants or businesses near a location?
  phrasing_ops: 1
  slug: serpkite-com-places-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Playground API from SerpKite — 1 operation(s) for playground.
  name: SerpKite Playground API
  phrasing_intents:
  - id: playground
    intent: Try the search playground without logging in
    question: Can I try the search playground without an account?
  phrasing_ops: 1
  slug: serpkite-com-playground-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Rank API from SerpKite — 1 operation(s) for rank.
  name: SerpKite Rank API
  phrasing_intents:
  - id: rank
    intent: Find a domain's position for a keyword
    question: Where does my domain rank for a keyword on Google?
  phrasing_ops: 1
  slug: serpkite-com-rank-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Research API from SerpKite — 2 operation(s) for research.
  name: SerpKite Research API
  phrasing_intents:
  - id: createResearch
    intent: Start an async deep research task
    question: How do I get a Markdown report citing sources on a research question?
  - id: getResearch
    intent: Poll a research task
    question: Has my research task finished yet?
  - id: cancelResearch
    intent: Cancel a research task
    question: Can I cancel a research task I started?
  phrasing_ops: 3
  slug: serpkite-com-research-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Reviews API from SerpKite — 1 operation(s) for reviews.
  name: SerpKite Reviews API
  phrasing_intents:
  - id: reviews
    intent: Get reviews of a place
    question: How do I pull the reviews for a Google Maps place?
  phrasing_ops: 1
  slug: serpkite-com-reviews-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Scholar API from SerpKite — 1 operation(s) for scholar.
  name: SerpKite Scholar API
  phrasing_intents:
  - id: scholar
    intent: Search Google Scholar
    question: How do I search academic papers on Google Scholar?
  phrasing_ops: 1
  slug: serpkite-com-scholar-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Search API from SerpKite — 1 operation(s) for search.
  name: SerpKite Search API
  phrasing_intents:
  - id: search
    intent: Search the web with a POST body
    question: How do I search Google with a JSON body instead of query parameters?
  - id: searchGet
    intent: Search the web with query-string parameters
    question: Can I pass search parameters in the URL query string instead of a POST body?
  phrasing_ops: 2
  slug: serpkite-com-search-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Shopping API from SerpKite — 1 operation(s) for shopping.
  name: SerpKite Shopping API
  phrasing_intents:
  - id: shopping
    intent: Search Google Shopping results
    question: How do I find products for sale on Google Shopping?
  phrasing_ops: 1
  slug: serpkite-com-shopping-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Status API from SerpKite — 1 operation(s) for status.
  name: SerpKite Status API
  phrasing_intents:
  - id: status
    intent: Check SerpKite service status
    question: Is SerpKite up right now?
  phrasing_ops: 1
  slug: serpkite-com-status-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Videos API from SerpKite — 1 operation(s) for videos.
  name: SerpKite Videos API
  phrasing_intents:
  - id: videos
    intent: Search Google Videos
    question: How do I find trending videos on a topic?
  phrasing_ops: 1
  slug: serpkite-com-videos-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Webpage API from SerpKite — 1 operation(s) for webpage.
  name: SerpKite Webpage API
  phrasing_intents:
  - id: webpage
    intent: Fetch a public web page as clean Markdown
    question: How do I turn any public HTML page into clean Markdown?
  phrasing_ops: 1
  slug: serpkite-com-webpage-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  conformant_ops: 2
  description: The .well Known API from SerpKite — 2 operation(s) for .well known.
  name: SerpKite .well Known API
  phrasing_intents:
  - id: mcpProtectedResourceMetadata
    intent: Get protected resource metadata for MCP
    question: Where can an MCP server find the protected resource metadata for OAuth?
  - id: protectedResourceMetadata
    intent: Get the root protected resource metadata
    question: What does the root .well-known OAuth protected resource document return?
  phrasing_ops: 2
  slug: serpkite-com-well-known-api
- baseURL: https://api.serpkite.com
  baseurl_source: declared
  description: The Custom Search API from SerpKite — 1 operation(s) for custom search.
  name: SerpKite Custom Search API
  phrasing_intents:
  - id: customSearch
    intent: Search Google Custom Search JSON-style
    question: How do I search Google results through the Custom Search JSON endpoint?
  phrasing_ops: 1
  slug: serpkite-com-custom-search-api
artifact_total: 76
asyncapis:
- description: ''
  name: Serpkite Com Webhooks
  slug: serpkite-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/serpkite-com/agentic-access/serpkite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serpkite-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/serpkite-com/rate-limits/serpkite-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serpkite-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/rules/serpkite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/serpkite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/json-ld/serpkite-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serpkite-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/serpkite-com/vocabulary/serpkite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serpkite-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/serpkite-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/asyncapi/serpkite-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/serpkite-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/data-model/serpkite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serpkite-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/conventions/serpkite-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/serpkite-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/conventions/serpkite-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serpkite-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serpkite-com/authentication/serpkite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serpkite-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/errors/serpkite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serpkite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serpkite-com/conformance/serpkite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serpkite-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serpkite-com/llms/serpkite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serpkite-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/serpkite-com/well-known/serpkite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serpkite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/serpkite-com/hosts/serpkite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serpkite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/serpkite-com/vendors/serpkite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serpkite-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/serpkite-com/packages/serpkite-com-packages.yml
  title: ''
  type: SDKs
  url: packages/serpkite-com-packages.yml
- group: build
  href: https://artifacts.apis.io/serpkite-com/packages/serpkite-com-packages.yml
  title: ''
  type: Packages
  url: packages/serpkite-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serpkite.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://serpkite.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://serpkite.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serpkite.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://app.serpkite.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://serpkite.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://serpkite.com/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.serpkite.com`
- group: auth
  href: https://artifacts.apis.io/serpkite-com/scopes/serpkite-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/serpkite-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/serpkite-com/security/serpkite-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/serpkite-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/serpkite-com/security/serpkite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serpkite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serpkite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://serpkite.com/docs
- group: company
  title: ''
  type: Blog
  url: https://serpkite.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://serpkite.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/serpkite
- group: operate
  title: ''
  type: Support
  url: https://serpkite.com/contact
- group: commercial
  href: https://artifacts.apis.io/serpkite-com/terms/serpkite-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/serpkite-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/serpkite-com/privacy/serpkite-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/serpkite-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/serpkite-com/eligibility/serpkite-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/serpkite-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/serpkite/serpkite-mcp
created: '2026-10-31'
description: SerpKite provides a Google SERP API designed for AI agents, delivering real Google search results in JSON or Markdown formats. It offers SDKs for TypeScript, Python, and Go, along with an MCP server for integration with Claude, Cursor, and ChatGPT. Credits never expire, with pricing starting at $0.60 per 1,000 searches. The service emphasizes cheap, correct, and honest billing, supporting multiple verticals such as search, news, images, videos, maps, and more.
finops:
- has_sources: true
  method: derived
  name: SerpKite Finops
  primary_unit: ''
  service_category: ''
  slug: serpkite-com-finops
  template: true
image: https://serpkite.com/favicon.svg
json_schemas:
- name: Account
  property_count: 6
  slug: serpkite-com-account
- name: AnswerRequest
  property_count: 21
  slug: serpkite-com-answer-request
- name: AssistantRequest
  property_count: 8
  slug: serpkite-com-assistant-request
- name: BatchCreateRequest
  property_count: 3
  slug: serpkite-com-batch-create-request
- name: BatchCreateResponse
  property_count: 1
  slug: serpkite-com-batch-create-response
- name: Batch
  property_count: 11
  slug: serpkite-com-batch
- name: ChatGPTRequest
  property_count: 8
  slug: serpkite-com-chat-gptrequest
- name: CrawlRequest
  property_count: 14
  slug: serpkite-com-crawl-request
- name: CSEResponse
  property_count: 6
  slug: serpkite-com-cseresponse
- name: ExtractRequest
  property_count: 13
  slug: serpkite-com-extract-request
- name: GetV1CrawlIdResponse
  property_count: 7
  slug: serpkite-com-get-v1-crawl-id-response
- name: MapRequest
  property_count: 8
  slug: serpkite-com-map-request
- name: MonitorCreateRequest
  property_count: 22
  slug: serpkite-com-monitor-create-request
- name: MonitorUpdateRequest
  property_count: 22
  slug: serpkite-com-monitor-update-request
- name: PlaceRequest
  property_count: 10
  slug: serpkite-com-place-request
- name: PostV1AnswerResponse
  property_count: 5
  slug: serpkite-com-post-v1-answer-response
- name: PostV1CrawlResponse
  property_count: 12
  slug: serpkite-com-post-v1-crawl-response
- name: PostV1GeminiResponse
  property_count: 8
  slug: serpkite-com-post-v1-gemini-response
- name: PostV1NewsResponse
  property_count: 3
  slug: serpkite-com-post-v1-news-response
- name: PostV1RankResponse
  property_count: 6
  slug: serpkite-com-post-v1-rank-response
- name: ProtectedResourceMetadata
  property_count: 6
  slug: serpkite-com-protected-resource-metadata
- name: RankRequest
  property_count: 8
  slug: serpkite-com-rank-request
- name: RankResponse
  property_count: 6
  slug: serpkite-com-rank-response
- name: ResearchRequest
  property_count: 8
  slug: serpkite-com-research-request
- name: ResearchTask
  property_count: 12
  slug: serpkite-com-research-task
- name: ReviewsRequest
  property_count: 11
  slug: serpkite-com-reviews-request
- name: SearchRequest
  property_count: 26
  slug: serpkite-com-search-request
- name: Status
  property_count: 4
  slug: serpkite-com-status
- name: WebpageRequest
  property_count: 7
  slug: serpkite-com-webpage-request
jsonld:
- class_count: 97
  name: Serpkite Com Context
  property_count: 261
  slug: serpkite-com-context
layout: provider
modified: '2026-10-31'
name: SerpKite
nav: Providers
network: true
overview: 'SerpKite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Account API, Ai Mode API, Answer API, and 31 more. Tagged areas include Company, Search, Artificial Intelligence, SERP, and Google.


  The SerpKite catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SerpKite''s developer surface includes authentication, sandbox, changelog, getting-started guide, documentation, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: SerpKite Plans Pricing
  plan_count: 5
  slug: serpkite-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: SerpKite Rate Limits
  slug: serpkite-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: SerpKite API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 3
  slug: serpkite-com-rules
scopes:
- name: SerpKite Scopes
  scope_count: 2
  slug: serpkite-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 65.9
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
    base: 63.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.87
  coverage:
    artifact_dirs: 39
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 64.4
    discoverability: 73.2
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 2.9
      total: 35
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/serpkite-com/serpkite-com-2026-11-03T143047.png
security:
- kind: authentication
  name: SerpKite Authentication
  slug: serpkite-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SerpKite Domain Security
  slug: serpkite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SerpKite Vulnerability Disclosure
  slug: serpkite-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: serpkite-com-search-skill
  slug: serpkite-com-search-skill
  url: https://artifacts.apis.io/serpkite-com/skills/serpkite-com-search-skill.md
- name: search
  slug: serpkite-com-search
  url: https://artifacts.apis.io/serpkite-com/skills/serpkite-com-search.md
slug: serpkite-com
tags:
- Company
- Search
- Artificial Intelligence
- SERP
- Google
website: https://serpkite.com/
---
