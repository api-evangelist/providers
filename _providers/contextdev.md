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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Context.dev Agentic Access
  operation_count: 47
  slug: contextdev-agentic-access
  summary_line: 47 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: The Brand Intelligence API from Context.dev — 7 operation(s) for brand intelligence.
  name: Context.dev Brand Intelligence API
  phrasing_intents:
  - id: postBrandRetrieve
    intent: Look up a brand with one identifier in a request body
    question: Which single endpoint lets me look up a brand by domain, name, email, ticker, transaction or direct URL in a JSON body?
  phrasing_ops: 1
  slug: contextdev-brand-intelligence-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Monitor pages, sitemaps, and extracted website data for exact or semantic changes. Webhook payloads are documented by the MonitorsChangeDetectedWebhookPayload and MonitorsRunCompletedWebhookPayload sc
  name: Context.dev Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Create a website change monitor
    question: How do I start watching a web page for changes?
  - id: listMonitors
    intent: List and search my website monitors
    question: How do I see all the website monitors set up on my Context.dev account?
  - id: getMonitor
    intent: Get the details of one monitor
    question: Where can I see the full configuration of a single monitor?
  - id: updateMonitor
    intent: Update an existing monitor's settings
    question: Can I pause an existing monitor or rename it without recreating it?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I permanently remove a monitor I no longer need?
  - id: listMonitorRuns
    intent: List the run history of one monitor
    question: When did a specific monitor last run, and did it succeed?
  - id: listMonitorChanges
    intent: List changes detected by one monitor
    question: What changes has a particular monitor picked up on its page?
  - id: listAccountRuns
    intent: List monitor runs across my whole account
    question: Is there one feed of runs across every monitor on my account?
  phrasing_ops: 13
  slug: contextdev-monitors-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: The Parsing API from Context.dev — 1 operation(s) for parsing.
  name: Context.dev Parsing API
  phrasing_intents:
  - id: postParse
    intent: Convert a file's raw bytes into Markdown
    question: How do I turn a PDF, Word or Excel file into Markdown an LLM can read?
  phrasing_ops: 1
  slug: contextdev-parsing-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: The People API from Context.dev — 1 operation(s) for people.
  name: Context.dev People API
  slug: contextdev-people-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: The Utility API from Context.dev — 3 operation(s) for utility.
  name: Context.dev Utility API
  phrasing_intents:
  - id: postUtilityPrefetch
    intent: Queue a prefetch by type and identifier
    question: Is there a general utility prefetch that takes a type and a domain-or-email identifier?
  phrasing_ops: 1
  slug: contextdev-utility-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: The Web Extraction API from Context.dev — 9 operation(s) for web extraction.
  name: Context.dev Web Extraction API
  phrasing_intents:
  - id: postWebExtract
    intent: Extract structured data from a site using a schema
    question: Can I crawl a website and get back data shaped to my own JSON Schema?
  - id: getWebStyleguide
    intent: Extract a website's design system
    question: Can I pull a site's full design system — colors, typography, spacing, shadows and components?
  - id: getWebFonts
    intent: Find which fonts a website uses
    question: What font families does a website use, and how often is each one used?
  - id: getWebNaics
    intent: Classify a brand into NAICS industry codes
    question: What NAICS industry code fits a company, given its domain or name?
  - id: getWebSic
    intent: Classify a brand into SIC industry codes
    question: Which SIC code does a company fall under, from its domain or name?
  phrasing_ops: 5
  slug: contextdev-web-extraction-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: The Web Scraping API from Context.dev — 7 operation(s) for web scraping.
  name: Context.dev Web Scraping API
  phrasing_intents:
  - id: postWebCrawl
    intent: Crawl a site and scrape many pages to Markdown
    question: Can I crawl a whole docs site from one starting URL and get every page back as Markdown?
  - id: postWebSearch
    intent: Search the web and optionally scrape results
    question: Can I run a web search and get each result scraped into Markdown in one call?
  phrasing_ops: 2
  slug: contextdev-web-scraping-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Report API issues and documentation mismatches.
  name: Context.dev Agent Feedback API
  phrasing_intents:
  - id: submitFeedback
    intent: Report an API issue or documentation mismatch
    question: How do I report a bug in the agent API or its documentation?
  phrasing_ops: 1
  slug: contextdev-agent-feedback-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Answer a research task from the live web in the JSON shape you ask for.
  name: Context.dev Answers API
  phrasing_intents:
  - id: postWebAnswers
    intent: Answer a research task from the web
    question: How do I get a sourced answer to a research question?
  phrasing_ops: 1
  slug: contextdev-answers-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Scrape many pages or crawl a site asynchronously.
  name: Context.dev Batches API
  phrasing_intents:
  - id: submitBatch
    intent: Submit a batch of URLs to scrape
    question: How do I scrape up to 100,000 URLs in one batch?
  - id: listBatches
    intent: List my batches
    question: Which of my batches are still running?
  - id: getBatch
    intent: Get a batch's progress and results
    question: How far along is a batch?
  - id: deleteBatch
    intent: Permanently delete a finished batch
    question: Can I delete a finished batch and its results?
  - id: getBatchResults
    intent: List the results of a finished batch
    question: What did each URL in my batch return?
  - id: cancelBatch
    intent: Cancel a batch that hasn't started
    question: Can I stop a batch before it starts?
  phrasing_ops: 6
  slug: contextdev-batches-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: See the authenticated browser profiles your organization created.
  name: Context.dev Browser Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List browser profiles
    question: Which browser profiles has my organization created for web scraping?
  phrasing_ops: 1
  slug: contextdev-browser-profiles-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Read your organization's API request logs.
  name: Context.dev Logs API
  phrasing_intents:
  - id: listLogs
    intent: List API request logs
    question: Which API requests did my organization make over a time range?
  - id: getLog
    intent: Retrieve one request log
    question: What did the API return in a specific request?
  phrasing_ops: 2
  slug: contextdev-logs-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Search live and historical news about a company.
  name: Context.dev News API
  phrasing_intents:
  - id: postNewsSearch
    intent: Search news about a company or topic
    question: How do I find news articles about a company by ticker or ISIN?
  phrasing_ops: 1
  slug: contextdev-news-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Read your organization's credit balance and usage history.
  name: Context.dev Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check my credit balance and refill
    question: How many credits do I have left this billing period?
  - id: getUsageHistory
    intent: See credit usage over time
    question: How has my credit usage trended over the past month?
  phrasing_ops: 2
  slug: contextdev-usage-api
- baseURL: https://api.context.dev/v1
  baseurl_source: declared
  description: Inspect and retry batch and monitor webhook deliveries.
  name: Context.dev Webhooks API
  phrasing_intents:
  - id: listWebhookDeliveries
    intent: List recent webhook deliveries
    question: Which webhooks have been delivered in the last 30 days?
  - id: getWebhookDelivery
    intent: Check a webhook delivery's status
    question: Did a specific webhook delivery succeed?
  - id: listWebhookDeliveryAttempts
    intent: List a webhook delivery's attempts
    question: What did each attempt to deliver a webhook look like?
  - id: retryWebhookDelivery
    intent: Resend a webhook delivery
    question: Can I resend a webhook that failed?
  phrasing_ops: 4
  slug: contextdev-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Contextdev Webhooks
  slug: contextdev-webhooks
collections:
- collection_type: open
  name: Context Brand Intelligence API
  slug: open-contextdev-brand-intelligence-api
- collection_type: open
  name: Context Brand Intelligence Monitors API
  slug: open-contextdev-monitors-api
- collection_type: open
  name: Context Brand Intelligence Parsing API
  slug: open-contextdev-parsing-api
- collection_type: open
  name: Context Brand Intelligence People API
  slug: open-contextdev-people-api
- collection_type: open
  name: Context Brand Intelligence Utility API
  slug: open-contextdev-utility-api
- collection_type: open
  name: Context Brand Intelligence Web Extraction API
  slug: open-contextdev-web-extraction-api
- collection_type: open
  name: Context Brand Intelligence Web Scraping API
  slug: open-contextdev-web-scraping-api
common:
- group: other
  href: https://artifacts.apis.io/contextdev/capabilities/contextdev-capability-edges.yml
  title: Context.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/contextdev-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.context.dev/
- group: agent
  href: https://artifacts.apis.io/contextdev/skills/contextdev-scrape-in-batches.md
  title: ''
  type: AgentSkill
  url: skills/contextdev-scrape-in-batches.md
- group: other
  href: https://artifacts.apis.io/contextdev/overlays/contextdev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contextdev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/contextdev/agentic-access/contextdev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contextdev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contextdev/security/contextdev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contextdev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/contextdev/authentication/contextdev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contextdev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contextdev/scopes/contextdev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contextdev-scopes.yml
- group: build
  href: https://artifacts.apis.io/contextdev/packages/contextdev-packages.yml
  title: ''
  type: Packages
  url: packages/contextdev-packages.yml
- group: build
  href: https://artifacts.apis.io/contextdev/packages/contextdev-packages.yml
  title: ''
  type: SDKs
  url: packages/contextdev-packages.yml
- group: build
  href: https://artifacts.apis.io/contextdev/cli/contextdev-cli.yml
  title: ''
  type: CLI
  url: cli/contextdev-cli.yml
- group: agent
  href: https://artifacts.apis.io/contextdev/mcp/contextdev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contextdev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/contextdev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/contextdev/llms/contextdev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contextdev-llms.txt
- group: agent
  href: https://artifacts.apis.io/contextdev/well-known/contextdev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contextdev-well-known.yml
- group: design
  href: https://artifacts.apis.io/contextdev/conventions/contextdev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contextdev-conventions.yml
- group: design
  href: https://artifacts.apis.io/contextdev/errors/contextdev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contextdev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contextdev/data-model/contextdev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contextdev-data-model.yml
- group: design
  href: https://artifacts.apis.io/contextdev/conformance/contextdev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contextdev-conformance.yml
- group: design
  href: https://artifacts.apis.io/contextdev/lifecycle/contextdev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contextdev-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.context.dev
- group: design
  href: https://artifacts.apis.io/contextdev/asyncapi/contextdev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contextdev-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/contextdev/changelog/contextdev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contextdev-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.context.dev/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.context.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.context.dev/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.context.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.context.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.context.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/context-dot-dev
- group: operate
  title: ''
  type: Support
  url: mailto:support@context.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.context.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.context.dev/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.context.dev/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/getcontextdev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contextdev/
- group: design
  href: https://artifacts.apis.io/contextdev/conventions/contextdev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/contextdev-conventions.yml
- group: operate
  href: https://artifacts.apis.io/contextdev/rate-limits/contextdev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/contextdev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/contextdev/plans/contextdev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contextdev-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/contextdev/a2a/contextdev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/contextdev-a2a.yml
- group: build
  href: https://artifacts.apis.io/contextdev/mcp/contextdev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/contextdev-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/contextdev/security/contextdev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/contextdev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/contextdev/security/contextdev-trust-center.yml
  title: ''
  type: Compliance
  url: security/contextdev-trust-center.yml
- group: other
  href: https://artifacts.apis.io/contextdev/overlays/contextdev-batch-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contextdev-batch-api-overlay.yaml
- group: start
  title: ''
  type: Login
  url: https://www.context.dev/login
- group: other
  href: https://artifacts.apis.io/contextdev/privacy/contextdev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contextdev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contextdev/compliance/contextdev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contextdev-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.context.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://context.dev/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Context.dev is the unified web-context API for software and AI agents — one API that turns any domain or URL into structured, typed JSON. It covers brand intelligence (logos, colors, fonts, socials, address, industry codes, stock ticker / ISIN and transaction-descriptor resolution), web scraping and crawling to clean Markdown or HTML, screenshots, sitemap discovery, web search, structured data extraction against a JSON Schema, product extraction, document parsing to Markdown, NAICS / SIC classification, and website change monitoring with signed webhooks. Typed first-party SDKs ship for TypeScript, Python, Ruby, Go, and PHP, alongside a CLI, a hosted MCP server, and a published Agent Skill. Founded in 2025 by Yahia Bakour and backed by Y Combinator (S26).
finops:
- has_sources: true
  method: derived
  name: Context.dev Finops
  primary_unit: credits
  service_category: ''
  slug: contextdev-finops
  template: false
image: https://www.context.dev/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.context.dev over HTTP; 2 tools listed.
  name: Context.dev MCP Server
  slug: context
modified: '2026-08-14'
name: Context.dev
nav: Providers
network: true
overview: 'Context.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Brand Intelligence API, Monitors API, Parsing API, and 12 more. Tagged areas include Web Scraping, Brand Intelligence, Data Enrichment, AI Agents, and Web Data.


  The Context.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Context.dev''s developer surface includes authentication, CLI, changelog, documentation, API reference, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: Context.dev Plans Pricing
  plan_count: 7
  slug: contextdev-plans-pricing
- name: Context.dev Price Estimates
  plan_count: 0
  slug: contextdev-price-estimates
random_paper: 12
rate_limits:
- limit_count: 8
  name: Context.dev Rate Limits
  slug: contextdev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Context.dev API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 9
  slug: contextdev-rules
scopes:
- name: Context.dev Scopes
  scope_count: 2
  slug: contextdev-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 69.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.81
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 69.4
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 66.7
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/contextdev/contextdev-2026-07-25T210330.png
security:
- kind: authentication
  name: Context.dev Authentication
  slug: contextdev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Context.dev Domain Security
  slug: contextdev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Context.dev Trust Center
  slug: contextdev-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
skill_count: 3
skills:
- name: contextdev-monitor-a-website
  slug: contextdev-monitor-a-website
  url: https://artifacts.apis.io/contextdev/skills/contextdev-monitor-a-website.md
- name: contextdev-scrape-in-batches
  slug: contextdev-scrape-in-batches
  url: https://artifacts.apis.io/contextdev/skills/contextdev-scrape-in-batches.md
- name: context-dev
  slug: contextdev-skill
  url: https://artifacts.apis.io/contextdev/skills/contextdev-skill.md
slug: contextdev
tags:
- Web Scraping
- Brand Intelligence
- Data Enrichment
- AI Agents
- Web Data
- Classification
- Website Monitoring
- Company Data
- Developer Tools
- A2A
website: https://www.context.dev/
---
