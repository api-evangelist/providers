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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: World News API Agentic Access
  operation_count: 17
  slug: worldnewsapi-agentic-access
  summary_line: 17 operations
api_count: 2
apis:
- baseURL: https://api.worldnewsapi.com
  baseurl_source: declared
  description: The News API from World News API — 9 operation(s) for news.
  name: World News API News API
  phrasing_intents:
  - id: searchNews
    intent: Search the news by text, date, location and language
    question: Can I find news articles matching a keyword in a language?
  - id: topNews
    intent: Get the top news from a country
    question: What are the most prominent news stories in a country today?
  - id: retrieveNewspaperFrontPage
    intent: Get newspaper front pages from around the world
    question: Can I see the front pages of newspapers from a country?
  - id: retrieveNewsArticlesByIds
    intent: Retrieve news articles by ID
    question: Can I fetch full articles from IDs I already have?
  - id: extractNews
    intent: Extract a news article from a URL
    question: Can I turn a news website URL into a structured article?
  - id: extractNewsLinks
    intent: Extract links from a news website
    question: Can I get just the article links from a news site?
  - id: searchNewsSources
    intent: Check if a news source is monitored
    question: Is a particular newspaper included in the news API?
  - id: newsWebsiteToRSSFeed
    intent: Turn a news website into an RSS feed
    question: Can I get an RSS feed of a news site's latest articles?
  phrasing_ops: 9
  slug: worldnewsapi-news-api
artifact_total: 22
collections:
- collection_type: open
  name: World News Extract News API
  slug: open-worldnewsapi-extract-news-api
- collection_type: open
  name: World News Extract News Front Pages API
  slug: open-worldnewsapi-front-pages-api
- collection_type: open
  name: World News Extract News Geo Coordinates API
  slug: open-worldnewsapi-geo-coordinates-api
- collection_type: open
  name: World News Extract News News Sources API
  slug: open-worldnewsapi-news-sources-api
- collection_type: open
  name: World News Extract News Retrieve News API
  slug: open-worldnewsapi-retrieve-news-api
- collection_type: open
  name: World News Extract News Search News API
  slug: open-worldnewsapi-search-news-api
- collection_type: open
  name: World News Extract News Top News API
  slug: open-worldnewsapi-top-news-api
- collection_type: open
  name: World News API
  slug: open-worldnewsapi
common:
- group: other
  href: https://artifacts.apis.io/worldnewsapi/capabilities/worldnewsapi-capability-edges.yml
  title: World News API Business Capability Map
  type: CapabilityMap
  url: capabilities/worldnewsapi-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://worldnewsapi.com/blog/
- group: agent
  title: ''
  type: LlmsText
  url: https://worldnewsapi.com/llms.txt
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ddsky/world-news-api-clients/blob/main/LICENSE
- group: docs
  href: https://artifacts.apis.io/worldnewsapi/openapi/_original/worldnewsapi-openapi-original.json
  title: World News API OpenAPI 3.0.0 (provider-published, v2.2.0)
  type: OpenAPI
  url: openapi/_original/worldnewsapi-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/worldnewsapi/agentic-access/worldnewsapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldnewsapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/worldnewsapi/authentication/worldnewsapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldnewsapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/worldnewsapi/security/worldnewsapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldnewsapi-domain-security.yml
- group: build
  href: https://artifacts.apis.io/worldnewsapi/packages/worldnewsapi-packages.yml
  title: ''
  type: Packages
  url: packages/worldnewsapi-packages.yml
- group: build
  href: https://artifacts.apis.io/worldnewsapi/packages/worldnewsapi-packages.yml
  title: ''
  type: SDKs
  url: packages/worldnewsapi-packages.yml
- group: agent
  href: https://artifacts.apis.io/worldnewsapi/mcp/worldnewsapi-mcp.yml
  title: World News API MCP Server (local stdio)
  type: MCPServer
  url: mcp/worldnewsapi-mcp.yml
- group: build
  href: https://artifacts.apis.io/worldnewsapi/mcp/worldnewsapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/worldnewsapi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/worldnewsapi/llms/worldnewsapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldnewsapi-llms.txt
- group: design
  href: https://artifacts.apis.io/worldnewsapi/conformance/worldnewsapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldnewsapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/worldnewsapi/errors/worldnewsapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worldnewsapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/worldnewsapi/lifecycle/worldnewsapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worldnewsapi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.worldnewsapi.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://worldnewsapi.com/docs/api-changelog/
- group: design
  href: https://artifacts.apis.io/worldnewsapi/conventions/worldnewsapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worldnewsapi-conventions.yml
- group: operate
  href: https://artifacts.apis.io/worldnewsapi/changelog/worldnewsapi-changelog.yml
  title: World News API Changelog (artifact)
  type: ChangeLog
  url: changelog/worldnewsapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/worldnewsapi/data-model/worldnewsapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldnewsapi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/worldnewsapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/overlays/worldnewsapi-search-news-api-overlay.yaml
  title: API Evangelist overlay - Search News API
  type: Overlay
  url: overlays/worldnewsapi-search-news-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/overlays/worldnewsapi-top-news-api-overlay.yaml
  title: API Evangelist overlay - Top News API
  type: Overlay
  url: overlays/worldnewsapi-top-news-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/overlays/worldnewsapi-extract-news-api-overlay.yaml
  title: API Evangelist overlay - Extract News API
  type: Overlay
  url: overlays/worldnewsapi-extract-news-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/overlays/worldnewsapi-retrieve-news-api-overlay.yaml
  title: API Evangelist overlay - Retrieve News API
  type: Overlay
  url: overlays/worldnewsapi-retrieve-news-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/overlays/worldnewsapi-front-pages-api-overlay.yaml
  title: API Evangelist overlay - Front Pages API
  type: Overlay
  url: overlays/worldnewsapi-front-pages-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/overlays/worldnewsapi-news-sources-api-overlay.yaml
  title: API Evangelist overlay - News Sources API
  type: Overlay
  url: overlays/worldnewsapi-news-sources-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/overlays/worldnewsapi-geo-coordinates-api-overlay.yaml
  title: API Evangelist overlay - Geo Coordinates API
  type: Overlay
  url: overlays/worldnewsapi-geo-coordinates-api-overlay.yaml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ddsky
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/world-news-api
- group: company
  title: ''
  type: Website
  url: https://worldnewsapi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://worldnewsapi.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://worldnewsapi.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://worldnewsapi.com/docs/search-news/
- group: start
  title: ''
  type: GettingStarted
  url: https://worldnewsapi.com/docs/quick-start-tutorial/
- group: start
  title: Newsroom - free browser-based API explorer
  type: Console
  url: https://worldnewsapi.com/newsroom/
- group: build
  title: World News API public Postman collection
  type: Postman
  url: https://www.postman.com/spoonacular-api/workspace/world-news-api/collection/7431899-9288f331-3732-4328-baad-1d1e53001875
- group: operate
  title: World News API Discord
  type: Support
  url: https://discord.gg/GrmNknKHYD
- group: commercial
  title: ''
  type: Pricing
  url: https://worldnewsapi.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://worldnewsapi.com/console/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worldnewsapi.com/terms/
- group: commercial
  title: Terms and Privacy Policy (single combined page)
  type: PrivacyPolicy
  url: https://worldnewsapi.com/terms/
- group: build
  title: World News API client libraries (all languages)
  type: SourceCode
  url: https://github.com/ddsky/world-news-api-clients
- group: build
  title: World News API MCP server
  type: SourceCode
  url: https://github.com/ddsky/world-news-api-mcp
- group: commercial
  href: https://artifacts.apis.io/worldnewsapi/plans/worldnewsapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worldnewsapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/worldnewsapi/rate-limits/worldnewsapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/worldnewsapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldnewsapi/finops/worldnewsapi-finops.yml
  title: ''
  type: FinOps
  url: finops/worldnewsapi-finops.yml
- group: commercial
  href: https://artifacts.apis.io/worldnewsapi/terms/worldnewsapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worldnewsapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worldnewsapi/privacy/worldnewsapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/worldnewsapi-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/worldnewsapi/deprecation/worldnewsapi-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/worldnewsapi-deprecation-policy.yml
- group: docs
  href: https://artifacts.apis.io/worldnewsapi/ai-preferences/worldnewsapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/worldnewsapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/worldnewsapi/data-license/worldnewsapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/worldnewsapi-data-license.yml
created: '2026-07-11'
description: World News API is a real-time and historical news data API covering thousands of sources across 210+ countries and 86+ languages. It provides full-text and semantic news search, geo-targeted local news search (a radius filter around a latitude/longitude point), article content and link extraction from arbitrary URLs, country-level top news clustering, newspaper front-page images, and news-source discovery. Local news search is a first-class feature - resolve a place name to coordinates with the Geo Coordinates endpoint, then pass those coordinates to Search News via the location-filter parameter to find news published or mentioned near that place. Requests are authenticated with an API key (api-key query parameter or x-api-key header) and metered in points against a daily plan allowance, with X-API-Quota-* headers returning cost and remaining budget on every response. The provider publishes its own OpenAPI 3 document, generated client libraries for two dozen languages, and a
  first-party local-stdio MCP server exposing eight news tools to AI agents.
finops:
- has_sources: true
  method: derived
  name: World News API Finops
  primary_unit: points/day
  service_category: ''
  slug: worldnewsapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/worldnewsapi.png
layout: provider
mcp_servers:
- description: World News API publishes a first-party MCP server that exposes eight news tools over stdio. It is a locally installed npm package - there is no hosted remote MCP endpoint - so a human installs and run
  name: World News API MCP Server (local stdio)
  slug: world-news-api
modified: '2026-10-06'
name: World News API
nav: Providers
network: true
overview: 'World News API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: News API. Tagged areas include News, Local News, News Search, Media Monitoring, and Geo Search.


  The World News API catalog on APIs.io includes 1 Spectral governance ruleset.


  World News API''s developer surface includes engineering blog, authentication, changelog, documentation, API reference, getting-started guide, developer console, and 46 more developer resources.'
plans:
- name: World News API Plans Pricing
  plan_count: 4
  slug: worldnewsapi-plans-pricing
- name: World News API Price Estimates
  plan_count: 0
  slug: worldnewsapi-price-estimates
random_paper: 31
rate_limits:
- limit_count: 6
  name: World News API Rate Limits
  slug: worldnewsapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: World News API API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: worldnewsapi-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 63.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.92
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 76.2
    discoverability: 71.7
    operational_transparency: 73.8
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/worldnewsapi/worldnewsapi-2026-08-17T080439.png
security:
- kind: authentication
  name: World News API Authentication
  slug: worldnewsapi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: World News API Domain Security
  slug: worldnewsapi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: World News API — extract articles and links from any news website
  slug: worldnewsapi-article-extraction
  url: https://artifacts.apis.io/worldnewsapi/skills/worldnewsapi-article-extraction.md
- name: World News API — build a daily country news briefing
  slug: worldnewsapi-country-briefing
  url: https://artifacts.apis.io/worldnewsapi/skills/worldnewsapi-country-briefing.md
- name: World News API — monitor an organization or person across the news
  slug: worldnewsapi-entity-media-monitoring
  url: https://artifacts.apis.io/worldnewsapi/skills/worldnewsapi-entity-media-monitoring.md
- name: World News API — local news search around a place
  slug: worldnewsapi-local-news-search
  url: https://artifacts.apis.io/worldnewsapi/skills/worldnewsapi-local-news-search.md
slug: worldnewsapi
tags:
- News
- Local News
- News Search
- Media Monitoring
- Geo Search
- News Data
- Sentiment Analysis
- Content Extraction
- Front Pages
- MCP
- RSS
- Semantic Search
website: https://worldnewsapi.com
---
