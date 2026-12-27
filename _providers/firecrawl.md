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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: Firecrawl Agentic Access
  operation_count: 31
  slug: firecrawl-agentic-access
  summary_line: 31 operations · 16 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Account API from Firecrawl — 1 operation(s) for account.
  name: Firecrawl Account API
  phrasing_intents:
  - id: getActivity
    intent: List recent API activity
    question: What has my team been doing with the Firecrawl API in the last 24 hours?
  phrasing_ops: 1
  slug: firecrawl-account-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Agent API from Firecrawl — 2 operation(s) for agent.
  name: Firecrawl Agent API
  phrasing_intents:
  - id: startAgent
    intent: Start an agentic data extraction task
    question: How do I have an agent extract structured data from a list of URLs?
  - id: getAgentStatus
    intent: Check an agent job's status
    question: Has my agent finished extracting the data?
  - id: cancelAgent
    intent: Cancel an agent job
    question: Can I stop an agent task that is still running?
  phrasing_ops: 3
  slug: firecrawl-agent-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Billing API from Firecrawl — 4 operation(s) for billing.
  name: Firecrawl Billing API
  phrasing_intents:
  - id: getCreditUsage
    intent: Check remaining credits
    question: How many credits does my team have left?
  - id: getHistoricalCreditUsage
    intent: Get historical credit usage
    question: How has our team's credit usage trended over time?
  - id: getTokenUsage
    intent: Check remaining tokens
    question: How many tokens are left for the Extract API?
  - id: getHistoricalTokenUsage
    intent: Get historical token usage
    question: How has our team's token usage changed over time?
  phrasing_ops: 4
  slug: firecrawl-billing-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Browser API from Firecrawl — 3 operation(s) for browser.
  name: Firecrawl Browser API
  phrasing_intents:
  - id: createBrowserSession
    intent: Create a browser session
    question: How do I start a new browser session for scraping?
  - id: listBrowserSessions
    intent: List browser sessions
    question: Which browser sessions are currently running?
  - id: executeBrowserCode
    intent: Run code in a browser session
    question: How do I run JavaScript in a browser session?
  - id: deleteBrowserSession
    intent: Delete a browser session
    question: How do I stop and delete a browser session?
  phrasing_ops: 4
  slug: firecrawl-browser-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Crawling API from Firecrawl — 5 operation(s) for crawling.
  name: Firecrawl Crawling API
  phrasing_intents:
  - id: getCrawlStatus
    intent: Check a crawl job's status
    question: Has my crawl finished yet?
  - id: cancelCrawl
    intent: Cancel a crawl job
    question: How do I stop a crawl that's still running?
  - id: getCrawlErrors
    intent: Get errors from a crawl job
    question: What went wrong in my crawl job?
  - id: crawlUrls
    intent: Crawl a website or URLs
    question: How do I crawl a whole website and its links?
  - id: crawlParamsPreview
    intent: Preview crawl parameters from a prompt
    question: What crawler settings would a prompt generate before I crawl?
  - id: getActiveCrawls
    intent: List active crawl jobs
    question: Which crawls are still running on my team account?
  phrasing_ops: 6
  slug: firecrawl-crawling-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Extraction API from Firecrawl — 2 operation(s) for extraction.
  name: Firecrawl Extraction API
  phrasing_intents:
  - id: extractData
    intent: Extract structured data from web pages
    question: How do I pull structured data out of a web page with an LLM?
  - id: getExtractStatus
    intent: Check the status of a data extraction job
    question: Has my data extraction finished yet?
  phrasing_ops: 2
  slug: firecrawl-extraction-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Mapping API from Firecrawl — 1 operation(s) for mapping.
  name: Firecrawl Mapping API
  phrasing_intents:
  - id: mapUrls
    intent: Map the links on a website
    question: How do I crawl every link on a website?
  phrasing_ops: 1
  slug: firecrawl-mapping-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Miscellaneous API from Firecrawl — 1 operation(s) for miscellaneous.
  name: Firecrawl Miscellaneous API
  phrasing_intents:
  - id: getQueueStatus
    intent: Check my team's scrape queue status
    question: How many web scraping jobs are waiting in my team's queue?
  phrasing_ops: 1
  slug: firecrawl-miscellaneous-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Scraping API from Firecrawl — 6 operation(s) for scraping.
  name: Firecrawl Scraping API
  phrasing_intents:
  - id: scrapeAndExtractFromUrl
    intent: Scrape a single URL and extract content
    question: How do I scrape one webpage and get its cleaned content?
  - id: interactWithScrapeBrowserSession
    intent: Run code in a scrape browser session
    question: Can I run JavaScript in the browser session of a scrape job?
  - id: stopInteractiveScrapeBrowserSession
    intent: Stop a scrape browser session
    question: How do I end the browser session for a scrape job?
  - id: parseFile
    intent: Parse an uploaded file
    question: How do I parse a PDF or Word document I upload?
  - id: scrapeAndExtractFromUrls
    intent: Scrape many URLs in one batch
    question: How do I scrape a list of URLs at once?
  - id: getBatchScrapeStatus
    intent: Check a batch scrape job's status
    question: Has my batch scrape finished yet?
  - id: cancelBatchScrape
    intent: Cancel a batch scrape job
    question: How do I cancel a batch scrape that is still running?
  - id: getBatchScrapeErrors
    intent: Get errors from a batch scrape
    question: Which URLs failed in my batch scrape?
  phrasing_ops: 8
  slug: firecrawl-scraping-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Search API from Firecrawl — 1 operation(s) for search.
  name: Firecrawl Search API
  phrasing_intents:
  - id: searchAndScrape
    intent: Search the web and scrape results
    question: How do I search the web and scrape the top results?
  phrasing_ops: 1
  slug: firecrawl-search-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Developer API from Firecrawl — 1 operation(s) for developer.
  name: Firecrawl Developer API
  slug: firecrawl-developer-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Feedback API from Firecrawl — 2 operation(s) for feedback.
  name: Firecrawl Feedback API
  slug: firecrawl-feedback-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Government API from Firecrawl — 1 operation(s) for government.
  name: Firecrawl Government API
  slug: firecrawl-government-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Interact API from Firecrawl — 3 operation(s) for interact.
  name: Firecrawl Interact API
  slug: firecrawl-interact-api
- baseURL: https://api.firecrawl.dev/v1
  baseurl_source: declared
  description: The LLMs.txt API from Firecrawl — 2 operation(s) for llms.txt.
  name: Firecrawl LLMs.txt API
  slug: firecrawl-llms-txt-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Monitoring API from Firecrawl — 5 operation(s) for monitoring.
  name: Firecrawl Monitoring API
  slug: firecrawl-monitoring-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Research API from Firecrawl — 6 operation(s) for research.
  name: Firecrawl Research API
  slug: firecrawl-research-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Support API from Firecrawl — 1 operation(s) for support.
  name: Firecrawl Support API
  slug: firecrawl-support-api
- baseURL: https://api.firecrawl.dev/v2
  baseurl_source: declared
  description: The Threat Protection API from Firecrawl — 1 operation(s) for threat protection.
  name: Firecrawl Threat Protection API
  slug: firecrawl-threat-protection-api
artifact_total: 52
collections:
- collection_type: open
  name: Firecrawl Account API
  slug: open-firecrawl-account-api
- collection_type: open
  name: Firecrawl Account Agent API
  slug: open-firecrawl-agent-api
- collection_type: open
  name: Firecrawl Account Billing API
  slug: open-firecrawl-billing-api
- collection_type: open
  name: Firecrawl Account Browser API
  slug: open-firecrawl-browser-api
- collection_type: open
  name: Firecrawl Account Crawling API
  slug: open-firecrawl-crawling-api
- collection_type: open
  name: Firecrawl Account Extraction API
  slug: open-firecrawl-extraction-api
- collection_type: open
  name: Firecrawl Account Mapping API
  slug: open-firecrawl-mapping-api
- collection_type: open
  name: Firecrawl Account Miscellaneous API
  slug: open-firecrawl-miscellaneous-api
- collection_type: open
  name: Firecrawl API
  slug: open-firecrawl-openapi-original
- collection_type: open
  name: Firecrawl Account Scraping API
  slug: open-firecrawl-scraping-api
- collection_type: open
  name: Firecrawl Account Search API
  slug: open-firecrawl-search-api
common:
- group: design
  href: https://artifacts.apis.io/firecrawl/json-ld/firecrawl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firecrawl-context.jsonld
- group: design
  href: https://artifacts.apis.io/firecrawl/vocabulary/firecrawl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firecrawl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/firecrawl/conformance/firecrawl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firecrawl-conformance.yml
- group: operate
  href: https://artifacts.apis.io/firecrawl/rate-limits/firecrawl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firecrawl-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/firecrawl/rules/firecrawl-rules.yml
  title: ''
  type: Spectral
  url: rules/firecrawl-rules.yml
- group: agent
  href: https://artifacts.apis.io/firecrawl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firecrawl/data-model/firecrawl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firecrawl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/firecrawl/changelog/firecrawl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/firecrawl-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.firecrawl.dev/security
- group: design
  href: https://artifacts.apis.io/firecrawl/errors/firecrawl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firecrawl-problem-types.yml
- group: other
  href: https://artifacts.apis.io/firecrawl/overlays/firecrawl-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firecrawl-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/firecrawl/llms/firecrawl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firecrawl-llms.txt
- group: other
  href: https://artifacts.apis.io/firecrawl/a2a/firecrawl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/firecrawl-a2a.yml
- group: agent
  href: https://artifacts.apis.io/firecrawl/mcp/firecrawl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firecrawl-mcp.yml
- group: auth
  href: https://artifacts.apis.io/firecrawl/well-known/firecrawl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firecrawl-security.txt
- group: auth
  href: https://artifacts.apis.io/firecrawl/well-known/firecrawl-firecrawl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firecrawl-firecrawl-security.txt
- group: auth
  href: https://artifacts.apis.io/firecrawl/well-known/firecrawl-alexandria-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firecrawl-alexandria-security.txt
- group: agent
  href: https://artifacts.apis.io/firecrawl/well-known/firecrawl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firecrawl-well-known.yml
- group: other
  href: https://artifacts.apis.io/firecrawl/hosts/firecrawl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firecrawl-hosts.yml
- group: build
  href: https://artifacts.apis.io/firecrawl/integrations/firecrawl-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/firecrawl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/firecrawl/vendors/firecrawl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firecrawl-vendors.yml
- group: build
  href: https://artifacts.apis.io/firecrawl/packages/firecrawl-packages.yml
  title: ''
  type: Packages
  url: packages/firecrawl-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.firecrawl.dev/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.firecrawl.dev\
- group: auth
  href: https://artifacts.apis.io/firecrawl/security/firecrawl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/firecrawl-trust-center.yml
- group: other
  href: https://artifacts.apis.io/firecrawl/capabilities/firecrawl-capability-edges.yml
  title: Firecrawl Business Capability Map
  type: CapabilityMap
  url: capabilities/firecrawl-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/firecrawl/plans/firecrawl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firecrawl-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/firecrawl/finops/firecrawl-finops.yml
  title: ''
  type: FinOps
  url: finops/firecrawl-finops.yml
- group: agent
  href: https://artifacts.apis.io/firecrawl/agentic-access/firecrawl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firecrawl-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/firecrawl/security/firecrawl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firecrawl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firecrawl/security/firecrawl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firecrawl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/firecrawl/authentication/firecrawl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firecrawl-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/firecrawl
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/firecrawl
- group: company
  title: ''
  type: Website
  url: https://www.firecrawl.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firecrawl.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firecrawl.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.firecrawl.dev/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firecrawl.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.firecrawl.dev/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.firecrawl.dev/api-reference/introduction
- group: other
  title: ''
  type: Playground
  url: https://www.firecrawl.dev/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://www.firecrawl.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.firecrawl.dev/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firecrawl.dev/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firecrawl.dev/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.firecrawl.dev/blog
- group: build
  title: ''
  type: SDKs
  url: https://docs.firecrawl.dev/sdks/overview
- group: build
  title: ''
  type: Integrations
  url: https://docs.firecrawl.dev/integrations
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.firecrawl.dev/rate-limits
- group: operate
  title: ''
  type: Support
  url: https://firecrawl.dev/support
- group: agent
  title: ''
  type: LLMs
  url: https://docs.firecrawl.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/firecrawl/terms/firecrawl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firecrawl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firecrawl/privacy/firecrawl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firecrawl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firecrawl/eligibility/firecrawl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firecrawl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/firecrawl/data-license/firecrawl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firecrawl-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/firecrawl-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/firecrawl-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/firecrawl
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/web-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/firecrawl-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/firecrawl-grok-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/firecrawl-hermes-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/firecrawl-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firecrawl/last30flames
created: '2025-02-12'
description: Firecrawl provides a powerful web crawling and data extraction API designed for developers building AI-driven applications. It fetches any public webpage, follows internal links, and returns the content in clean, structured formats such as markdown, HTML, or JSON. The service supports advanced features like JavaScript rendering, pagination handling, and custom extraction rules, enabling seamless integration of up-to-date web data into language models, knowledge bases, or analytics pipelines. With a simple REST interface, developers can retrieve full site maps, extract specific elements, and automate data collection without managing their own crawling infrastructure. Firecrawl aims to simplify the process of turning the web into reliable, machine‑readable data for a wide range of use cases.
finops:
- has_sources: true
  method: derived
  name: Firecrawl Finops
  primary_unit: credits
  service_category: ''
  slug: firecrawl-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firecrawl.png
json_schemas:
- name: BatchScrapeResponseObj
  property_count: 4
  slug: firecrawl-batch-scrape-response-obj
- name: BatchScrapeStatusResponseObj
  property_count: 7
  slug: firecrawl-batch-scrape-status-response-obj
- name: CrawlErrorsResponseObj
  property_count: 2
  slug: firecrawl-crawl-errors-response-obj
- name: CrawlStatusResponseObj
  property_count: 7
  slug: firecrawl-crawl-status-response-obj
- name: ScrapeOptions
  property_count: 17
  slug: firecrawl-scrape-options
- name: ScrapeResponse
  property_count: 2
  slug: firecrawl-scrape-response
jsonld:
- class_count: 71
  name: Firecrawl Context
  property_count: 242
  slug: firecrawl-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.firecrawl.dev over HTTP; 3 tools listed.
  name: Firecrawl MCP Server
  slug: firecrawl
modified: '2026-05-19'
name: Firecrawl
nav: Providers
network: true
overview: 'Firecrawl publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Agent API, Billing API, and 16 more. Tagged areas include Crawling, Data Extraction, Web Scraping, URLs, and Artificial Intelligence.


  The Firecrawl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Firecrawl''s developer surface includes changelog, authentication, documentation, pricing, engineering blog, API reference, support, and 60 more developer resources.'
plans:
- name: Firecrawl Plans Pricing
  plan_count: 6
  slug: firecrawl-plans-pricing
- name: Firecrawl Price Estimates
  plan_count: 0
  slug: firecrawl-price-estimates
random_paper: 39
rate_limits:
- limit_count: 5
  name: Firecrawl Rate Limits
  slug: firecrawl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Firecrawl API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 12
  slug: firecrawl-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.33
  coverage:
    artifact_dirs: 43
    catalog_earned: 83.8
    catalog_earned_first_party: 12.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 59.9
    discoverability: 90.0
    operational_transparency: 35.7
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/firecrawl/firecrawl-2026-06-20T181259.png
security:
- kind: authentication
  name: Firecrawl Authentication
  slug: firecrawl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Firecrawl Domain Security
  slug: firecrawl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Firecrawl Vulnerability Disclosure
  slug: firecrawl-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Firecrawl Trust Center
  slug: firecrawl-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: firecrawl-browser-run-code
  slug: firecrawl-browser-run-code
  url: https://artifacts.apis.io/firecrawl/skills/firecrawl-browser-run-code.md
- name: firecrawl-crawl-website
  slug: firecrawl-crawl-website
  url: https://artifacts.apis.io/firecrawl/skills/firecrawl-crawl-website.md
- name: firecrawl-extract-data
  slug: firecrawl-extract-data
  url: https://artifacts.apis.io/firecrawl/skills/firecrawl-extract-data.md
- name: firecrawl-start-agent-task
  slug: firecrawl-start-agent-task
  url: https://artifacts.apis.io/firecrawl/skills/firecrawl-start-agent-task.md
slug: firecrawl
tags:
- Crawling
- Data Extraction
- Web Scraping
- URLs
- Artificial Intelligence
- Markdown
website: https://www.firecrawl.dev
---
