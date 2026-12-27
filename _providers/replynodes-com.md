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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: replynodes-com Agentic Access
  operation_count: 81
  slug: replynodes-com-agentic-access
  summary_line: 81 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The brand API from replynodes-com — 6 operation(s) for brand.
  name: replynodes-com Brand API
  phrasing_intents:
  - id: anonymous_brand
    intent: Read public brand intelligence for a domain
    question: Can I get a company's brand profile without logging in?
  - id: brand_retrieve
    intent: Resolve a full brand profile
    question: How do I get a company's name, logo and colors from its website?
  - id: brand_search
    intent: Search brands by name or domain
    question: Which companies match a brand name or domain I type?
  - id: brand_styleguide
    intent: Extract a website's design system
    question: How do I pull the colors, fonts and spacing of a website's design system?
  - id: brand_fonts
    intent: Extract a website's typography
    question: Which fonts does a website use?
  - id: brand_logo
    intent: Fetch a company's logo kit
    question: Where do I get a company's primary logo, favicon and OG image?
  phrasing_ops: 6
  slug: replynodes-com-brand-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The companyChanges API from replynodes-com — 5 operation(s) for companychanges.
  name: replynodes-com Company Changes API
  phrasing_intents:
  - id: companyEventDomainList
    intent: List company change events for a domain
    question: What changes has a company had over time, like directors or addresses?
  - id: companyHistoryRetrieve
    intent: Get a domain's topic history
    question: How do I see the full history of a Watch topic for a domain?
  - id: companyEventList
    intent: List company change events
    question: What company change events does my Watch cover?
  - id: companyEventRetrieve
    intent: Get a company change event
    question: What happened in a specific company change event?
  - id: companyIntelligenceRetrieve
    intent: Get company change intelligence for a domain
    question: What does company change intelligence say about a domain?
  phrasing_ops: 5
  slug: replynodes-com-companychanges-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  conformant_ops: 1
  description: The discovery API from replynodes-com — 2 operation(s) for discovery.
  name: replynodes-com Discovery API
  phrasing_intents:
  - id: get_agent_status
    intent: Check my API key's status and quota
    question: Is my API key verified, restricted or active?
  - id: get_gateway_capabilities
    intent: Discover what the gateway can do
    question: Which provider routes can I call through the gateway?
  phrasing_ops: 2
  slug: replynodes-com-discovery-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Fetcher API from replynodes-com — 2 operation(s) for fetcher.
  name: replynodes-com Fetcher API
  phrasing_intents:
  - id: getFetcherHealthz
    intent: Check the fetcher service health
    question: Is the fetcher service up and responding?
  - id: get_fetcher_readyz
    intent: Check fetcher readiness
    question: Is the fetcher database ready?
  phrasing_ops: 2
  slug: replynodes-com-fetcher-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  conformant_ops: 1
  description: The googleplay API from replynodes-com — 11 operation(s) for googleplay.
  name: replynodes-com Googleplay API
  phrasing_intents:
  - id: googleplay_app_details
    intent: Get public details of a Google Play app
    question: What are the public details of a Google Play app?
  - id: googleplay_search
    intent: Search Google Play apps by keyword
    question: How do I find apps on Google Play by keyword?
  - id: googleplay_similar_apps
    intent: Find apps similar to one
    question: What apps are similar to a given package?
  - id: googleplay_permissions
    intent: Get an app's declared permissions
    question: Which permissions has a Google Play app declared?
  - id: googleplay_reviews
    intent: Get public reviews for an app
    question: What do users say about a Google Play app?
  - id: googleplay_developer
    intent: List apps published by a developer
    question: Which apps has a particular developer published on Google Play?
  - id: googleplay_categories
    intent: List Google Play category identifiers
    question: What category identifiers does Google Play support?
  - id: googleplay_category_apps
    intent: List top apps in a category
    question: What are the top apps in a Google Play category?
  phrasing_ops: 11
  slug: replynodes-com-googleplay-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Hackernews API from replynodes-com — 10 operation(s) for hackernews.
  name: replynodes-com Hackernews API
  phrasing_intents:
  - id: getV1HackernewsCapabilities
    intent: List Hacker News operations
    question: What Hacker News operations does the ReplyNodes API support?
  - id: hackernews_stories_top
    intent: Fetch top Hacker News stories
    question: What are the top Hacker News stories right now?
  - id: hackernews_stories_new
    intent: Fetch new Hacker News stories
    question: What are the newest Hacker News stories?
  - id: hackernews_stories_best
    intent: Fetch the Hacker News best stories
    question: What are the top trending stories on Hacker News right now?
  - id: hackernews_stories_ask
    intent: Fetch Ask HN stories
    question: What is being asked on Ask HN today?
  - id: hackernews_stories_show
    intent: Fetch Show HN stories
    question: What are the current Show HN stories?
  - id: hackernews_stories_job
    intent: Fetch Hacker News job postings
    question: What jobs are posted on Hacker News?
  - id: hackernews_search
    intent: Search Hacker News stories
    question: Can I search Hacker News stories by keyword?
  phrasing_ops: 10
  slug: replynodes-com-hackernews-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The jobs API from replynodes-com — 1 operation(s) for jobs.
  name: replynodes-com Jobs API
  phrasing_intents:
  - id: job_search
    intent: Search Ashby job listings
    question: How do I find remote jobs at a company in a location?
  phrasing_ops: 1
  slug: replynodes-com-jobs-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The markdown API from replynodes-com — 1 operation(s) for markdown.
  name: replynodes-com Markdown API
  phrasing_intents:
  - id: anonymous_markdown
    intent: Read a public URL as Markdown
    question: How do I turn a public web page into Markdown?
  phrasing_ops: 1
  slug: replynodes-com-markdown-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The monitors API from replynodes-com — 4 operation(s) for monitors.
  name: replynodes-com Monitors API
  phrasing_intents:
  - id: monitor_create
    intent: Create a URL monitor
    question: How do I start monitoring a website for changes?
  - id: monitor_list
    intent: List URL monitors
    question: Which URL monitors does my organization have set up?
  - id: monitor_get
    intent: Get a URL monitor
    question: What detector and frequency does a particular monitor use?
  - id: monitor_update
    intent: Update a monitor's frequency, pause or webhook
    question: Can I pause a monitor without deleting it?
  - id: monitor_changes
    intent: List a monitor's change history
    question: What changes have been made to a monitor over time?
  - id: monitor_runs
    intent: List a monitor's runs
    question: Did my monitor run successfully on its last check?
  phrasing_ops: 6
  slug: replynodes-com-monitors-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The pdf API from replynodes-com — 1 operation(s) for pdf.
  name: replynodes-com PDF API
  phrasing_intents:
  - id: pdf_document_help
    intent: Read the PDF conversion documentation
    question: What are the limits on converting a PDF to Markdown?
  - id: pdf_document_help_head
    intent: Get the PDF conversion endpoint headers
    question: What headers does the PDF conversion endpoint return?
  - id: read_document
    intent: Convert a public PDF URL to Markdown
    question: How do I convert a public PDF URL into Markdown for an AI agent?
  phrasing_ops: 3
  slug: replynodes-com-pdf-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The reddit API from replynodes-com — 6 operation(s) for reddit.
  name: replynodes-com Reddit API
  phrasing_intents:
  - id: search_posts
    intent: Search Reddit posts
    question: How do I find Reddit posts about a given topic?
  - id: subreddit_posts
    intent: List posts from a subreddit
    question: What are the latest posts in a subreddit?
  - id: post_by_id
    intent: Get a Reddit post by ID
    question: How do I fetch a single Reddit post when I have its ID?
  - id: post_by_permalink
    intent: Get a Reddit post by permalink
    question: How do I fetch a Reddit post from its permalink?
  - id: user_activity
    intent: List a user's Reddit activity
    question: What has a Reddit user posted and commented on recently?
  - id: user_posts
    intent: List a user's Reddit posts
    question: What posts has a Reddit user made?
  phrasing_ops: 6
  slug: replynodes-com-reddit-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The research API from replynodes-com — 2 operation(s) for research.
  name: replynodes-com Research API
  phrasing_intents:
  - id: anonymous_company_research
    intent: Research a company by domain
    question: How do I get a company's research profile from its domain?
  - id: anonymous_competitor_research
    intent: Research a company and its competitors
    question: How do I research a company along with its competitors?
  phrasing_ops: 2
  slug: replynodes-com-research-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The watches API from replynodes-com — 3 operation(s) for watches.
  name: replynodes-com Watches API
  phrasing_intents:
  - id: watchCreate
    intent: Create a company changes watch
    question: How do I watch a company for changes to pricing or integrations?
  - id: watchList
    intent: List company changes watches
    question: Which company changes watches exist for my organization?
  - id: watchRetrieve
    intent: Get a company changes watch
    question: What topics and frequency does a specific watch have?
  - id: watchUpdate
    intent: Update a company changes watch
    question: Can I change the topics or frequency of an existing watch?
  - id: watchEvents
    intent: List events delivered to a watch
    question: Which events did a watch receive?
  phrasing_ops: 5
  slug: replynodes-com-watches-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The web_search API from replynodes-com — 1 operation(s) for web_search.
  name: replynodes-com Web Search API
  phrasing_intents:
  - id: web_search
    intent: Search the public web
    question: How do I search the web for a fact through ReplyNodes?
  phrasing_ops: 1
  slug: replynodes-com-web-search-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The webcontext API from replynodes-com — 4 operation(s) for webcontext.
  name: replynodes-com Webcontext API
  phrasing_intents:
  - id: webcontext_scrape
    intent: Fetch a page as clean Markdown
    question: How do I turn a web page into clean Markdown?
  - id: webcontext_crawl
    intent: Crawl a site's same-origin links
    question: Can I crawl a site's internal links and pages?
  - id: webcontext_map
    intent: Discover a site's URLs
    question: What URLs does a site have, without fetching their content?
  - id: webcontext_brand
    intent: Get a site's brand identity
    question: What logos, colors and fonts does a site use?
  phrasing_ops: 4
  slug: replynodes-com-webcontext-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  description: The youtube API from replynodes-com — 7 operation(s) for youtube.
  name: replynodes-com YouTube API
  phrasing_intents:
  - id: youtube_search
    intent: Search YouTube videos
    question: How do I find a YouTube video by keyword?
  - id: youtube_video
    intent: Get a YouTube video
    question: How do I fetch the details of one YouTube video?
  - id: youtube_channel
    intent: Get a YouTube channel
    question: How do I look up a YouTube channel by ID?
  - id: youtube_comments
    intent: Get comments on a YouTube video
    question: How do I read the comments on a YouTube video?
  - id: youtube_playlist
    intent: Get a YouTube playlist
    question: How do I fetch a YouTube playlist by ID?
  - id: youtube_related
    intent: Get videos related to a YouTube video
    question: How do I find videos related to a given YouTube video?
  - id: youtube_transcript
    intent: Get a YouTube video transcript
    question: How do I get the transcript of a YouTube video?
  phrasing_ops: 7
  slug: replynodes-com-youtube-api
- baseURL: https://api.replynodes.com
  baseurl_source: declared
  conformant_ops: 1
  description: The App Store API from replynodes-com — 9 operation(s) for app store.
  name: replynodes-com App Store API
  phrasing_intents:
  - id: app
    intent: Look up one public App Store app
    question: How do I look up a public App Store application by its track id?
  - id: list
    intent: List apps from an iTunes collection
    question: How do I list the apps in a particular iTunes collection?
  - id: search
    intent: Search public App Store apps
    question: How do I search the public App Store for apps matching a keyword?
  - id: developer
    intent: List an app developer's apps
    question: How do I list every app a developer has published?
  - id: privacy
    intent: Read public App Store privacy details
    question: What data does a public App Store app collect?
  - id: suggest
    intent: Suggest App Store search terms
    question: What search terms does the App Store suggest when I type part of a word?
  - id: similar
    intent: List apps related to one app
    question: How do I find apps similar to a given app?
  - id: reviews
    intent: Read public reviews for an app
    question: What do users in a given app's country think of it?
  phrasing_ops: 9
  slug: replynodes-com-app-store-api
artifact_total: 48
common:
- group: other
  href: https://artifacts.apis.io/replynodes-com/capabilities/replynodes-com-capability-edges.yml
  title: replynodes-com Business Capability Map
  type: CapabilityMap
  url: capabilities/replynodes-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/replynodes-com/mcp/replynodes-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/replynodes-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/replynodes-com/agentic-access/replynodes-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/replynodes-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/replynodes-com/plans/replynodes-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replynodes-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/replynodes-com/rules/replynodes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/replynodes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/replynodes-com/json-ld/replynodes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/replynodes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/replynodes-com/vocabulary/replynodes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/replynodes-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/replynodes-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/replynodes-com/data-model/replynodes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replynodes-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/replynodes-com/cli/replynodes-com-cli.yml
  title: ''
  type: CLI
  url: cli/replynodes-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://replynodes.com/security/
- group: auth
  href: https://artifacts.apis.io/replynodes-com/authentication/replynodes-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replynodes-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/replynodes-com/errors/replynodes-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/replynodes-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/replynodes-com/conformance/replynodes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replynodes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/replynodes-com/llms/replynodes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replynodes-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/replynodes-com/mcp/replynodes-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/replynodes-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/replynodes-com/well-known/replynodes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replynodes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/replynodes-com/hosts/replynodes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replynodes-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/replynodes-com/packages/replynodes-com-packages.yml
  title: ''
  type: SDKs
  url: packages/replynodes-com-packages.yml
- group: build
  href: https://artifacts.apis.io/replynodes-com/packages/replynodes-com-packages.yml
  title: ''
  type: Packages
  url: packages/replynodes-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://replynodes.com/security/
- group: start
  title: ''
  type: Login
  url: https://platform.replynodes.com/sign-in
- group: auth
  href: https://artifacts.apis.io/replynodes-com/security/replynodes-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/replynodes-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/replynodes-com/security/replynodes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replynodes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://replynodes.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://replynodes.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://replynodes.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://replynodes.com/api/openapi/
- group: start
  title: ''
  type: GettingStarted
  url: https://replynodes.com/quickstart.md
- group: operate
  title: ''
  type: Support
  url: https://replynodes.com/support/
- group: company
  title: ''
  type: Blog
  url: https://replynodes.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replynodes
- group: commercial
  title: ''
  type: Pricing
  url: https://replynodes.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replynodes.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replynodes.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/replynodes-com/terms/replynodes-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replynodes-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replynodes-com/privacy/replynodes-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replynodes-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/replynodes-com/eligibility/replynodes-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/replynodes-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/replynodes-com/data-license/replynodes-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/replynodes-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/brand-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-youtube-research
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-google-play-research
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-brand-intelligence
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-brand-search
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-app-store-research
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-brand-profile
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-brand-styleguide
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-brand-fonts
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-competitor-research
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-web-search
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-web-scraping
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/replynodes/replynodes-reddit-research
created: '2026-10-30'
description: ReplyNodes provides a read‑only web context API for AI agents, enabling them to search, scrape and read public web, social and app data through a single REST API or remote MCP server. It offers endpoints for logo retrieval, markdown conversion, brand data, and Clearbit‑style logo alternatives. The service is designed for teams building AI products, agents, and workflows, delivering structured web data without the need for custom scraping infrastructure.
finops:
- has_sources: true
  method: derived
  name: replynodes-com Finops
  primary_unit: ''
  service_category: ''
  slug: replynodes-com-finops
  template: true
image: https://replynodes.com/og-image.png
json_schemas:
- name: AgentStatus
  property_count: 2
  slug: replynodes-com-agent-status
- name: AppResponse
  property_count: 2
  slug: replynodes-com-app-response
- name: BrandRetrieveResponse
  property_count: 2
  slug: replynodes-com-brand-retrieve-response
- name: BrandStyleguideResponse
  property_count: 2
  slug: replynodes-com-brand-styleguide-response
- name: CCIEventEnvelope
  property_count: 2
  slug: replynodes-com-ccievent-envelope
- name: CCIEventPage
  property_count: 2
  slug: replynodes-com-ccievent-page
- name: CCIHistoryEnvelope
  property_count: 2
  slug: replynodes-com-ccihistory-envelope
- name: CCIIntelligenceEnvelope
  property_count: 2
  slug: replynodes-com-cciintelligence-envelope
- name: GatewayResponseMeta
  property_count: 8
  slug: replynodes-com-gateway-response-meta
- name: JobSearchResponse
  property_count: 2
  slug: replynodes-com-job-search-response
- name: MarkdownJsonResponse
  property_count: 2
  slug: replynodes-com-markdown-json-response
- name: MonitorUpdateRequest
  property_count: 3
  slug: replynodes-com-monitor-update-request
- name: RedditResponse
  property_count: 0
  slug: replynodes-com-reddit-response
- name: ResearchWorkflowResponse
  property_count: 2
  slug: replynodes-com-research-workflow-response
- name: WatchCreateRequest
  property_count: 4
  slug: replynodes-com-watch-create-request
- name: WatchEnvelope
  property_count: 2
  slug: replynodes-com-watch-envelope
- name: WatchPage
  property_count: 2
  slug: replynodes-com-watch-page
- name: WatchUpdateRequest
  property_count: 4
  slug: replynodes-com-watch-update-request
- name: WebContextBrandResponse
  property_count: 2
  slug: replynodes-com-web-context-brand-response
- name: WebSearchResponse
  property_count: 2
  slug: replynodes-com-web-search-response
jsonld:
- class_count: 87
  name: Replynodes Com Context
  property_count: 233
  slug: replynodes-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.replynodes.com.
  name: replynodes-com MCP Server
  slug: replynodes-com-mcp-yml
modified: '2026-10-30'
name: replynodes-com
nav: Providers
network: true
overview: 'replynodes-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Brand API, Company Changes API, Discovery API, and 14 more. Tagged areas include Company, Artificial Intelligence, Web Data, MCP, and Read Only.


  The replynodes-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  replynodes-com''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 46 more developer resources.'
plans:
- name: replynodes-com Plans Pricing
  plan_count: 3
  slug: replynodes-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: replynodes-com Rate Limits
  slug: replynodes-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: replynodes-com API Rules
  rule_count: 12
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 4
  slug: replynodes-com-rules
score:
  band: strong
  composite: 63.0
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
    base: 61.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.01
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 78.4
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/replynodes-com/replynodes-com-2026-11-03T142157.png
security:
- kind: authentication
  name: replynodes-com Authentication
  slug: replynodes-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: replynodes-com Domain Security
  slug: replynodes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: replynodes-com Trust Center
  slug: replynodes-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: search
  slug: replynodes-com-search
  url: https://artifacts.apis.io/replynodes-com/skills/replynodes-com-search.md
slug: replynodes-com
tags:
- Company
- Artificial Intelligence
- Web Data
- MCP
- Read Only
website: https://replynodes.com/
---
