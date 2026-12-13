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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Spider Agentic Access
  operation_count: 11
  slug: spider-cloud-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- description: 'Spider''s hosted Model Context Protocol server exposes 22 tools — eight core operations (crawl, scrape, search, links, screenshot, unblocker, transform, get_credits), five AI-routed variants, and nine '
  name: Spider Cloud MCP Server
  slug: spider-mcp
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Recursively crawl entire websites and collect every page.
  name: Spider Crawling API
  slug: spider-cloud-crawling-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  conformant_ops: 0
  description: Account data — scraper directory, crawl logs, credits balance.
  name: Spider Data API
  slug: spider-cloud-data-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Per-website APIs with AI-discovered configurations.
  name: Spider Fetch API
  slug: spider-cloud-fetch-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Collect all links from a website.
  name: Spider Links API
  slug: spider-cloud-links-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Extract content from individual web pages.
  name: Spider Scraping API
  slug: spider-cloud-scraping-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Capture full-page or viewport screenshots.
  name: Spider Screenshot API
  slug: spider-cloud-screenshot-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Search the web and crawl results.
  name: Spider Search API
  slug: spider-cloud-search-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Convert raw HTML or PDF into clean output (markdown, JSON, text).
  name: Spider Transform API
  slug: spider-cloud-transform-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Access content behind anti-bot protections.
  name: Spider Unblocker API
  slug: spider-cloud-unblocker-api
artifact_total: 28
collections:
- collection_type: open
  name: Spider Cloud Crawling API
  slug: open-spider-cloud-crawling-api
- collection_type: open
  name: Spider Cloud Crawling Data API
  slug: open-spider-cloud-data-api
- collection_type: open
  name: Spider Cloud Crawling Fetch API
  slug: open-spider-cloud-fetch-api
- collection_type: open
  name: Spider Cloud Crawling Links API
  slug: open-spider-cloud-links-api
- collection_type: open
  name: Spider Cloud Crawling Scraping API
  slug: open-spider-cloud-scraping-api
- collection_type: open
  name: Spider Cloud Crawling Screenshot API
  slug: open-spider-cloud-screenshot-api
- collection_type: open
  name: Spider Cloud Crawling Search API
  slug: open-spider-cloud-search-api
- collection_type: open
  name: Spider Cloud Crawling Transform API
  slug: open-spider-cloud-transform-api
- collection_type: open
  name: Spider Cloud Crawling Unblocker API
  slug: open-spider-cloud-unblocker-api
- collection_type: open
  name: Spider Cloud API
  slug: open-spider-cloud
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spider-rs/spider-cloud-mcp-v2/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/spider-rs/spider-cloud-mcp-v2/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/spider-cloud/agentic-access/spider-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spider-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spider-cloud/security/spider-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spider-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spider-cloud/authentication/spider-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spider-cloud-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://spider.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://spider.cloud/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://spider.cloud/docs/api
- group: docs
  title: ''
  type: Guides
  url: https://spider.cloud/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://spider.cloud/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://spidercloud.statuspage.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spider-rs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/spider-rs/spider
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spider-rs/spider-clients
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spider-rs/spider-py
- group: build
  title: ''
  type: SDKs
  url: https://github.com/spider-rs/spider-nodejs
- group: build
  title: ''
  type: SDKs
  url: https://docs.rs/spider
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.spider.cloud/mcp
- group: operate
  title: ''
  type: Support
  url: mailto:support@spider.cloud
- group: commercial
  href: https://artifacts.apis.io/spider-cloud/plans/spider-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spider-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spider-cloud/rate-limits/spider-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spider-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spider-cloud/finops/spider-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/spider-cloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://spider.cloud/blog
- group: commercial
  href: https://artifacts.apis.io/spider-cloud/data-license/spider-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spider-cloud-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/spider-rs/spider-claude-plugin
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/spider-rs/skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/spider-rs/spider-grok-plugin
created: '2026-05-25'
description: Spider is a Rust-based, AI-friendly web scraping and crawling cloud. Point it at a URL and get back clean markdown, structured JSON, screenshots, or links — at up to 100K pages per second — with anti-bot bypass, residential proxies, headless browsers, and native MCP, LangChain, LlamaIndex, CrewAI, and AutoGen integrations.
finops:
- has_sources: false
  method: generated
  name: Spider Finops
  primary_unit: GB / compute-minute
  service_category: API
  slug: spider-cloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spider-cloud.png
layout: provider
mcp_servers:
- description: ''
  name: Spider MCP Server
  slug: mcp
modified: '2026-05-25'
name: Spider
nav: Providers
network: true
overview: 'Spider publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Crawling API, Data API, Fetch API, and 7 more. Tagged areas include Crawling, Web Scraping, Data Extraction, URLs, and Artificial Intelligence.


  The Spider catalog on APIs.io includes 1 Spectral governance ruleset.


  Spider''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, and 21 more developer resources.'
plans:
- name: Spider Plans Pricing
  plan_count: 4
  slug: spider-cloud-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: Spider Rate Limits
  slug: spider-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Spider API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: spider-cloud-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    - against: base
      contribution: -4.11
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 0.0
  previous_composite: 33.9
  provenance:
    agentic_access: derived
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
    score: 5.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spider-cloud/spider-cloud-2026-06-20T194311.png
security:
- kind: authentication
  name: Spider Authentication
  slug: spider-cloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spider Domain Security
  slug: spider-cloud-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spider-cloud
tags:
- Crawling
- Web Scraping
- Data Extraction
- URLs
- Artificial Intelligence
- Markdown
- MCP
- Rust
- Browser Automation
- Proxies
website: https://spider.cloud
---
