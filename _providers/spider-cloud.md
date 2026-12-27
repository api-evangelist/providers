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
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Spider Agentic Access
  operation_count: 11
  slug: spider-cloud-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 2
apis:
- description: 'Spider''s hosted Model Context Protocol server exposes 22 tools — eight core operations (crawl, scrape, search, links, screenshot, unblocker, transform, get_credits), five AI-routed variants, and nine '
  name: Spider Cloud MCP Server
  slug: spider-mcp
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
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Your balance.
  name: Spider Account API
  slug: spider-cloud-account-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Routes driven by a natural-language prompt. Needs an AI plan.
  name: Spider AI API
  slug: spider-cloud-ai-api
- baseURL: https://api.spider.cloud
  baseurl_source: declared
  description: Fetch, crawl, search and convert. Billed in credits.
  name: Spider Core API
  slug: spider-cloud-core-api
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
  description: The same routes at a flat monthly rate by concurrency. Needs an Unlimited plan.
  name: Spider Unlimited API
  slug: spider-cloud-unlimited-api
artifact_total: 53
asyncapis:
- description: ''
  name: Spider Cloud Webhooks
  slug: spider-cloud-webhooks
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
- group: design
  href: https://artifacts.apis.io/spider-cloud/rules/spider-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/spider-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/spider-cloud/json-ld/spider-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spider-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/spider-cloud/vocabulary/spider-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spider-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spider-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spider-cloud/asyncapi/spider-cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spider-cloud-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spider-cloud/data-model/spider-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spider-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/spider-cloud/cli/spider-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/spider-cloud-cli.yml
- group: design
  href: https://artifacts.apis.io/spider-cloud/conventions/spider-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spider-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/spider-cloud/errors/spider-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spider-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spider-cloud/conformance/spider-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spider-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spider-cloud/llms/spider-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spider-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/spider-cloud/well-known/spider-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spider-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/spider-cloud/hosts/spider-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spider-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/spider-cloud/integrations/spider-cloud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/spider-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spider-cloud/vendors/spider-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spider-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/spider-cloud/packages/spider-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/spider-cloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spider.cloud/Terms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rs/spider/latest/spider/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spider-rs/spider-cloud-mcp-v2/issues
- group: commercial
  title: MIT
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
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/mcp
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/langchain
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/llamaindex
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/crewai
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/flowiseai
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/agno
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/zapier
- group: build
  title: ''
  type: Integrations
  url: https://spider.cloud/docs/integrations/x402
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
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spider-rs/spider-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spider-rs/skills
- group: agent
  title: Agent Skills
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
json_schemas:
- name: AIRequestExtras
  property_count: 3
  slug: spider-cloud-airequest-extras
- name: CreditsResponse
  property_count: 1
  slug: spider-cloud-credits-response
- name: LinksRequest
  property_count: 3
  slug: spider-cloud-links-request
- name: LinksResponse
  property_count: 1
  slug: spider-cloud-links-response
- name: RequestParams
  property_count: 73
  slug: spider-cloud-request-params
- name: ScrapeRequest
  property_count: 5
  slug: spider-cloud-scrape-request
- name: ScrapeResponse
  property_count: 4
  slug: spider-cloud-scrape-response
- name: ScreenshotRequestParams
  property_count: 78
  slug: spider-cloud-screenshot-request-params
- name: ScreenshotRequest
  property_count: 5
  slug: spider-cloud-screenshot-request
- name: ScreenshotResponse
  property_count: 3
  slug: spider-cloud-screenshot-response
- name: SearchRequestParams
  property_count: 87
  slug: spider-cloud-search-request-params
- name: SearchRequest
  property_count: 3
  slug: spider-cloud-search-request
- name: SearchResponse
  property_count: 1
  slug: spider-cloud-search-response
- name: TransformRequestParams
  property_count: 5
  slug: spider-cloud-transform-request-params
- name: TransformRequest
  property_count: 3
  slug: spider-cloud-transform-request
- name: TransformResponse
  property_count: 2
  slug: spider-cloud-transform-response
- name: UnblockerRequest
  property_count: 3
  slug: spider-cloud-unblocker-request
- name: UnblockerResponse
  property_count: 3
  slug: spider-cloud-unblocker-response
jsonld:
- class_count: 41
  name: Spider Cloud Context
  property_count: 173
  slug: spider-cloud-context
layout: provider
mcp_servers:
- description: ''
  name: Spider MCP Server
  slug: mcp
modified: '2026-05-25'
name: Spider
nav: Providers
network: true
overview: 'Spider publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Links API, Scraping API, Screenshot API, and 11 more. Tagged areas include Crawling, Web Scraping, Data Extraction, URLs, and Artificial Intelligence.


  The Spider catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Spider''s developer surface includes CLI, authentication, documentation, API reference, pricing, support, engineering blog, and 46 more developer resources.'
plans:
- name: Spider Plans Pricing
  plan_count: 4
  slug: spider-cloud-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Spider Rate Limits
  slug: spider-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Spider API Rules
  rule_count: 74
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 9
  slug: spider-cloud-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: base
      contribution: -5.19
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.86
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 0.0
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: spider-cloud-crawl-and-scrape
  slug: spider-cloud-crawl-and-scrape
  url: https://artifacts.apis.io/spider-cloud/skills/spider-cloud-crawl-and-scrape.md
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
