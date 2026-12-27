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
  band_gated_from: agent-native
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Nimbleway Agentic Access
  operation_count: 42
  slug: nimbleway-agentic-access
  summary_line: 42 operations · 21 acting
api_count: 1
apis:
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Agents API from Nimbleway — 7 operation(s) for agents.
  name: Nimbleway Agents API
  phrasing_intents:
  - id: postV1AgentsRun
    intent: Run a search agent in real time
    question: How do I run a search agent and get results back immediately?
  - id: postV1AgentsAsync
    intent: Run a search agent asynchronously
    question: Can I kick off a search agent run and fetch results later?
  - id: postV1AgentsBatch
    intent: Run several agents in one request
    question: Can I run a batch of agent requests in a single call?
  - id: postV1AgentsGenerations
    intent: Generate a new agent
    question: How do I create a new agent from a generation?
  - id: getV1AgentsGenerationsByGenerationId
    intent: Get an agent generation
    question: How do I check the status of an agent generation?
  - id: getV1Agents
    intent: List search agents
    question: Which search agents are available to me?
  - id: getV1AgentsByAgentName
    intent: Get details of one agent
    question: What does a specific search agent do and how do I use it?
  phrasing_ops: 7
  slug: nimbleway-agents-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Crawl API from Nimbleway — 2 operation(s) for crawl.
  name: Nimbleway Crawl API
  phrasing_intents:
  - id: postV1Crawl
    intent: Start a web crawl
    question: How do I crawl a website and its sitemap?
  - id: getV1Crawl
    intent: List web crawls
    question: Which web crawls are still running?
  - id: getV1CrawlById
    intent: Get a web crawl
    question: What is the status of a specific crawl?
  - id: deleteV1CrawlById
    intent: Cancel a web crawl
    question: How do I stop a crawl that is still running?
  phrasing_ops: 4
  slug: nimbleway-crawl-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Domain Knowledge API from Nimbleway — 1 operation(s) for domain knowledge.
  name: Nimbleway Domain Knowledge API
  phrasing_intents:
  - id: getV1DomainKnowledgeDriver
    intent: Find the suggested driver for a URL or agent
    question: Which driver does Nimble suggest for a given URL?
  phrasing_ops: 1
  slug: nimbleway-domain-knowledge-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Extract API from Nimbleway — 3 operation(s) for extract.
  name: Nimbleway Extract API
  phrasing_intents:
  - id: postV1Extract
    intent: Extract data from a single URL
    question: How do I scrape a website and extract its data in one request?
  - id: postV1ExtractAsync
    intent: Extract data from a URL and deliver results later
    question: How do I scrape a large website and get the results delivered to a callback URL later?
  - id: postV1ExtractBatch
    intent: Extract data from many URLs in one request
    question: Can I extract data from a whole list of URLs in a single batch request?
  phrasing_ops: 3
  slug: nimbleway-extract-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Fast SERP API from Nimbleway — 1 operation(s) for fast serp.
  name: Nimbleway Fast SERP API
  phrasing_intents:
  - id: postV1RealtimeSerp
    intent: Get fast Google SERP results
    question: Can I get Google search results back in real time?
  phrasing_ops: 1
  slug: nimbleway-fast-serp-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Jobs API from Nimbleway — 9 operation(s) for jobs.
  name: Nimbleway Jobs API
  phrasing_intents:
  - id: list_jobs_v1_jobs_get
    intent: List jobs
    question: Which jobs are set up in my Nimble account?
  - id: create_job_v1_jobs_post
    intent: Create a job
    question: How do I schedule a job to run automatically?
  - id: get_job_v1_jobs__job_id__get
    intent: Get a job
    question: What inputs and destination does a job have?
  - id: update_job_v1_jobs__job_id__patch
    intent: Update a job
    question: Can I change a job's schedule?
  - id: delete_job_v1_jobs__job_id__delete
    intent: Delete a job
    question: How do I remove a job I no longer need?
  - id: list_job_runs_v1_jobs__job_id__runs_get
    intent: List a job's runs
    question: What runs have been executed for a job?
  - id: trigger_job_run_v1_jobs__job_id__runs_post
    intent: Trigger a job run
    question: How do I run a job on demand instead of on schedule?
  - id: get_run_v1_jobs_runs__run_id__get
    intent: Get a job run
    question: What was the status of a particular job run?
  phrasing_ops: 13
  slug: nimbleway-jobs-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Map API from Nimbleway — 1 operation(s) for map.
  name: Nimbleway Map API
  phrasing_intents:
  - id: postV1Map
    intent: Map a URL's links
    question: How do I get the links from a website for AI indexing?
  phrasing_ops: 1
  slug: nimbleway-map-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Media API from Nimbleway — 2 operation(s) for media.
  name: Nimbleway Media API
  phrasing_intents:
  - id: postV1Media
    intent: Download media from a URL
    question: How do I download a video or image from a URL through the media API?
  - id: postV1MediaAsync
    intent: Download media to storage asynchronously
    question: Can I download a large media file and have it saved to S3 or Google Cloud?
  phrasing_ops: 2
  slug: nimbleway-media-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Search API from Nimbleway — 1 operation(s) for search.
  name: Nimbleway Search API
  phrasing_intents:
  - id: postV1Search
    intent: Search the web with AI
    question: How do I search the web for a query and get results back?
  phrasing_ops: 1
  slug: nimbleway-search-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The SERP API from Nimbleway — 3 operation(s) for serp.
  name: Nimbleway SERP API
  phrasing_intents:
  - id: postV1Serp
    intent: Run a web search and return results
    question: How do I search the web for a keyword and get results back right away?
  - id: postV1SerpAsync
    intent: Run a web search and store results asynchronously
    question: Can I kick off a web search and get the results later from storage?
  - id: postV1SerpBatch
    intent: Run a batch of web searches
    question: Can I run many web searches in one request?
  phrasing_ops: 3
  slug: nimbleway-serp-api
- baseURL: https://sdk.nimbleway.com/v1
  baseurl_source: declared
  description: The Tasks API from Nimbleway — 6 operation(s) for tasks.
  name: Nimbleway Tasks API
  phrasing_intents:
  - id: getV1Tasks
    intent: List async tasks
    question: Which async tasks have I submitted?
  - id: getV1TasksByTaskId
    intent: Check an async task's status
    question: Has my async task finished yet?
  - id: getV1TasksByTaskIdResults
    intent: Get an async task's results
    question: Where do I download the output of a completed task?
  - id: getV1Batches
    intent: List batches
    question: What batches have I created?
  - id: getV1BatchesByBatchId
    intent: Get a batch's details
    question: Which tasks are in a particular batch?
  - id: getV1BatchesByBatchIdProgress
    intent: Get a batch's progress
    question: How far along is a batch without loading every task?
  phrasing_ops: 6
  slug: nimbleway-tasks-api
artifact_total: 35
collections:
- collection_type: open
  name: Nimble SDK Agents API
  slug: open-nimbleway-agents-api
- collection_type: open
  name: Nimble SDK Agents Crawl API
  slug: open-nimbleway-crawl-api
- collection_type: open
  name: Nimble SDK Agents Domain Knowledge API
  slug: open-nimbleway-domain-knowledge-api
- collection_type: open
  name: Nimble SDK Agents Extract API
  slug: open-nimbleway-extract-api
- collection_type: open
  name: Nimble SDK Agents Fast SERP API
  slug: open-nimbleway-fast-serp-api
- collection_type: open
  name: Nimble SDK Agents Jobs API
  slug: open-nimbleway-jobs-api
- collection_type: open
  name: Nimble SDK Agents Map API
  slug: open-nimbleway-map-api
- collection_type: open
  name: Nimble SDK Agents Media API
  slug: open-nimbleway-media-api
- collection_type: open
  name: Nimble SDK Agents Search API
  slug: open-nimbleway-search-api
- collection_type: open
  name: Nimble SDK Agents SERP API
  slug: open-nimbleway-serp-api
- collection_type: open
  name: Nimble SDK Agents Tasks API
  slug: open-nimbleway-tasks-api
common:
- group: commercial
  href: https://artifacts.apis.io/nimbleway/plans/nimbleway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nimbleway-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nimbleway.com/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nimbleway.com/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nimbleway.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nimbleway.com/api-reference/introduction
- group: docs
  href: https://artifacts.apis.io/nimbleway/openapi/_original/nimbleway-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/nimbleway-openapi.json
- group: auth
  href: https://artifacts.apis.io/nimbleway/authentication/nimbleway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimbleway-authentication.yml
- group: design
  href: https://artifacts.apis.io/nimbleway/conventions/nimbleway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nimbleway-conventions.yml
- group: design
  href: https://artifacts.apis.io/nimbleway/errors/nimbleway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nimbleway-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/nimbleway/rate-limits/nimbleway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nimbleway-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nimbleway/data-model/nimbleway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nimbleway-data-model.yml
- group: other
  href: https://artifacts.apis.io/nimbleway/overlays/nimbleway-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nimbleway-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/nimbleway/lifecycle/nimbleway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nimbleway-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nimbleway.com
- group: operate
  href: https://artifacts.apis.io/nimbleway/changelog/nimbleway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nimbleway-changelog.yml
- group: design
  href: https://artifacts.apis.io/nimbleway/conformance/nimbleway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nimbleway-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nimbleway.com/trust
- group: auth
  href: https://artifacts.apis.io/nimbleway/security/nimbleway-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nimbleway-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nimbleway/security/nimbleway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimbleway-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nimbleway/agentic-access/nimbleway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nimbleway-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/nimbleway/mcp/nimbleway-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nimbleway-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nimbleway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nimbleway/llms/nimbleway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimbleway-llms.txt
- group: build
  href: https://artifacts.apis.io/nimbleway/packages/nimbleway-packages.yml
  title: ''
  type: Packages
  url: packages/nimbleway-packages.yml
- group: build
  href: https://artifacts.apis.io/nimbleway/packages/nimbleway-packages.yml
  title: ''
  type: SDKs
  url: packages/nimbleway-packages.yml
- group: build
  href: https://artifacts.apis.io/nimbleway/cli/nimbleway-cli.yml
  title: ''
  type: CLI
  url: cli/nimbleway-cli.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nimbleway
- group: company
  title: ''
  type: Blog
  url: https://www.nimbleway.com/blog
- group: operate
  title: ''
  type: Support
  url: https://portal.usepylon.com/nimble
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nimbleway.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://online.nimbleway.com/signup
- group: start
  title: ''
  type: Login
  url: https://online.nimbleway.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nimbleway.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nimbleway.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://nimbleway.com
- group: commercial
  href: https://artifacts.apis.io/nimbleway/terms/nimbleway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nimbleway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nimbleway/privacy/nimbleway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nimbleway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nimbleway/compliance/nimbleway-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nimbleway-compliance.yml
- group: other
  href: https://artifacts.apis.io/nimbleway/eligibility/nimbleway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nimbleway-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nimbleway/data-license/nimbleway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nimbleway-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nimbleway/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nimbleway/webrouter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nimbleway/hermes-nimble-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nimbleway/cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nimbleway/web-toolkits
created: '2026-07-17'
description: Nimble (Nimbleway) is a real-time web data intelligence platform that turns any public web page into structured, analysis-ready data at scale. Its AI-Native SDK exposes Search, Extract, Map, Crawl, SERP, Media Download, and Web Search Agents over a single REST API (https://sdk.nimbleway.com/v1), plus a managed Jobs layer for recurring, scheduled collection. Nimble ships first-party Python, TypeScript, Go (CLI), LangChain, Scrapy, and Vercel AI SDK libraries, an official Model Context Protocol server, and native connectors for Databricks, Snowflake, Azure, and Claude. The platform is SOC 2, GDPR, and CCPA compliant. Originally added to the API Evangelist network as a Norwest Venture Partners portfolio lead, now enriched from Nimble's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Nimbleway Finops
  primary_unit: 1k requests
  service_category: ''
  slug: nimbleway-finops
  template: false
image: https://logo.clearbit.com/nimbleway.com
layout: provider
mcp_servers:
- description: Official Nimble MCP Server. Exposes Nimble's full web data platform (search, extract, map, crawl, structured-data agents) as MCP tools to any compatible AI client. Listed on Azure MCP Center, Databric
  name: Nimbleway MCP Server
  slug: nimble-mcp-server
modified: '2026-07-20'
name: Nimbleway
nav: Providers
network: true
overview: 'Nimbleway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agents API, Crawl API, Domain Knowledge API, and 8 more. Tagged areas include Company, Web Data, Web Scraping, Data Extraction, and Web Search.


  The Nimbleway catalog on APIs.io includes 1 Spectral governance ruleset.


  Nimbleway''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, CLI, engineering blog, and 38 more developer resources.'
plans:
- name: Nimbleway Plans Pricing
  plan_count: 11
  slug: nimbleway-plans-pricing
- name: Nimbleway Price Estimates
  plan_count: 0
  slug: nimbleway-price-estimates
random_paper: 8
rate_limits:
- limit_count: 2
  name: Nimbleway Rate Limits
  slug: nimbleway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Nimbleway API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 9
  slug: nimbleway-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.2
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 57.1
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nimbleway/nimbleway-2026-08-07T185313.png
security:
- kind: authentication
  name: Nimbleway Authentication
  slug: nimbleway-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nimbleway Domain Security
  slug: nimbleway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Nimbleway Trust Center
  slug: nimbleway-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Crawl a website and collect the results
  slug: nimbleway-crawl-a-site
  url: https://artifacts.apis.io/nimbleway/skills/nimbleway-crawl-a-site.md
- name: Run a Web Search Agent (async, with task polling)
  slug: nimbleway-run-web-search-agent
  url: https://artifacts.apis.io/nimbleway/skills/nimbleway-run-web-search-agent.md
- name: Search the live web and extract a page
  slug: nimbleway-search-and-extract
  url: https://artifacts.apis.io/nimbleway/skills/nimbleway-search-and-extract.md
slug: nimbleway
tags:
- Company
- Web Data
- Web Scraping
- Data Extraction
- Web Search
- Proxies
- AI Agents
- MCP
website: https://nimbleway.com
---
