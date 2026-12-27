---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Oxylabs Agentic Access
  operation_count: 11
  slug: oxylabs-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 1
apis:
- description: Search-engine results page scraping for Google (Search, Ads, Images, Lens, Maps, Suggest, Shopping, Travel, Trends, AI Overviews, AI Mode), Bing (Search, Hotels), Baidu, Yandex, DuckDuckGo, Naver, and
  name: Oxylabs SERP Scraper API
  slug: oxylabs-serp-scraper-api
- description: Pre-built scraping targets for major e-commerce platforms — Amazon (search, product, reviews, questions, best sellers, offer listing, ASIN), Walmart, eBay, Etsy, Target, Best Buy, Wayfair, Kroger, Mac
  name: Oxylabs E-Commerce Scraper API
  slug: oxylabs-ecommerce-scraper-api
- description: AI-driven proxy solution exposed as a single HTTPS endpoint (unblock.oxylabs.io:60000) that handles proxy rotation, browser fingerprinting, JavaScript rendering, CAPTCHA solving, and bot-mitigation by
  name: Oxylabs Web Unblocker
  slug: oxylabs-web-unblocker
- description: Cloud-hosted headless browser service exposed via Chrome DevTools Protocol (CDP) and Selenium / Playwright / Puppeteer. Each remote browser session is geo-targetable, includes premium proxy egress, an
  name: Oxylabs Headless Browser
  slug: oxylabs-headless-browser
- description: 'Rotating residential IP pool (195M+ IPs across 195 countries) for accessing geo-fenced and consumer-protected web content. HTTP/HTTPS/SOCKS5 endpoints with country, city, ASN, state, coordinates, and '
  name: Oxylabs Residential Proxies
  slug: oxylabs-residential-proxies
- description: High-speed shared, dedicated, and self-service datacenter IP proxies for fast public data gathering. Includes a free trial pool of datacenter IPs. Authentication via username/password or IP whitelisti
  name: Oxylabs Datacenter Proxies
  slug: oxylabs-datacenter-proxies
- description: 5G / 4G / 3G / LTE rotating mobile IP proxies sourced from real mobile carriers. Country, city, coordinates, and ASN/carrier targeting. Designed for use cases that require high-trust mobile-network eg
  name: Oxylabs Mobile Proxies
  slug: oxylabs-mobile-proxies
- description: Static residential (ISP) proxies that combine the legitimacy of residential IPs with the speed and stability of datacenter infrastructure. Dedicated and shared options across major geographies, with b
  name: Oxylabs ISP Proxies
  slug: oxylabs-isp-proxies
- description: Suite of AI-native data acquisition primitives — AI Scraper (turn any URL into structured JSON or markdown from a natural-language schema), AI Crawler (URL-seed crawl + extract), AI Map (LLM-driven si
  name: Oxylabs AI Studio
  slug: oxylabs-ai-studio
- description: Official Model Context Protocol server that exposes Oxylabs Web Scraper API, AI Studio, and proxy capabilities as MCP tools to Claude Code, Claude Desktop, Cursor, and any MCP-compatible AI client. In
  name: Oxylabs MCP Server
  slug: oxylabs-mcp-server
- description: Pre-collected, ready-to-deliver web datasets for e-commerce (Amazon, Google Shopping, Best Buy, Walmart, eBay), job postings (Indeed, Glassdoor, LinkedIn), product reviews, company intelligence, commu
  name: Oxylabs Datasets
  slug: oxylabs-datasets
- baseURL: https://realtime.oxylabs.io/v1
  baseurl_source: declared
  description: The Login API from Oxylabs — 1 operation(s) for login.
  name: Oxylabs Login API
  phrasing_intents:
  - id: residentialLogin
    intent: Log in to the Residential API
    question: How do I get a bearer token for the Residential API?
  phrasing_ops: 1
  slug: oxylabs-login-api
- baseURL: https://realtime.oxylabs.io/v1
  baseurl_source: declared
  description: The Queries API from Oxylabs — 1 operation(s) for queries.
  name: Oxylabs Queries API
  phrasing_intents:
  - id: submitQuery
    intent: Submit a web scraping job
    question: How do I scrape a search result page with a real-time callback?
  phrasing_ops: 1
  slug: oxylabs-queries-api
- baseURL: https://realtime.oxylabs.io/v1
  baseurl_source: declared
  description: The Stats API from Oxylabs — 2 operation(s) for stats.
  name: Oxylabs Stats API
  phrasing_intents:
  - id: listStatsFilters
    intent: List statistics filters
    question: Which filter instances are available for usage stats?
  - id: getUsageStats
    intent: Get usage statistics
    question: How much have I used my web scraping account this month?
  phrasing_ops: 2
  slug: oxylabs-stats-api
- baseURL: https://realtime.oxylabs.io/v1
  baseurl_source: declared
  description: The Users API from Oxylabs — 4 operation(s) for users.
  name: Oxylabs Users API
  phrasing_intents:
  - id: listSubUsers
    intent: List a user's sub-users
    question: Which sub-users are set up under my account?
  - id: createSubUser
    intent: Create a sub-user under a master user
    question: How do I create a sub-account under my master user account?
  - id: getSubUser
    intent: Get a sub-user's details
    question: What are the current settings of one of my sub-users?
  - id: updateSubUser
    intent: Update a sub-user's settings
    question: Can I change a sub-user's traffic limit or password?
  - id: deleteSubUser
    intent: Delete a sub-user
    question: How do I remove a sub-account from my master user?
  - id: getSubUserTargetStats
    intent: Get a sub-user's target statistics
    question: Which targets has a sub-user been tasked with?
  - id: getClientStats
    intent: Get client usage statistics
    question: How much traffic and credit have I used as a master user?
  phrasing_ops: 7
  slug: oxylabs-users-api
arazzos:
- description: Assemble a dashboard view from available filters, usage statistics, and client statistics.
  name: Oxylabs Account Statistics Dashboard
  slug: oxylabs-account-statistics-dashboard-workflow
- description: Read a sub-user record then delete it from the residential account.
  name: Oxylabs Offboard Sub-user
  slug: oxylabs-offboard-sub-user-workflow
- description: Authenticate, create a residential proxy sub-user, and read back its record.
  name: Oxylabs Provision Sub-user
  slug: oxylabs-provision-sub-user-workflow
- description: Submit an asynchronous Web Scraper API job and branch on the returned job status.
  name: Oxylabs Push-Pull Scrape and Confirm Job
  slug: oxylabs-push-pull-scrape-and-confirm-job-workflow
- description: Run a synchronous Web Scraper API job and confirm the scrape against account usage statistics.
  name: Oxylabs Realtime Scrape and Verify Usage
  slug: oxylabs-realtime-scrape-and-verify-usage-workflow
- description: Exchange basic auth for a bearer token and list the residential proxy sub-users.
  name: Oxylabs Residential Login and List Sub-users
  slug: oxylabs-residential-login-and-list-sub-users-workflow
- description: Run a parsed search scrape, then scrape a discovered result URL with a second realtime job.
  name: Oxylabs Search Then Scrape Result
  slug: oxylabs-search-then-scrape-result-workflow
- description: Log in, list sub-users, and pull per-sub-user target statistics for an audit.
  name: Oxylabs Sub-user Usage Audit
  slug: oxylabs-sub-user-usage-audit-workflow
- description: Find a sub-user by name and patch its traffic limit and status.
  name: Oxylabs Throttle Sub-user Traffic
  slug: oxylabs-throttle-sub-user-traffic-workflow
artifact_total: 77
collections:
- collection_type: postman
  name: Oxylabs Web Intelligence APIs
  slug: postman-oxylabs
- collection_type: open
  name: Oxylabs Web Intelligence APIs Login API
  slug: open-oxylabs-login-api
- collection_type: open
  name: Oxylabs Web Intelligence APIs Login Queries API
  slug: open-oxylabs-queries-api
- collection_type: open
  name: Oxylabs Web Intelligence APIs Login Stats API
  slug: open-oxylabs-stats-api
- collection_type: open
  name: Oxylabs Web Intelligence APIs Login Users API
  slug: open-oxylabs-users-api
- collection_type: open
  name: Oxylabs Web Intelligence APIs
  slug: open-oxylabs
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oxylabs/web-api-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oxylabs/web-api-mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://oxylabs.io/.well-known/agent-skills/index.json
- group: design
  href: https://artifacts.apis.io/oxylabs/rules/oxylabs-rules.yml
  title: ''
  type: Spectral
  url: rules/oxylabs-rules.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/json-ld/oxylabs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oxylabs-context.jsonld
- group: design
  href: https://artifacts.apis.io/oxylabs/vocabulary/oxylabs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oxylabs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oxylabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/data-model/oxylabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oxylabs-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oxylabs/changelog/oxylabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oxylabs-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oxylabs.io/
- group: design
  href: https://artifacts.apis.io/oxylabs/errors/oxylabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oxylabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/conformance/oxylabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oxylabs-conformance.yml
- group: other
  href: https://artifacts.apis.io/oxylabs/overlays/oxylabs-login-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oxylabs-login-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/oxylabs/llms/oxylabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxylabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/oxylabs/well-known/oxylabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oxylabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/oxylabs/hosts/oxylabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oxylabs-hosts.yml
- group: build
  href: https://artifacts.apis.io/oxylabs/integrations/oxylabs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/oxylabs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oxylabs/vendors/oxylabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oxylabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/oxylabs/packages/oxylabs-packages.yml
  title: ''
  type: Packages
  url: packages/oxylabs-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.oxylabs.io/api-reference
- group: agent
  href: https://artifacts.apis.io/oxylabs/agentic-access/oxylabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oxylabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oxylabs/security/oxylabs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oxylabs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oxylabs/security/oxylabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxylabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oxylabs/authentication/oxylabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oxylabs-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oxylabs/overview
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-account-statistics-dashboard-workflow.yml
  title: Oxylabs Account Statistics Dashboard
  type: Arazzo
  url: arazzo/oxylabs-account-statistics-dashboard-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-offboard-sub-user-workflow.yml
  title: Oxylabs Offboard Sub-user
  type: Arazzo
  url: arazzo/oxylabs-offboard-sub-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-provision-sub-user-workflow.yml
  title: Oxylabs Provision Sub-user
  type: Arazzo
  url: arazzo/oxylabs-provision-sub-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-push-pull-scrape-and-confirm-job-workflow.yml
  title: Oxylabs Push-Pull Scrape and Confirm Job
  type: Arazzo
  url: arazzo/oxylabs-push-pull-scrape-and-confirm-job-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-realtime-scrape-and-verify-usage-workflow.yml
  title: Oxylabs Realtime Scrape and Verify Usage
  type: Arazzo
  url: arazzo/oxylabs-realtime-scrape-and-verify-usage-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-residential-login-and-list-sub-users-workflow.yml
  title: Oxylabs Residential Login and List Sub-users
  type: Arazzo
  url: arazzo/oxylabs-residential-login-and-list-sub-users-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-search-then-scrape-result-workflow.yml
  title: Oxylabs Search Then Scrape Result
  type: Arazzo
  url: arazzo/oxylabs-search-then-scrape-result-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-sub-user-usage-audit-workflow.yml
  title: Oxylabs Sub-user Usage Audit
  type: Arazzo
  url: arazzo/oxylabs-sub-user-usage-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/oxylabs/arazzo/oxylabs-throttle-sub-user-traffic-workflow.yml
  title: Oxylabs Throttle Sub-user Traffic
  type: Arazzo
  url: arazzo/oxylabs-throttle-sub-user-traffic-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://oxylabs.io/
- group: company
  title: ''
  type: Website
  url: https://oxylabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.oxylabs.io/
- group: docs
  title: API Targets Catalog
  type: Documentation
  url: https://developers.oxylabs.io/api-targets
- group: docs
  title: Products Overview
  type: Documentation
  url: https://oxylabs.io/products
- group: docs
  title: Integrations Catalog
  type: Documentation
  url: https://oxylabs.io/integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.oxylabs.io/get-started/quick-start-proxies
- group: start
  title: ''
  type: Signup
  url: https://dashboard.oxylabs.io/en/registration
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.oxylabs.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.oxylabs.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.oxylabs.io/changelog
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://oxylabs.io/developers/release-notes
- group: other
  title: ''
  type: RSS
  url: https://developers.oxylabs.io/rss.xml
- group: agent
  title: LLMs.txt
  type: LlmsText
  url: https://oxylabs.io/llms.txt
- group: operate
  title: ''
  type: HelpCenter
  url: https://developers.oxylabs.io/help-center
- group: operate
  title: ''
  type: Support
  url: https://oxylabs.io/contact-us
- group: operate
  title: Have a Question
  type: Support
  url: https://developers.oxylabs.io/have-a-question
- group: commercial
  title: ''
  type: Pricing
  url: https://oxylabs.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://oxylabs.io/blog
- group: learn
  title: Oxylabs Experts Lessons
  type: Training
  url: https://experts.oxylabs.io/lessons
- group: learn
  title: Oxylabs Academy
  type: Training
  url: https://oxylabs.io/resources
- group: company
  title: ''
  type: Careers
  url: https://career.oxylabs.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oxylabs.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oxylabs.io/legal/terms-of-service
- group: auth
  title: Compliance
  type: TrustCenter
  url: https://oxylabs.io/legal
- group: docs
  title: Sustainability
  type: Documentation
  url: https://oxylabs.io/sustainability
- group: docs
  title: Core Values
  type: Documentation
  url: https://oxylabs.io/core-values
- group: company
  title: Press Area
  type: Press
  url: https://oxylabs.io/press-area
- group: company
  title: About Us
  type: AboutUs
  url: https://oxylabs.io/about-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oxylabs-io
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/oxylabs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oxylabs
- group: docs
  title: Oxylabs Repository Guide
  type: Documentation
  url: https://github.com/oxylabs/oxylabs-readme
- group: agent
  title: Oxylabs MCP Server
  type: MCPServer
  url: https://github.com/oxylabs/oxylabs-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oxylabs/agent-skills
- group: build
  title: Python SDK (Web Scraper API)
  type: SDKs
  url: https://github.com/oxylabs/oxylabs-sdk-python
- group: build
  title: Go SDK (Web Scraper API)
  type: SDKs
  url: https://github.com/oxylabs/oxylabs-sdk-go
- group: build
  title: AI Studio Python SDK
  type: SDKs
  url: https://github.com/oxylabs/oxylabs-ai-studio-py
- group: build
  title: AI Studio JavaScript / TypeScript SDK
  type: SDKs
  url: https://github.com/oxylabs/oxylabs-ai-studio-js
- group: build
  title: AI Studio Openclaw Plugin
  type: Plugin
  url: https://github.com/oxylabs/oxylabs-ai-studio-openclaw
- group: build
  title: AI Browser Agent (Python)
  type: SDKs
  url: https://github.com/oxylabs/browser-agent-py
- group: build
  title: AI Crawler (Python)
  type: SDKs
  url: https://github.com/oxylabs/ai-crawler-py
- group: build
  title: AI Map (Python)
  type: SDKs
  url: https://github.com/oxylabs/ai-map-py
- group: build
  title: AI Search (Python)
  type: SDKs
  url: https://github.com/oxylabs/AI-Search-py
- group: build
  title: AI Scraper (Python)
  type: SDKs
  url: https://github.com/oxylabs/ai-scraper-py
- group: build
  title: OxyMouse — Mouse Movement Library
  type: SDKs
  url: https://github.com/oxylabs/OxyMouse
- group: build
  title: OxyParser
  type: SDKs
  url: https://github.com/oxylabs/OxyParser
- group: build
  title: Web Unblocker (Code Examples)
  type: CodeExamples
  url: https://github.com/oxylabs/web-unblocker
- group: build
  title: Web Scraper API Scheduler
  type: Tools
  url: https://github.com/oxylabs/Oxylabs-Web-Scraper-API-Scheduler
- group: build
  title: Oxy Proxy Chrome Extension
  type: Tools
  url: https://github.com/oxylabs/proxy-chrome-extension
- group: build
  title: Proxy Integrations (Selenium, Playwright, Puppeteer, aiohttp)
  type: CodeExamples
  url: https://github.com/oxylabs/proxy-integrations
- group: build
  title: Product Integrations
  type: CodeExamples
  url: https://github.com/oxylabs/product-integrations
- group: build
  title: Quick Start Guide
  type: CodeExamples
  url: https://github.com/oxylabs/quick-start-guide
- group: build
  title: Web Scraping Tutorials
  type: CodeExamples
  url: https://github.com/oxylabs/web-scraping-tutorials
- group: commercial
  href: https://artifacts.apis.io/oxylabs/plans/oxylabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oxylabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oxylabs/rate-limits/oxylabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oxylabs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oxylabs/finops/oxylabs-finops.yml
  title: ''
  type: FinOps
  url: finops/oxylabs-finops.yml
- group: other
  href: https://artifacts.apis.io/oxylabs/privacy/oxylabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oxylabs-privacy-policy.yml
coverage:
  checked: '2026-12-10'
  detail: Developers site returns HTML shells and redirects with no OpenAPI spec, despite being reachable.
  evidence:
  - status: 403
    url: https://api.oxylabs.io/openapi.json
  - status: 200
    url: https://developers.oxylabs.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-29'
description: Oxylabs is a Lithuanian (Vilnius-based) web intelligence platform providing premium proxy networks (Residential, Datacenter, Mobile, ISP, Dedicated), web data acquisition APIs (Web Scraper API, SERP Scraper API, E-Commerce Scraper API, Real Estate Scraper API, Web Unblocker, Headless Browser), AI-native scraping tools (AI Studio — AI Scraper, AI Crawler, AI Map, Browser Agent, AI Search), an official MCP server, and ready-to-deliver datasets. The platform serves large-scale public web data extraction for e-commerce intelligence, brand protection, market research, SEO/SERP monitoring, cybersecurity, and AI/LLM training pipelines.
features:
- Web Scraper API with Realtime (sync) and Push-Pull (async) delivery modes
- SERP Scraper API for Google, Bing, Baidu, Yandex, Naver, DuckDuckGo (Search, Ads, Images, Lens, Maps, Suggest, Shopping, Travel, Trends, AI Overviews, AI Mode)
- E-Commerce Scraper API for Amazon, Walmart, eBay, Etsy, Target, Best Buy, AliExpress, 1688, Shein, Lazada, Trip, Trivago, MercadoLivre and more
- Real Estate Scraper API (Redfin, Zillow patterns)
- Web Unblocker — single endpoint that handles proxy rotation, fingerprinting, JS rendering, and CAPTCHA solving automatically
- Headless Browser cloud service with Chrome DevTools Protocol, Playwright, Puppeteer, Selenium support
- AI Studio — AI Scraper, AI Crawler, AI Map, Browser Agent, AI Search
- AI Web Scraper Copilot — code generator that produces Requests / Parsing / API integration code
- Residential Proxies (195M+ IPs across 195 countries) with country / city / ASN / state / coordinates / ZIP-code targeting and sticky sessions
- Dedicated and shared Datacenter Proxies, including free trial datacenter IPs
- Mobile Proxies (5G / 4G / 3G / LTE) with carrier and geo targeting
- ISP Proxies (static residential) — self-service and Dedicated ISP Enterprise tiers
- Datasets — pre-collected e-commerce, job-posting, product-review, company, and community-and-code feeds; custom dataset service on request
- Official Oxylabs MCP server for Claude, Cursor, and other MCP-compatible AI clients
- Official Agent Skills for Oxylabs products
- Sub-user management and statistics via Residential Public API
- Dashboard API for usage, billing, team management
- Geo-targeting at country, state, city, ZIP/postal-code, coordinates, and ASN levels
- Domain locale results-language and e-commerce-localization controls
- JavaScript rendering and custom browser instructions (beta)
- Custom parsing instructions and built-in parsers for major SERP and e-commerce targets
- HTTP context and job-management primitives, callback / webhook delivery for Push-Pull
- HTTP, HTTPS, and SOCKS5 protocols across proxy products
- SOC 2 Type II, ISO/IEC 27001, GDPR, and CCPA compliance
- Oxy Proxy Manager browser extension and proxy manager apps
- Free trial across Web Scraper API, Web Unblocker, Residential, Datacenter, and Mobile proxies
- Pay-as-you-go and committed-use pricing; usage measured by request and by GB of proxy traffic
finops:
- has_sources: true
  method: derived
  name: Oxylabs Finops
  primary_unit: subscription
  service_category: ''
  slug: oxylabs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oxylabs.png
json_schemas:
- name: ScrapeRequest
  property_count: 12
  slug: oxylabs-scrape-request
- name: ScrapeResponse
  property_count: 2
  slug: oxylabs-scrape-response
- name: SubUser
  property_count: 4
  slug: oxylabs-sub-user
jsonld:
- class_count: 3
  name: Oxylabs Context
  property_count: 18
  slug: oxylabs-context
layout: provider
mcp_servers:
- description: ''
  name: Oxylabs MCP Server
  slug: oxylabs-mcp-server
- description: Remote MCP server at mcp.oxylabs.io over HTTP; 10 tools listed.
  name: Oxylabs MCP Server
  slug: oxylabs
modified: '2026-05-25'
name: Oxylabs
nav: Providers
network: true
overview: 'Oxylabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Login API, Queries API, Stats API, and 12 more. Tagged areas include AI Web Scraping, Bot Mitigation Bypass, CAPTCHA Solving, Data Extraction, and Datacenter Proxies.


  The Oxylabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oxylabs'' developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, signup flow, and 85 more developer resources.'
plans:
- name: Oxylabs Plans Pricing
  plan_count: 5
  slug: oxylabs-plans-pricing
- name: Oxylabs Price Estimates
  plan_count: 0
  slug: oxylabs-price-estimates
random_paper: 10
rate_limits:
- limit_count: 5
  name: Oxylabs Rate Limits
  slug: oxylabs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Oxylabs API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: oxylabs-rules
score:
  band: exemplar
  composite: 68.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.34
  coverage:
    artifact_dirs: 41
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 75.0
    discoverability: 86.7
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 68.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oxylabs/oxylabs-2026-06-20T191301.png
security:
- kind: authentication
  name: Oxylabs Authentication
  slug: oxylabs-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Oxylabs Domain Security
  slug: oxylabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Oxylabs Trust Center
  slug: oxylabs-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 5
skills:
- name: oxylabs-headless-browser
  slug: oxylabs-headless-browser
- name: oxylabs-proxies
  slug: oxylabs-proxies
- name: oxylabs-video-data
  slug: oxylabs-video-data
- name: oxylabs-web-scraper
  slug: oxylabs-web-scraper
- name: oxylabs-web-unblocker
  slug: oxylabs-web-unblocker
slug: oxylabs
tags:
- AI Web Scraping
- Bot Mitigation Bypass
- CAPTCHA Solving
- Data Extraction
- Datacenter Proxies
- Datasets
- E-Commerce Data
- Browser Automation
- ISP Proxies
- Mobile Proxies
- Proxies
- Residential Proxies
- SERP
- Scraper API
- Web Scraping
- Web Data
- Web Intelligence
- Web Unblocker
website: https://oxylabs.io/
---
