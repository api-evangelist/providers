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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 59.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: MrScraper Agentic Access
  operation_count: 18
  slug: mrscraper-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 2
apis:
- description: Synchronous Google SERP endpoint (POST https://sync.scraper.mrscraper.com/api/google/serp/v2/sync) returning structured search results in JSON or HTML from a query or a complete Google search URL; doc
  name: MrScraper Google SERP API
  slug: mrscraper-google-serp-api
- description: 'Official Model Context Protocol server: hosted Streamable HTTP endpoint at https://mcp.mrscraper.com/mcp behind OAuth 2.1 (PKCE, dynamic client registration, scopes scrape:read / scrape:write / accoun'
  name: MrScraper MCP Server
  slug: mrscraper-mcp-server
- baseURL: https://api.app.mrscraper.com
  baseurl_source: contract
  description: The Analytic API from MrScraper — 1 operation(s) for analytic.
  name: MrScraper Analytic API
  phrasing_intents:
  - id: get_api_v1_analytic_statuses
    intent: Get analytic statuses for a domain
    question: How do I see the analytic statuses for a domain?
  phrasing_ops: 1
  slug: mrscraper-analytic-api
- baseURL: https://api.mrscraper.com
  baseurl_source: declared
  description: The auth API from MrScraper — 1 operation(s) for auth.
  name: MrScraper Auth API
  phrasing_intents:
  - id: getSubscriptionAccounts
    intent: List accounts with subscription access
    question: Which accounts have subscription access to the scraper service?
  phrasing_ops: 1
  slug: mrscraper-auth-api
- baseURL: https://api.mrscraper.com
  baseurl_source: declared
  description: The gateway API from MrScraper — 1 operation(s) for gateway.
  name: MrScraper Gateway API
  phrasing_intents:
  - id: getRoot
    intent: Scrape a URL
    question: How do I scrape a website through the gateway?
  - id: postRoot
    intent: Queue a scraping task
    question: How do I queue a scrape without waiting for the result?
  phrasing_ops: 2
  slug: mrscraper-gateway-api
- baseURL: https://api.mrscraper.com
  baseurl_source: declared
  description: The jobs API from MrScraper — 2 operation(s) for jobs.
  name: MrScraper Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List scraping jobs
    question: Which scraping jobs have I created?
  - id: postJobs
    intent: Create a scraping job
    question: How do I schedule a new web scraping job?
  - id: getJobsById
    intent: Get a scraping job
    question: What status is a particular scraping job in?
  - id: putJobsById
    intent: Replace a scraping job
    question: How do I update an existing scraping job's name or status?
  phrasing_ops: 4
  slug: mrscraper-jobs-api
- baseURL: https://api.app.mrscraper.com
  baseurl_source: contract
  description: The Proxies API from MrScraper — 1 operation(s) for proxies.
  name: MrScraper Proxies API
  phrasing_intents:
  - id: get_api_v1_proxies_user_requests_bandwidth
    intent: Get proxy request bandwidth
    question: How much bandwidth have my proxy requests used?
  phrasing_ops: 1
  slug: mrscraper-proxies-api
- baseURL: https://api.app.mrscraper.com
  baseurl_source: contract
  description: The Results API from MrScraper — 1 operation(s) for results.
  name: MrScraper Results API
  phrasing_intents:
  - id: get_api_v1_results_resultId
    intent: Get one stored result
    question: How do I fetch the full output data and metadata for a stored result?
  phrasing_ops: 1
  slug: mrscraper-results-api
- baseURL: https://api.mrscraper.com
  baseurl_source: declared
  description: The storage API from MrScraper — 1 operation(s) for storage.
  name: MrScraper Storage API
  phrasing_intents:
  - id: getStorageByKey
    intent: Get a stored scraped result
    question: How do I fetch a stored scraped result by its key?
  phrasing_ops: 1
  slug: mrscraper-storage-api
- baseURL: https://api.mrscraper.com
  baseurl_source: declared
  description: The tasks API from MrScraper — 4 operation(s) for tasks.
  name: MrScraper Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List scraping tasks
    question: Which scraping tasks were created between two dates?
  - id: postTasks
    intent: Create a scraping task
    question: How do I queue a new browser task to scrape a website?
  - id: putTasksBulk
    intent: Replace all tasks in a batch
    question: Can I overwrite every task in a batch at once?
  - id: postTasksBulk
    intent: Create tasks in bulk
    question: How do I queue many scraping tasks in one request?
  - id: getTasksById
    intent: Get a scraping task
    question: What status and result does one task have?
  - id: putTasksById
    intent: Replace a scrape task
    question: How do I override a scraped job's details and result?
  - id: putTasksByIdStatus
    intent: Set a task's status and solution
    question: How do I mark a task as completed with a solution?
  phrasing_ops: 7
  slug: mrscraper-tasks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Mrscraper Webhooks
  slug: mrscraper-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mrscraper/capabilities/mrscraper-capability-edges.yml
  title: MrScraper Business Capability Map
  type: CapabilityMap
  url: capabilities/mrscraper-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.app.mrscraper.com</code
- group: agent
  href: https://artifacts.apis.io/mrscraper/agentic-access/mrscraper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mrscraper-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mrscraper/rate-limits/mrscraper-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mrscraper-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mrscraper/plans/mrscraper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mrscraper-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/rules/mrscraper-rules.yml
  title: ''
  type: Spectral
  url: rules/mrscraper-rules.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/json-ld/mrscraper-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mrscraper-context.jsonld
- group: design
  href: https://artifacts.apis.io/mrscraper/vocabulary/mrscraper-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mrscraper-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mrscraper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/asyncapi/mrscraper-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mrscraper-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/data-model/mrscraper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mrscraper-data-model.yml
- group: build
  href: https://artifacts.apis.io/mrscraper/cli/mrscraper-cli.yml
  title: ''
  type: CLI
  url: cli/mrscraper-cli.yml
- group: operate
  href: https://artifacts.apis.io/mrscraper/changelog/mrscraper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mrscraper-changelog.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/conventions/mrscraper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mrscraper-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mrscraper.com/trust
- group: auth
  href: https://artifacts.apis.io/mrscraper/scopes/mrscraper-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mrscraper-scopes.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/lifecycle/mrscraper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mrscraper-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/errors/mrscraper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mrscraper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mrscraper/conformance/mrscraper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mrscraper-conformance.yml
- group: other
  href: https://artifacts.apis.io/mrscraper/overlays/mrscraper-scraper-service-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mrscraper-scraper-service-gateway-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mrscraper/llms/mrscraper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mrscraper-llms.txt
- group: build
  href: https://artifacts.apis.io/mrscraper/mcp/mrscraper-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mrscraper-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mrscraper/mcp/mrscraper-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mrscraper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mrscraper/well-known/mrscraper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mrscraper-well-known.yml
- group: other
  href: https://artifacts.apis.io/mrscraper/hosts/mrscraper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mrscraper-hosts.yml
- group: other
  href: https://artifacts.apis.io/mrscraper/vendors/mrscraper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mrscraper-vendors.yml
- group: build
  href: https://artifacts.apis.io/mrscraper/packages/mrscraper-packages.yml
  title: ''
  type: SDKs
  url: packages/mrscraper-packages.yml
- group: build
  href: https://artifacts.apis.io/mrscraper/packages/mrscraper-packages.yml
  title: ''
  type: Packages
  url: packages/mrscraper-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mrscraper.com
- group: auth
  href: https://artifacts.apis.io/mrscraper/authentication/mrscraper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mrscraper-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mrscraper/security/mrscraper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mrscraper-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mrscraper/security/mrscraper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mrscraper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mrscraper.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mrscraper.com/docs/api/overview
- group: company
  title: ''
  type: Blog
  url: https://mrscraper.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mrscraper.com/docs/changelog/2026/v3.4.14
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mrscraper.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mrscraper.com/docs/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://mrscraper.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mrscraper.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://mrscraper.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mrscraper.com/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mrscraper-com
- group: start
  title: ''
  type: Login
  url: https://app.mrscraper.com
- group: build
  title: ''
  type: Integrations
  url: https://mrscraper.com/integrations
- group: commercial
  href: https://artifacts.apis.io/mrscraper/terms/mrscraper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mrscraper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mrscraper/privacy/mrscraper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mrscraper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mrscraper/compliance/mrscraper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mrscraper-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-gemini-cli-extension
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-copilot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-kiro-power
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-goose
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-opencode-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-grok-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mrscraper-com/mrscraper-chatgpt-plugin
created: '2026-10-07'
description: 'MrScraper is an AI-powered web scraping platform: a Scraper API (Web Renderer fetch, Scrape JSON/Markdown, screenshots, listing pages and sitemaps on api.mrscraper.com), a Platform API for creating, rerunning and managing scrapers and results (api.app.mrscraper.com/api/v1), Google SERP, residential proxies, a hosted OAuth 2.1 MCP server (mcp.mrscraper.com/mcp), a CLI with agent skills, Node, Python, LangChain and n8n SDKs, and webhooks.'
finops:
- has_sources: true
  method: derived
  name: MrScraper Finops
  primary_unit: subscription
  service_category: ''
  slug: mrscraper-finops
  template: false
image: https://mrscraper.com/og.png
json_schemas:
- name: auth.SubscriptionAccount
  property_count: 16
  slug: mrscraper-auth-subscription-account
- name: gateway.RequestBody
  property_count: 8
  slug: mrscraper-gateway-request-body
- name: GetApiV1ProxiesUserRequestsBandwidthResponse
  property_count: 2
  slug: mrscraper-get-api-v1-proxies-user-requests-bandwidth-response
- name: GetApiV1ResultsResultidResponse
  property_count: 3
  slug: mrscraper-get-api-v1-results-resultid-response
- name: job.Job
  property_count: 6
  slug: mrscraper-job-job
- name: task.Task
  property_count: 19
  slug: mrscraper-task-task
- name: task.TaskSwagger
  property_count: 20
  slug: mrscraper-task-task-swagger
- name: task.UpdateTaskStatusRequest
  property_count: 4
  slug: mrscraper-task-update-task-status-request
jsonld:
- class_count: 18
  name: Mrscraper Context
  property_count: 65
  slug: mrscraper-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mrscraper.com over streamable HTTP requiring OAuth; 7 tools listed.
  name: MrScraper MCP
  slug: mrscraper-mcp
modified: '2026-10-07'
name: MrScraper
nav: Providers
network: true
overview: 'MrScraper publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analytic API, Auth API, Gateway API, and 7 more. Tagged areas include Company, Web Scraping, Data Extraction, Proxies, and AI Agents.


  The MrScraper catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MrScraper''s developer surface includes CLI, changelog, authentication, API reference, engineering blog, documentation, getting-started guide, and 51 more developer resources.'
plans:
- name: MrScraper Plans Pricing
  plan_count: 4
  slug: mrscraper-plans-pricing
- name: MrScraper Price Estimates
  plan_count: 0
  slug: mrscraper-price-estimates
random_paper: 15
rate_limits:
- limit_count: 3
  name: MrScraper Rate Limits
  slug: mrscraper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: MrScraper API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: mrscraper-rules
scopes:
- name: MrScraper Scopes
  scope_count: 4
  slug: mrscraper-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.75
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 50.5
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 44.4
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mrscraper/mrscraper-2026-10-11T111318.png
security:
- kind: authentication
  name: MrScraper Authentication
  slug: mrscraper-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: MrScraper Domain Security
  slug: mrscraper-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: MrScraper Trust Center
  slug: mrscraper-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: mrscraper-fetch
  slug: mrscraper-fetch
  url: https://artifacts.apis.io/mrscraper/skills/mrscraper-fetch.md
- name: mrscraper-scrape
  slug: mrscraper-scrape
  url: https://artifacts.apis.io/mrscraper/skills/mrscraper-scrape.md
- name: mrscraper-serp
  slug: mrscraper-serp
  url: https://artifacts.apis.io/mrscraper/skills/mrscraper-serp.md
- name: mrscraper
  slug: mrscraper
  url: https://artifacts.apis.io/mrscraper/skills/mrscraper.md
slug: mrscraper
tags:
- Company
- Web Scraping
- Data Extraction
- Proxies
- AI Agents
- MCP
- Search
- Browser Automation
website: https://mrscraper.com
---
