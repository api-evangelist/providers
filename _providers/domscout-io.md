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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: domscout Agentic Access
  operation_count: 39
  slug: domscout-io-agentic-access
  summary_line: 39 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Model Context Protocol server exposing the domscout capture routes as task-shaped tools, served over Streamable HTTP with OAuth or a bearer key, and as the @domscout/mcp stdio package.
  name: domscout MCP Server
  slug: domscout-mcp
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Credit balance, quota, and pricing. Never billed.
  name: domscout Account API
  slug: domscout-io-account-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Provider-backed structured extraction from supplied page content.
  name: domscout AI API
  slug: domscout-io-ai-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: A bounded collection of independent capture jobs.
  name: domscout Batch API
  slug: domscout-io-batch-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Screenshot, PDF, DOM-inspection, automation, and extraction requests.
  name: domscout Capture API
  slug: domscout-io-capture-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: A bounded, allowlisted, robots-aware site crawl.
  name: domscout Crawl API
  slug: domscout-io-crawl-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Submit a stored crawl on an interval of a day or more. Business and above.
  name: domscout Crawl schedules API
  slug: domscout-io-crawl-schedules-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: URL discovery from XML sitemaps and same-site page links.
  name: domscout Discovery API
  slug: domscout-io-discovery-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: The calling model reports a problem, gap, or idea. Never billed.
  name: domscout Feedback API
  slug: domscout-io-feedback-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Durable asynchronous work and cancellation.
  name: domscout Jobs API
  slug: domscout-io-jobs-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Scheduled unattended checks of a URL, and their run history.
  name: domscout Monitors API
  slug: domscout-io-monitors-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: External web search with optional guarded result scraping.
  name: domscout Search API
  slug: domscout-io-search-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Account-scoped embedding, indexing, and semantic retrieval.
  name: domscout Semantic Index API
  slug: domscout-io-semantic-index-api
- baseURL: https://api.domscout.io
  baseurl_source: declared
  description: Stored outbound webhook deliveries and manual replay.
  name: domscout Webhooks API
  slug: domscout-io-webhooks-api
artifact_total: 33
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.domscout.io`
- group: agent
  href: https://artifacts.apis.io/domscout-io/agentic-access/domscout-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/domscout-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/domscout-io/rate-limits/domscout-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domscout-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/domscout-io/plans/domscout-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domscout-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/rules/domscout-io-rules.yml
  title: ''
  type: Spectral
  url: rules/domscout-io-rules.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/json-ld/domscout-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/domscout-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/domscout-io/vocabulary/domscout-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/domscout-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/domscout-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/data-model/domscout-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domscout-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/domscout-io/changelog/domscout-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/domscout-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/conventions/domscout-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/domscout-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/conventions/domscout-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domscout-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/domscout-io/security/domscout-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/domscout-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.domscout.io/terms
- group: design
  href: https://artifacts.apis.io/domscout-io/lifecycle/domscout-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domscout-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/errors/domscout-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/domscout-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/errors/domscout-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domscout-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/domscout-io/conformance/domscout-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domscout-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/domscout-io/llms/domscout-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domscout-io-llms.txt
- group: build
  href: https://artifacts.apis.io/domscout-io/mcp/domscout-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/domscout-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/domscout-io/mcp/domscout-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/domscout-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/domscout-io/well-known/domscout-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domscout-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/domscout-io/hosts/domscout-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/domscout-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/domscout-io/vendors/domscout-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/domscout-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/domscout-io/packages/domscout-io-packages.yml
  title: ''
  type: SDKs
  url: packages/domscout-io-packages.yml
- group: build
  href: https://artifacts.apis.io/domscout-io/packages/domscout-io-packages.yml
  title: ''
  type: Packages
  url: packages/domscout-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.domscout.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.domscout.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.domscout.io/llms-full.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://www.domscout.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.domscout.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.domscout.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jkresearch8
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/jkresearch8/domscout-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.domscout.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.domscout.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.domscout.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.domscout.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.domscout.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.domscout.io/security
- group: other
  title: ''
  type: Playground
  url: https://www.domscout.io/docs/playground
- group: auth
  href: https://artifacts.apis.io/domscout-io/authentication/domscout-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domscout-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/domscout-io/security/domscout-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/domscout-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/domscout-io/security/domscout-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domscout-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://www.domscout.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.domscout.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.domscout.io/privacy
created: '2026-12-24'
description: domscout is a browser API for AI agents and developers, operated by an individual owner (not a registered company). It renders pages in isolated headless Chromium and returns screenshots, PDFs, clean Markdown, selector and LLM-based structured extraction, DOM and accessibility snapshots, scripted page automation, durable jobs, batches, bounded robots-respecting crawls, site maps, a semantic vector index, recurring change monitors with signed webhooks, and credit-metered plans. It also ships an MCP server, hosted at www.domscout.io/mcp and as the @domscout/mcp npm package.
image: https://www.domscout.io/opengraph-image?28dacf3700efbc93
json_schemas:
- name: CreditSummary
  property_count: 6
  slug: domscout-io-credit-summary
- name: ExtractRequest
  property_count: 8
  slug: domscout-io-extract-request
- name: MonitorRun
  property_count: 15
  slug: domscout-io-monitor-run
- name: Monitor
  property_count: 22
  slug: domscout-io-monitor
- name: ScreenshotRequest
  property_count: 58
  slug: domscout-io-screenshot-request
- name: ScreenshotResponse
  property_count: 26
  slug: domscout-io-screenshot-response
jsonld:
- class_count: 98
  name: Domscout Io Context
  property_count: 431
  slug: domscout-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.domscout.io requiring OAuth; 12 tools listed.
  name: domscout MCP server
  slug: io-github-jkresearch8-domscout
modified: '2026-12-25'
name: domscout
nav: Providers
network: true
overview: 'domscout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, AI API, Batch API, and 11 more. Tagged areas include Company, Browser Automation, Screenshots, Web Scraping, and Markdown.


  The domscout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  domscout''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 40 more developer resources.'
plans:
- name: domscout Plans Pricing
  plan_count: 4
  slug: domscout-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: domscout Rate Limits
  slug: domscout-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: domscout API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 10
  slug: domscout-io-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.74
      facet: regulatory
      mean: 15.1
      score: 46.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.11
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: domscout Authentication
  slug: domscout-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: domscout Domain Security
  slug: domscout-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: domscout Vulnerability Disclosure
  slug: domscout-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: domscout Trust Center
  slug: domscout-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: domscout-io-capture-page
  slug: domscout-io-capture-page
  url: https://artifacts.apis.io/domscout-io/skills/domscout-io-capture-page.md
- name: domscout-io-crawl-site
  slug: domscout-io-crawl-site
  url: https://artifacts.apis.io/domscout-io/skills/domscout-io-crawl-site.md
- name: domscout-io-monitor-page-changes
  slug: domscout-io-monitor-page-changes
  url: https://artifacts.apis.io/domscout-io/skills/domscout-io-monitor-page-changes.md
slug: domscout-io
tags:
- Company
- Browser Automation
- Screenshots
- Web Scraping
- Markdown
- Crawling
- AI Agents
- MCP
- Web Monitoring
- Headless Chrome
website: https://www.domscout.io/
---
