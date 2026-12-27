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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
api_count: 15
apis:
- description: Ahrefs' hosted, remote Model Context Protocol server, which lets AI agents query the Ahrefs API on behalf of a signed-in Ahrefs account. Streamable HTTP transport, OAuth 2.0 with PKCE (scope apiv3-mcp
  name: Ahrefs MCP Server
  slug: mcp
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The AI visibility API from Ahrefs — 3 operation(s) for ai visibility.
  name: Ahrefs AI visibility API
  phrasing_intents:
  - id: ai-responses
    intent: Get AI visibility responses
    question: How do I get the AI responses that mention my brand?
  - id: postAiResponses
    intent: Search AI visibility responses
    question: How do I search AI responses for a brand?
  - id: cited-pages
    intent: Get pages that cite a brand
    question: Which pages cite my brand in their AI responses?
  - id: postCitedPages
    intent: Search cited pages
    question: How do I search the pages that cite my brand?
  - id: cited-domains
    intent: Get domains that cite a brand
    question: Which domains cite my brand in their AI responses?
  - id: postCitedDomains
    intent: Search citing domains
    question: How do I search the domains that cite my brand?
  phrasing_ops: 6
  slug: ahrefs-ai-visibility-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: GSC anonymous queries data
  name: Ahrefs Anonymous queries API
  phrasing_intents:
  - id: anonymous-queries
    intent: Get anonymous search queries for a site
    question: What anonymous queries are people typing for my site?
  phrasing_ops: 1
  slug: ahrefs-anonymous-queries-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: Backlinks data
  name: Ahrefs Backlinks profile API
  phrasing_intents:
  - id: all-backlinks
    intent: List all backlinks to a site
    question: How many backlinks point to my site?
  - id: broken-backlinks
    intent: List broken backlinks to a site
    question: Which backlinks to my site are broken?
  - id: refdomains
    intent: List referring domains
    question: Which domains link to my site?
  - id: anchors
    intent: List anchor text used in backlinks
    question: What anchor text do other sites use when linking to my page?
  phrasing_ops: 4
  slug: ahrefs-backlinks-profile-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: Batch Analysis table
  name: Ahrefs Batch Analysis API
  phrasing_intents:
  - id: batch-analysis
    intent: Run a batch analysis of targets
    question: How do I get backlink and traffic data for a list of websites at once?
  - id: batch-analysis.batch-analysis
    intent: Run a batch analysis on the nested endpoint
    question: Is there a second batch-analysis endpoint that takes the same fields?
  phrasing_ops: 2
  slug: ahrefs-batch-analysis-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Brand Radar prompts API from Ahrefs — 2 operation(s) for brand radar prompts.
  name: Ahrefs Brand Radar prompts API
  phrasing_intents:
  - id: brand-radar-prompts
    intent: Get Brand Radar prompts for a report
    question: What custom prompts are set up in my Brand Radar report?
  - id: postBrandRadarPrompts
    intent: Set custom Brand Radar prompts
    question: How do I add my own custom prompts to Brand Radar?
  - id: brand-radar-prompts-delete
    intent: Delete Brand Radar prompts
    question: How do I remove custom prompts from Brand Radar?
  phrasing_ops: 3
  slug: ahrefs-brand-radar-prompts-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Brand radar reports API from Ahrefs — 1 operation(s) for brand radar reports.
  name: Ahrefs Brand radar reports API
  phrasing_intents:
  - id: brand-radar-reports
    intent: List Brand Radar reports
    question: Which Brand Radar reports have I created?
  - id: postBrandRadarReports
    intent: Create a Brand Radar report
    question: How do I generate a Brand Radar report for my brand?
  - id: patchBrandRadarReports
    intent: Change a Brand Radar report's prompts frequency
    question: Can I change how often a Brand Radar report prompts?
  phrasing_ops: 3
  slug: ahrefs-brand-radar-reports-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Channels API from Ahrefs — 2 operation(s) for channels.
  name: Ahrefs Channels API
  phrasing_intents:
  - id: channels
    intent: List my social media channels
    question: Which social media channels have I connected to Ahrefs?
  - id: channel-metrics
    intent: Get social media metrics for a date range
    question: How many followers did a social channel gain between two dates?
  phrasing_ops: 2
  slug: ahrefs-channels-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Competitors API from Ahrefs — 2 operation(s) for competitors.
  name: Ahrefs Competitors API
  phrasing_intents:
  - id: project-competitors
    intent: List competitors in a Rank Tracker project
    question: Which competitors are already in my Rank Tracker project?
  - id: postProjectCompetitors
    intent: Add competitors to a Rank Tracker project
    question: How do I add new competitors to my Rank Tracker project?
  - id: project-competitors-delete
    intent: Remove competitors from a Rank Tracker project
    question: How do I remove competitors from my Rank Tracker project?
  phrasing_ops: 3
  slug: ahrefs-competitors-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: Data from competitors
  name: Ahrefs Competitors Overview API
  phrasing_intents:
  - id: competitors-overview
    intent: Compare competitors' rankings
    question: How are my competitors ranked against my keywords on mobile and desktop?
  - id: competitors-pages
    intent: List competitors' top pages
    question: Which of my competitors' pages rank for my keywords?
  - id: competitors-domains
    intent: Compare competitors' domains
    question: Which domains are my competitors, ranked by traffic?
  - id: competitors-stats
    intent: Compare competitors' keyword performance
    question: How do I compare my competitors' keyword rankings and traffic?
  phrasing_ops: 4
  slug: ahrefs-competitors-overview-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  conformant_ops: 2
  description: The Crawler API from Ahrefs — 2 operation(s) for crawler.
  name: Ahrefs Crawler API
  phrasing_intents:
  - id: crawler-ips
    intent: Get the IP addresses of Ahrefs crawlers
    question: Which IP addresses do Ahrefs crawlers use?
  - id: crawler-ip-ranges
    intent: Get the IP ranges of Ahrefs crawlers
    question: What IP ranges does Ahrefs use for crawling?
  phrasing_ops: 2
  slug: ahrefs-crawler-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Domain Rating API from Ahrefs — 2 operation(s) for domain rating.
  name: Ahrefs Domain Rating API
  phrasing_intents:
  - id: domain-rating-free
    intent: Get a domain's Domain Rating
    question: What is the Domain Rating of a website?
  - id: domain-rating-top-domains
    intent: List the top domains by Domain Rating
    question: Which websites have the highest Domain Rating?
  phrasing_ops: 2
  slug: ahrefs-domain-rating-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Geography API from Ahrefs — 8 operation(s) for geography.
  name: Ahrefs Geography API
  phrasing_intents:
  - id: cities
    intent: List cities by visitors or pageviews
    question: Which cities send the most visitors to my site?
  - id: cities-chart
    intent: Chart visitors by city
    question: Can I chart visitors from each city over time?
  - id: continents
    intent: List continents by visitors or pageviews
    question: Which continents send the most visitors to my site?
  - id: continents-chart
    intent: Chart visitors by continent
    question: Can I chart visitors from each continent over time?
  - id: countries
    intent: List countries by visitors or pageviews
    question: Which countries send the most visitors to my site?
  - id: countries-chart
    intent: Chart visitors by country
    question: Can I chart visitors from each country over time?
  - id: languages
    intent: List languages by visitors or pageviews
    question: Which languages do my visitors use most?
  - id: languages-chart
    intent: Chart visitors by language
    question: Can I chart visitors by language over time?
  phrasing_ops: 8
  slug: ahrefs-geography-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: Keyword ideas reports
  name: Ahrefs Keyword ideas API
  phrasing_intents:
  - id: matching-terms
    intent: Find keyword ideas matching a term
    question: What keyword ideas match a search term in a given country?
  - id: related-terms
    intent: Find related keywords for a term
    question: Which keywords do top-ranking pages for a term also rank for?
  - id: search-suggestions
    intent: Get search suggestions for a keyword
    question: What autocomplete suggestions come up when I type a keyword?
  phrasing_ops: 3
  slug: ahrefs-keyword-ideas-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Keyword lists API from Ahrefs — 2 operation(s) for keyword lists.
  name: Ahrefs Keyword lists API
  phrasing_intents:
  - id: keyword-list-keywords
    intent: List keywords in a keyword list
    question: What keywords are in one of my keyword lists?
  - id: putKeywordListKeywords
    intent: Replace keywords in a keyword list
    question: How do I overwrite a keyword list with a new set of keywords?
  - id: keyword-list-keywords-delete
    intent: Remove keywords from a keyword list
    question: How do I remove specific keywords from a keyword list?
  phrasing_ops: 3
  slug: ahrefs-keyword-lists-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: GSC keywords data
  name: Ahrefs Keywords API
  phrasing_intents:
  - id: keyword-history
    intent: Get keyword ranking history
    question: How has a keyword's ranking changed over time?
  - id: keywords
    intent: Get keyword rankings
    question: What are the top keywords driving traffic to my site?
  - id: project-keywords
    intent: List keywords in a Rank Tracker project
    question: Which keywords are tracked in my Rank Tracker project?
  - id: putProjectKeywords
    intent: Add keywords to a Rank Tracker project
    question: How do I add new keywords to a Rank Tracker project?
  - id: project-keywords-delete
    intent: Remove keywords from a Rank Tracker project
    question: How do I stop tracking keywords in a Rank Tracker project?
  - id: project-keywords-tags
    intent: Tag keywords in a Rank Tracker project
    question: How do I tag keywords in a Rank Tracker project?
  - id: project-keywords-tags-delete
    intent: Untag keywords in a Rank Tracker project
    question: How do I remove tags from keywords in a Rank Tracker project?
  phrasing_ops: 7
  slug: ahrefs-keywords-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Limits and usage API from Ahrefs — 1 operation(s) for limits and usage.
  name: Ahrefs Limits and usage API
  phrasing_intents:
  - id: limits-and-usage
    intent: Get API limits and usage
    question: What are my current API limits and how much of each have I used?
  phrasing_ops: 1
  slug: ahrefs-limits-and-usage-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Locations and languages API from Ahrefs — 1 operation(s) for locations and languages.
  name: Ahrefs Locations and languages API
  phrasing_intents:
  - id: locations
    intent: List locations and languages
    question: Which locations and languages can I target for a country?
  phrasing_ops: 1
  slug: ahrefs-locations-and-languages-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The MCP API from Ahrefs — 7 operation(s) for mcp.
  name: Ahrefs MCP API
  phrasing_intents:
  - id: projects
    intent: List my projects
    question: Which projects do I have access to in Ahrefs?
  - id: project-keywords
    intent: List keywords in a Rank Tracker project
    question: What keywords are tracked in one of my Rank Tracker projects?
  - id: keyword-list-keywords
    intent: List keywords in a keyword list
    question: Which keywords are in a keyword list?
  - id: project-competitors
    intent: List competitors of a Rank Tracker project
    question: Who are the competitors of my Rank Tracker project?
  - id: locations
    intent: List available locations and languages
    question: Which countries and languages can I target for keyword tracking?
  - id: brand-radar-prompts
    intent: List Brand Radar prompts
    question: What prompts does Brand Radar use for a report?
  - id: brand-radar-reports
    intent: List Brand Radar reports
    question: Which Brand Radar reports have I created?
  phrasing_ops: 7
  slug: ahrefs-mcp-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: Organic search data
  name: Ahrefs Organic search API
  phrasing_intents:
  - id: organic-keywords
    intent: Get a site's organic keywords
    question: Which keywords is a website ranking for organically?
  - id: organic-competitors
    intent: Find a site's organic competitors
    question: Who are the top competitors for a website in a given country?
  - id: top-pages
    intent: List a site's top organic pages
    question: Which pages on a website get the most organic traffic?
  phrasing_ops: 3
  slug: ahrefs-organic-search-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: Outgoing links data
  name: Ahrefs Outgoing links API
  phrasing_intents:
  - id: linkeddomains
    intent: List external domains linking to a site
    question: Which external domains link to my site?
  - id: linked-anchors-external
    intent: List external anchor text for a site
    question: What anchor text do external sites use to link to my page?
  - id: linked-anchors-internal
    intent: List internal anchor text for a site
    question: What anchor text do my own pages use to link to each other?
  phrasing_ops: 3
  slug: ahrefs-outgoing-links-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Overview API from Ahrefs — 29 operation(s) for overview.
  name: Ahrefs Overview API
  phrasing_intents:
  - id: impressions-overview
    intent: Get AI chatbot impressions for brands
    question: How many times has my brand been mentioned in AI chatbot responses?
  - id: postImpressionsOverview
    intent: Post a brand search for AI chatbot impressions
    question: Can I send brand names in a POST body to get AI chatbot impressions?
  - id: citations-overview
    intent: Get citations for brands in AI chatbot responses
    question: Which websites cite my brand in AI chatbot responses?
  - id: mentions-overview
    intent: Get mentions of brands in AI chatbot responses
    question: How often is my brand mentioned in AI chatbot responses?
  - id: postMentionsOverview
    intent: Get visibility mentions overview per prompt
    question: Which brands are most mentioned in AI overviews for my prompt?
  - id: sov-overview
    intent: Get share of voice for brands in AI chatbot responses
    question: What share of voice does my brand hold in AI chatbot responses?
  - id: postSovOverview
    intent: Get share of voice overview per prompt
    question: How much voice does each brand hold on my prompt?
  - id: performance-history
    intent: Get Google Search Console performance history
    question: How has my site's search performance changed over time?
  phrasing_ops: 32
  slug: ahrefs-overview-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Overview history API from Ahrefs — 4 operation(s) for overview history.
  name: Ahrefs Overview history API
  phrasing_intents:
  - id: impressions-history
    intent: Get a brand's AI chatbot impressions over time
    question: How has my brand's visibility in AI chatbots changed over the last quarter?
  - id: postImpressionsHistory
    intent: Post a batch of brands for AI chatbot impressions
    question: Can I request AI chatbot impressions for several brands in one request?
  - id: citations-history
    intent: Get a brand's AI citations over time
    question: How often is my brand cited in AI chatbot responses over time?
  - id: mentions-history
    intent: Get a brand's AI mentions over time
    question: How many times has my brand been mentioned in AI chatbot responses?
  - id: postMentionsHistory
    intent: Post a batch of brands for AI mentions
    question: Can I request AI mentions for many brands at once?
  - id: sov-history
    intent: Get a brand's share of voice in AI chatbots
    question: What share of AI chatbot mentions does my brand hold versus competitors?
  - id: postSovHistory
    intent: Post a batch of brands for AI share of voice
    question: Can I request AI share of voice for several brands in one request?
  phrasing_ops: 7
  slug: ahrefs-overview-history-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Page content API from Ahrefs — 1 operation(s) for page content.
  name: Ahrefs Page content API
  phrasing_intents:
  - id: page-content
    intent: Get a page's text or HTML for Site Audit
    question: Can I pull the rendered HTML of a page from Site Audit?
  phrasing_ops: 1
  slug: ahrefs-page-content-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Page explorer API from Ahrefs — 1 operation(s) for page explorer.
  name: Ahrefs Page explorer API
  phrasing_intents:
  - id: page-explorer
    intent: Explore pages in a Site Audit project
    question: Which pages in my Site Audit project have a specific issue?
  phrasing_ops: 1
  slug: ahrefs-page-explorer-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: GSC pages data
  name: Ahrefs Pages API
  phrasing_intents:
  - id: page-history
    intent: Get page performance history
    question: How has a page's impressions and clicks changed over time?
  - id: pages
    intent: List pages matching a filter
    question: Which pages in my site rank for a keyword?
  - id: pages-by-backlinks
    intent: Find pages with the most backlinks
    question: Which pages get the most backlinks to my site?
  - id: pages-by-internal-links
    intent: Find pages with the most internal links
    question: Which pages link to each other most often?
  - id: crawled-pages
    intent: List pages the crawler found
    question: Which pages did the crawler crawl on my site?
  - id: entry-pages
    intent: List pages visitors entered the site on
    question: Which pages do visitors land on first?
  - id: entry-pages-chart
    intent: Chart pages visitors entered the site on
    question: Can I chart the top entry pages over time?
  - id: exit-pages
    intent: List pages visitors left the site from
    question: Which pages do visitors leave my site from?
  phrasing_ops: 11
  slug: ahrefs-pages-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: Paid search data
  name: Ahrefs Paid search API
  phrasing_intents:
  - id: paid-pages
    intent: List paid search pages for a domain
    question: Which paid search pages does a domain appear on?
  phrasing_ops: 1
  slug: ahrefs-paid-search-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Posts API from Ahrefs — 5 operation(s) for posts.
  name: Ahrefs Posts API
  phrasing_intents:
  - id: authors
    intent: List social media authors
    question: Which social media authors have posted content?
  - id: activity-history
    intent: Get a post's activity history
    question: What has happened to a social media post over time?
  - id: posts
    intent: List social media posts
    question: Which social media posts are scheduled or published?
  - id: post-metrics
    intent: Get social media post performance
    question: How many likes and shares did a social media post get?
  - id: post
    intent: Create a social media post
    question: How do I schedule a social media post?
  - id: deletePost
    intent: Delete a social media post
    question: How do I remove a social media post?
  - id: patchPost
    intent: Update a social media post
    question: How do I change the text of a scheduled social media post?
  phrasing_ops: 7
  slug: ahrefs-posts-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Projects API from Ahrefs — 3 operation(s) for projects.
  name: Ahrefs Projects API
  phrasing_intents:
  - id: projects
    intent: List my projects
    question: Which projects do I have in Ahrefs?
  - id: postProjects
    intent: Create a new project
    question: How do I create a new project for a website?
  - id: deleteProjects
    intent: Delete projects
    question: How do I delete several projects at once?
  - id: update-project
    intent: Change a project's access or folder
    question: How do I change who can access a project?
  - id: issues
    intent: List issues found in a site audit
    question: What issues did a site audit find?
  phrasing_ops: 5
  slug: ahrefs-projects-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: SERP Overview data
  name: Ahrefs SERP Overview API
  phrasing_intents:
  - id: serp-overview.serp-overview
    intent: Get a SERP overview for a keyword
    question: How many organic and paid results does a keyword have in a given country?
  phrasing_ops: 1
  slug: ahrefs-serp-overview-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The Traffic Sources API from Ahrefs — 8 operation(s) for traffic sources.
  name: Ahrefs Traffic Sources API
  phrasing_intents:
  - id: source-channels
    intent: List traffic sources by channel
    question: Which traffic channels send the most visitors to my site?
  - id: source-channels-chart
    intent: Chart traffic sources over time
    question: How has each traffic channel performed over time?
  - id: sources
    intent: List referring sources
    question: Which referring sources send the most visitors?
  - id: sources-chart
    intent: Chart referring sources over time
    question: How have referring sources changed over time?
  - id: referrers
    intent: List referring domains
    question: Which domains send the most traffic to my site?
  - id: referrers-chart
    intent: Chart referring domains over time
    question: How have referrers changed over time?
  - id: utm-params
    intent: List traffic by UTM parameter
    question: How does traffic break down by UTM parameter?
  - id: utm-params-chart
    intent: Chart traffic by UTM parameter
    question: How has traffic from a given UTM parameter changed over time?
  phrasing_ops: 8
  slug: ahrefs-traffic-sources-api
- baseURL: https://api.ahrefs.com/v3
  baseurl_source: declared
  description: The User Agents API from Ahrefs — 10 operation(s) for user agents.
  name: Ahrefs User Agents API
  phrasing_intents:
  - id: browsers
    intent: List browsers used to visit a site
    question: Which browsers drive the most visitors to my site?
  - id: browsers-chart
    intent: Chart browser usage over time
    question: How has browser usage changed over time?
  - id: browser-versions
    intent: List browser versions used to visit a site
    question: Which browser versions are most popular on my site?
  - id: browser-versions-chart
    intent: Chart browser versions over time
    question: How has usage of specific browser versions changed over time?
  - id: devices
    intent: List devices used to visit a site
    question: Which devices visit my site most often?
  - id: devices-chart
    intent: Chart device usage over time
    question: How has device usage changed over time?
  - id: operating-systems
    intent: List operating systems used to visit a site
    question: Which operating systems visit my site most often?
  - id: operating-systems-chart
    intent: Chart operating system usage over time
    question: How has operating system usage changed over time?
  phrasing_ops: 10
  slug: ahrefs-user-agents-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Brand radar.
  name: Ahrefs Brand Radar API
  phrasing_intents:
  - id: brand-radar.ai-responses
    intent: Get AI search responses for a brand
    question: How do I see how often my brand is mentioned in AI chatbot responses?
  - id: brand-radar.ai-responses.post
    intent: Get AI responses spotting your brand
    question: Which AI chatbots mention my brand and what do they say?
  - id: brand-radar.impressions-overview
    intent: Get an overview of AI impressions
    question: How many times has my brand been mentioned in AI responses overall?
  - id: brand-radar.impressions-overview.post
    intent: Get impressions for your brand across AI chatbots
    question: How many times do AI chatbots mention my brand?
  - id: brand-radar.citations-overview
    intent: Get an overview of AI citations
    question: How many times has my brand been cited in AI responses?
  - id: brand-radar.mentions-overview
    intent: Get brand mentions in AI chatbots (GET)
    question: Which AI chatbots are mentioning my brand and how many times?
  - id: brand-radar.mentions-overview.post
    intent: Get brand mentions in AI chatbots (POST)
    question: Can I get brand mention counts per chatbot model with a POST request?
  - id: brand-radar.sov-overview
    intent: Get current share of voice for brands
    question: Which brands hold the biggest slice of AI answers in my niche right now?
  phrasing_ops: 20
  slug: ahrefs-brand-radar-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Fetch data from GSC Insights reports
  name: Ahrefs GSC Insights API
  phrasing_intents:
  - id: gsc.performance-history
    intent: Get Google Search Console performance history
    question: How has my site performed in Google Search over a date range?
  - id: gsc.positions-history
    intent: Get Google Search Console positions history
    question: How have my rankings changed over time in Google Search?
  - id: gsc.pages-history
    intent: Get Google Search Console pages history
    question: How has traffic to specific pages changed over time?
  - id: gsc.performance-by-device
    intent: Get Google Search Console performance by device
    question: How does my site perform on mobile versus desktop in Google Search?
  - id: gsc.metrics-by-country
    intent: Rank country traffic for pages
    question: Which countries report the most impressions on my site's pages?
  - id: gsc.ctr-by-position
    intent: Get Google Search Console CTR by position
    question: What is the click-through rate for my site at each Google Search position?
  - id: gsc.performance-by-position
    intent: Get Google Search Console performance by position
    question: How do my impressions and clicks vary by search position?
  - id: gsc.keyword-history
    intent: Get Google Search Console keyword history
    question: How have my rankings for specific keywords changed over time?
  phrasing_ops: 12
  slug: ahrefs-gsc-insights-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Fetch data from Keywords Explorer reports
  name: Ahrefs Keywords Explorer API
  phrasing_intents:
  - id: keywords-explorer.overview
    intent: Get keyword metrics for a list of keywords
    question: What is the search volume and CPC for a set of keywords in a given country?
  - id: keywords-explorer.volume-history
    intent: Get a keyword's monthly search volume history
    question: How has a keyword's monthly search volume changed over time?
  - id: keywords-explorer.volume-by-country
    intent: Compare a keyword's volume across countries
    question: How does a keyword's search volume compare in different countries?
  - id: keywords-explorer.matching-terms
    intent: Find keyword ideas matching a phrase
    question: What are other keyword ideas that match a phrase I have in mind?
  - id: keywords-explorer.related-terms
    intent: Find related keywords for a phrase
    question: What keywords do the top-ranking pages for a phrase also rank for?
  - id: keywords-explorer.search-suggestions
    intent: Get Google search suggestions for a keyword
    question: What does Google autocomplete suggest for a keyword?
  phrasing_ops: 6
  slug: ahrefs-keywords-explorer-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Project management.
  name: Ahrefs Management API
  phrasing_intents:
  - id: management.projects
    intent: List my projects
    question: Which projects do I have in Ahrefs?
  - id: management.projects.post
    intent: Create a project
    question: How do I create a new project for a website?
  - id: management.projects.delete
    intent: Delete projects
    question: How do I delete projects I no longer need?
  - id: management.update-project
    intent: Change a project's access or folder
    question: How do I change who can see a project?
  - id: management.project-keywords
    intent: List keywords in a project
    question: Which keywords are tracked in a project?
  - id: management.project-keywords.put
    intent: Add keywords to a project
    question: How do I add new keywords to a Rank Tracker project?
  - id: management.project-keywords-delete
    intent: Remove keywords from a project
    question: How do I stop tracking keywords in a project?
  - id: management.project-keywords-tags
    intent: Tag keywords in a project
    question: How do I tag keywords in a Rank Tracker project?
  phrasing_ops: 22
  slug: ahrefs-management-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  conformant_ops: 2
  description: Free endpoints that don't require an Ahrefs subscription, or require a free/public APIv3 key
  name: Ahrefs Public API
  phrasing_intents:
  - id: public.crawler-ips
    intent: List the IP addresses of Ahrefs crawlers
    question: Which IP addresses do Ahrefs crawlers come from?
  - id: public.crawler-ip-ranges
    intent: List the IP ranges of Ahrefs crawlers
    question: What IP ranges does Ahrefs use for crawling?
  - id: public.domain-rating-free
    intent: Get a domain's Domain Rating
    question: What is the Domain Rating of a website?
  - id: public.domain-rating-top-domains
    intent: List the top domains by Domain Rating
    question: Which domains have the highest Domain Rating?
  phrasing_ops: 4
  slug: ahrefs-public-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Rank tracker.
  name: Ahrefs Rank Tracker API
  phrasing_intents:
  - id: rank-tracker.overview
    intent: Get the Rank Tracker overview
    question: How is my site performing in Rank Tracker for a given date?
  - id: rank-tracker.competitors-overview
    intent: Compare competitors ranking in a project
    question: How do my site's rankings compare with competitors on mobile vs desktop?
  - id: rank-tracker.competitors-pages
    intent: Get a competitor's top pages
    question: What pages of my competitors rank for my keywords?
  - id: rank-tracker.competitors-domains
    intent: Get a competitor's domains
    question: Which competitor domains rank for my keywords?
  - id: rank-tracker.serp-overview
    intent: Get a keyword's SERP overview
    question: What does the SERP look like for a tracked keyword?
  - id: rank-tracker.competitors-stats
    intent: Get competitors' traffic metrics
    question: How much traffic do my competitors get compared with my site?
  phrasing_ops: 6
  slug: ahrefs-rank-tracker-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Site audit.
  name: Ahrefs Site Audit API
  phrasing_intents:
  - id: site-audit.projects
    intent: Get Site Audit project health scores
    question: How healthy is my site according to Site Audit?
  - id: site-audit.page-content
    intent: Get a page's text or HTML from Site Audit
    question: Can I get the text or rendered HTML of a page Site Audit crawled?
  - id: site-audit.issues
    intent: List Site Audit issues
    question: Which issues does Site Audit find on my site?
  - id: site-audit.page-explorer
    intent: Explore Site Audit pages affected by an issue
    question: Which pages are affected by a particular Site Audit issue?
  phrasing_ops: 4
  slug: ahrefs-site-audit-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Fetch data from Site Explorer reports
  name: Ahrefs Site Explorer API
  phrasing_intents:
  - id: site-explorer.domain-rating
    intent: Get a domain's rating
    question: What is the domain rating of a website?
  - id: site-explorer.backlinks-stats
    intent: Get backlink statistics
    question: How many backlinks does a site have?
  - id: site-explorer.outlinks-stats
    intent: Get outgoing link statistics
    question: How many outgoing links does a site have?
  - id: site-explorer.metrics
    intent: Get a site's traffic and keyword metrics
    question: How much organic traffic does a site get?
  - id: site-explorer.ai-responses-count
    intent: Count AI search responses for a site
    question: How many AI search responses does a site get?
  - id: site-explorer.refdomains-history
    intent: Get a site's referring domains over time
    question: How has a site's referring domains changed over time?
  - id: site-explorer.domain-rating-history
    intent: Get a site's domain rating history
    question: How has a site's domain rating trended over time?
  - id: site-explorer.url-rating-history
    intent: Get a page's URL rating history
    question: How has a single page's URL rating changed over time?
  phrasing_ops: 28
  slug: ahrefs-site-explorer-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Social Media Management.
  name: Ahrefs Social Media API
  phrasing_intents:
  - id: social-media.channels
    intent: List social media channels
    question: Which social media channels do I have access to?
  - id: social-media.authors
    intent: List social media authors
    question: Who are the authors on my social media channels?
  - id: social-media.activity-history
    intent: Get a post's activity history
    question: How has a particular social media post been performing over time?
  - id: social-media.posts
    intent: List social media posts
    question: What social media posts have I published?
  - id: social-media.channel-metrics
    intent: Get social media channel metrics
    question: How are my social media channels performing?
  - id: social-media.post-metrics
    intent: Get metrics for a social media post
    question: How did a specific social media post perform?
  - id: social-media.post
    intent: Publish a social media post
    question: How do I publish a post to my social media channels?
  - id: social-media.post.delete
    intent: Delete a social media post
    question: How do I delete a social media post?
  phrasing_ops: 9
  slug: ahrefs-social-media-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Subscription information.
  name: Ahrefs Subscription Information API
  phrasing_intents:
  - id: subscription-info.limits-and-usage
    intent: Check my API limits and usage
    question: How many API units have I used and how many are left?
  phrasing_ops: 1
  slug: ahrefs-subscription-information-api
- baseURL: https://api.ahrefs.com/mcp/mcp
  baseurl_source: declared
  description: Web_analytics.
  name: Ahrefs Web Analytics API
  phrasing_intents:
  - id: web-analytics.stats
    intent: Get overall web analytics stats
    question: How many pageviews and visitors did my site get?
  - id: web-analytics.chart
    intent: Chart web analytics over time
    question: Can I chart my web analytics by day or week?
  - id: web-analytics.browsers
    intent: List web analytics by browser
    question: Which browsers drive the most traffic to my site?
  - id: web-analytics.browsers-chart
    intent: Chart web analytics by browser
    question: Can I chart web analytics for specific browsers over time?
  - id: web-analytics.browser-versions
    intent: List web analytics browser versions
    question: Which browsers drive the most visitors to my site?
  - id: web-analytics.browser-versions-chart
    intent: Chart web analytics browser versions
    question: Can I chart browser usage over time for a project?
  - id: web-analytics.cities
    intent: List web analytics by city
    question: Which cities send the most traffic to my site?
  - id: web-analytics.cities-chart
    intent: Chart web analytics by city
    question: Can I chart web analytics for specific cities over time?
  phrasing_ops: 34
  slug: ahrefs-web-analytics-api
artifact_total: 69
collections:
- collection_type: open
  name: Batch Analysis
  slug: open-ahrefs-batch-analysis
- collection_type: open
  name: Brand Radar
  slug: open-ahrefs-brand-radar
- collection_type: open
  name: GSC Insights
  slug: open-ahrefs-gsc
- collection_type: open
  name: Keywords Explorer
  slug: open-ahrefs-keywords-explorer
- collection_type: open
  name: Management
  slug: open-ahrefs-management
- collection_type: open
  name: Public
  slug: open-ahrefs-public
- collection_type: open
  name: Rank Tracker
  slug: open-ahrefs-rank-tracker
- collection_type: open
  name: SERP Overview
  slug: open-ahrefs-serp-overview
- collection_type: open
  name: Site Audit
  slug: open-ahrefs-site-audit
- collection_type: open
  name: Site Explorer
  slug: open-ahrefs-site-explorer
- collection_type: open
  name: Social Media
  slug: open-ahrefs-social-media
- collection_type: open
  name: Subscription Information
  slug: open-ahrefs-subscription-info
- collection_type: open
  name: Web Analytics
  slug: open-ahrefs-web-analytics
common:
- group: other
  href: https://artifacts.apis.io/ahrefs/capabilities/ahrefs-capability-edges.yml
  title: Ahrefs Business Capability Map
  type: CapabilityMap
  url: capabilities/ahrefs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ahrefs/overlays/ahrefs-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ahrefs-api-v3-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://ahrefs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ahrefs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ahrefs.com/docs/api/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ahrefs.com/en/api/reference/site-explorer
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ahrefs.com/docs/api/reference/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.ahrefs.com/en/
- group: company
  title: ''
  type: Blog
  url: https://ahrefs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ahrefs
- group: commercial
  title: ''
  type: Pricing
  url: https://ahrefs.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ahrefs.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ahrefs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ahrefs.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/ahrefs/changelog/ahrefs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ahrefs-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ahrefs/authentication/ahrefs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ahrefs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ahrefs/scopes/ahrefs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ahrefs-scopes.yml
- group: operate
  href: https://artifacts.apis.io/ahrefs/rate-limits/ahrefs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ahrefs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ahrefs/plans/ahrefs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ahrefs-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/ahrefs/packages/ahrefs-packages.yml
  title: ''
  type: Packages
  url: packages/ahrefs-packages.yml
- group: build
  href: https://artifacts.apis.io/ahrefs/packages/ahrefs-packages.yml
  title: ''
  type: SDKs
  url: packages/ahrefs-packages.yml
- group: agent
  href: https://artifacts.apis.io/ahrefs/well-known/ahrefs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ahrefs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ahrefs/llms/ahrefs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ahrefs-llms.txt
- group: design
  href: https://artifacts.apis.io/ahrefs/conformance/ahrefs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ahrefs-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ahrefs.com/
- group: auth
  href: https://artifacts.apis.io/ahrefs/security/ahrefs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ahrefs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ahrefs/security/ahrefs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ahrefs-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ahrefs/lifecycle/ahrefs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ahrefs-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ahrefs.com/ahrefs-connect/docs/legacy-developers
- group: design
  href: https://artifacts.apis.io/ahrefs/conventions/ahrefs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ahrefs-conventions.yml
- group: start
  href: https://artifacts.apis.io/ahrefs/sandbox/ahrefs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ahrefs-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ahrefs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ahrefs/components/ahrefs-components.yml
  title: ''
  type: Components
  url: components/ahrefs-components.yml
- group: commercial
  href: https://artifacts.apis.io/ahrefs/terms/ahrefs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ahrefs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ahrefs/privacy/ahrefs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ahrefs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ahrefs/compliance/ahrefs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ahrefs-compliance.yml
- group: other
  href: https://artifacts.apis.io/ahrefs/eligibility/ahrefs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ahrefs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ahrefs/ai-preferences/ahrefs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ahrefs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ahrefs/data-license/ahrefs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ahrefs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ahrefs/ahrefs-api-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ahrefs/ocaml-ai-sdk
created: '2026-08-12'
description: Ahrefs is a Singapore-based SEO and marketing intelligence platform built on its own web crawler and index, offering Site Explorer, Keywords Explorer, Site Audit, Rank Tracker, SERP Overview, Brand Radar, Web Analytics and Social Media Management. The Ahrefs API v3 exposes that data set as a REST API at https://api.ahrefs.com/v3 with 148 operations across 13 tools, documented by a single OpenAPI 3.2.0 specification plus one machine-readable spec per tool. Access is metered in API units with a 50-unit request floor, authenticated with a bearer API key, and additionally reachable through a hosted MCP server and the OAuth-based Ahrefs Connect partner program.
finops:
- has_sources: true
  method: derived
  name: Ahrefs Finops
  primary_unit: package
  service_category: ''
  slug: ahrefs-finops
  template: false
image: https://static.ahrefs.com/assets/img/og/ahrefs.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at api.ahrefs.com over HTTP.
  name: Ahrefs MCP Server
  slug: ahrefs
modified: '2026-08-12'
name: Ahrefs
nav: Providers
network: true
overview: 'Ahrefs publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including AI visibility API, Anonymous queries API, Backlinks profile API, and 40 more. Tagged areas include Company, SEO, Marketing, Search, and Analytics.


  The Ahrefs catalog on APIs.io includes 1 Spectral governance ruleset.


  Ahrefs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Ahrefs Plans Pricing
  plan_count: 14
  slug: ahrefs-plans-pricing
- name: Ahrefs Price Estimates
  plan_count: 0
  slug: ahrefs-price-estimates
random_paper: 33
rate_limits:
- limit_count: 2
  name: Ahrefs Rate Limits
  slug: ahrefs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Ahrefs API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: ahrefs-rules
scopes:
- name: Ahrefs Scopes
  scope_count: 2
  slug: ahrefs-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.38
  coverage:
    artifact_dirs: 42
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 62.6
    developer_ergonomics: 76.7
    discoverability: 80.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 28.6
      total: 42
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ahrefs/ahrefs-2026-08-17T080541.png
security:
- kind: authentication
  name: Ahrefs Authentication
  slug: ahrefs-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Ahrefs Domain Security
  slug: ahrefs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ahrefs Trust Center
  slug: ahrefs-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: ahrefs-backlink-audit
  slug: ahrefs-backlink-audit
  url: https://artifacts.apis.io/ahrefs/skills/ahrefs-backlink-audit.md
- name: ahrefs-keyword-and-serp-research
  slug: ahrefs-keyword-and-serp-research
  url: https://artifacts.apis.io/ahrefs/skills/ahrefs-keyword-and-serp-research.md
- name: ahrefs-python
  slug: ahrefs-python
  url: https://artifacts.apis.io/ahrefs/skills/ahrefs-python.md
slug: ahrefs
tags:
- Company
- SEO
- Marketing
- Search
- Analytics
- Backlinks
- Keywords
- Web Analytics
- Rank Tracking
- Site Audit
- Brand Monitoring
- Social Media
website: https://ahrefs.com/
---
