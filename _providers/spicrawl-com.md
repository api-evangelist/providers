---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: spicrawl-com Agentic Access
  operation_count: 27
  slug: spicrawl-com-agentic-access
  summary_line: 27 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  description: Scrape many URLs as one asynchronous job.
  name: spicrawl-com Batch API
  phrasing_intents:
  - id: batchCreate
    intent: Submit a batch of URLs to scrape
    question: How do I queue a batch of URLs for scraping?
  - id: batchList
    intent: List asynchronous scraping jobs
    question: Which scraping jobs have I submitted?
  - id: batchGet
    intent: Get a batch job's progress
    question: How far along is my scraping job?
  - id: batchResults
    intent: Page through finished items of a batch job
    question: Where do I read the results of finished items in a batch job?
  - id: batchTaskContent
    intent: Get the payload of one finished item
    question: How do I fetch the raw output of a single finished item?
  - id: batchCancel
    intent: Cancel a scraping job
    question: How do I stop a scraping job that is still running?
  - id: batchRetry
    intent: Re-run the failed items of a job
    question: How do I retry only the URLs that failed in a batch job?
  - id: batchAppend
    intent: Add URLs to an open batch job
    question: How do I add more URLs to a batch job that is still accepting items?
  phrasing_ops: 9
  slug: spicrawl-com-batch-api
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  description: Drive a hosted browser over a DevTools Protocol (CDP) WebSocket.
  name: spicrawl-com Browser API
  phrasing_intents:
  - id: browserConnect
    intent: Open a DevTools Protocol WebSocket to a cloud browser
    question: How do I connect a CDP client to a cloud browser over WebSocket?
  - id: browserToken
    intent: Mint a single-use connect URL for the browser WebSocket
    question: How do I get a short-lived URL to connect a CDP client to a cloud browser?
  phrasing_ops: 2
  slug: spicrawl-com-browser-api
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  description: Deployment capacity and readiness.
  name: spicrawl-com Fleet API
  phrasing_intents:
  - id: fleetListWorkers
    intent: List the deployment's workers by kind
    question: How many browser, egress, extract and batch workers are publishing and ready?
  phrasing_ops: 1
  slug: spicrawl-com-fleet-api
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  conformant_ops: 2
  description: Liveness and readiness probes.
  name: spicrawl-com Health API
  phrasing_intents:
  - id: healthLive
    intent: Check liveness
    question: Is the process up and serving HTTP?
  - id: healthReady
    intent: Check readiness
    question: Are all data-plane workers up?
  phrasing_ops: 2
  slug: spicrawl-com-health-api
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  description: Inspect the history of requests made in this key's project, or with the `read` scope in every project of its organization.
  name: spicrawl-com Requests API
  phrasing_intents:
  - id: requestsList
    intent: List recent requests made by the key
    question: How do I see every request my API key made recently?
  - id: requestsGet
    intent: Get one request record
    question: How do I look up a single request by its id?
  phrasing_ops: 2
  slug: spicrawl-com-requests-api
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  description: Fetch, render and extract one URL synchronously.
  name: spicrawl-com Scrape API
  phrasing_intents:
  - id: scrapeGet
    intent: Scrape a URL with query parameters
    question: How do I fetch a page's HTML or text with a GET request?
  - id: scrapePost
    intent: Scrape a URL with a JSON body
    question: Can I scrape a page by sending the URL in a JSON body?
  phrasing_ops: 2
  slug: spicrawl-com-scrape-api
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  description: Reuse cookies, storage and an exit IP across requests.
  name: spicrawl-com Sessions API
  phrasing_intents:
  - id: sessionsCreate
    intent: Create a browser session
    question: How do I create a session that remembers my login?
  - id: sessionsList
    intent: List browser sessions
    question: Which browser sessions have I created?
  - id: sessionsGet
    intent: Get a session's metadata
    question: What is the status of a session?
  - id: sessionsDelete
    intent: Delete a session and its context
    question: How do I permanently delete a session?
  - id: sessionsGetContext
    intent: Dump a session's cookies and storage
    question: How do I read the cookies stored in a session?
  - id: sessionsRelease
    intent: Release a session and purge its context
    question: How do I end a session and clear its stored cookies?
  phrasing_ops: 6
  slug: spicrawl-com-sessions-api
- baseURL: https://api.spicrawl.com
  baseurl_source: declared
  description: Credits and volume over time. Requires the `read` scope.
  name: spicrawl-com Usage API
  phrasing_intents:
  - id: usageGet
    intent: Read billed usage over a window
    question: How much did my organization use over the last 30 days?
  - id: usageSummary
    intent: See current-period usage against the plan allowance
    question: How much of my monthly credit allowance have I used so far?
  - id: usageReconciliation
    intent: Reconcile billed usage against the request log
    question: Did I get overcharged for a day compared with my request log?
  phrasing_ops: 3
  slug: spicrawl-com-usage-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/spicrawl-com/capabilities/spicrawl-com-capability-edges.yml
  title: spicrawl-com Business Capability Map
  type: CapabilityMap
  url: capabilities/spicrawl-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spicrawl-com/agentic-access/spicrawl-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spicrawl-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spicrawl-com/rate-limits/spicrawl-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spicrawl-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spicrawl-com/plans/spicrawl-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spicrawl-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spicrawl-com/rules/spicrawl-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spicrawl-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spicrawl-com/json-ld/spicrawl-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spicrawl-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spicrawl-com/vocabulary/spicrawl-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spicrawl-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spicrawl-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spicrawl-com/data-model/spicrawl-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spicrawl-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/spicrawl-com/cli/spicrawl-com-cli.yml
  title: ''
  type: CLI
  url: cli/spicrawl-com-cli.yml
- group: design
  href: https://artifacts.apis.io/spicrawl-com/conventions/spicrawl-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spicrawl-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spicrawl-com/authentication/spicrawl-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spicrawl-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spicrawl-com/scopes/spicrawl-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spicrawl-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/spicrawl-com/errors/spicrawl-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spicrawl-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spicrawl-com/conformance/spicrawl-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spicrawl-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spicrawl-com/llms/spicrawl-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spicrawl-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/spicrawl-com/well-known/spicrawl-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spicrawl-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/spicrawl-com/hosts/spicrawl-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spicrawl-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spicrawl-com/vendors/spicrawl-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spicrawl-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/spicrawl-com/packages/spicrawl-com-packages.yml
  title: ''
  type: Packages
  url: packages/spicrawl-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@spicrawl/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.spicrawl.com`
- group: auth
  href: https://artifacts.apis.io/spicrawl-com/security/spicrawl-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spicrawl-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spicrawl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spicrawl.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spicrawl.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spicrawl.com/api-reference/introduction
- group: operate
  title: ''
  type: Support
  url: https://spicrawl.com/support
- group: company
  title: ''
  type: Blog
  url: https://spicrawl.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OfficialSpicrawl
- group: commercial
  title: ''
  type: Pricing
  url: https://spicrawl.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://spicrawl.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spicrawl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spicrawl.com/privacy
- group: commercial
  href: https://artifacts.apis.io/spicrawl-com/terms/spicrawl-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spicrawl-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spicrawl-com/privacy/spicrawl-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spicrawl-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/spicrawl-com/ai-preferences/spicrawl-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spicrawl-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialspicrawl/docs2skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialspicrawl/change-monitor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialspicrawl/price-tracker
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officialspicrawl/agent-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spicrawl.com/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Spicrawl provides a web data API that fetches, renders, and extracts any URL into clean markdown, HTML, JSON, or PDF. It supports JavaScript rendering, batch processing, login session reuse, and offers flexible output formats for AI agents and developers. The platform includes a REST endpoint at /v1/scrape, detailed documentation, SDKs, and a CLI tool, enabling developers to integrate web content extraction into applications with simple GET/POST calls. Spicrawl aims to simplify web data acquisition while handling anti-bot challenges and providing transparent credit usage.
finops:
- has_sources: true
  method: derived
  name: spicrawl-com Finops
  primary_unit: ''
  service_category: ''
  slug: spicrawl-com-finops
  template: true
image: https://spicrawl.com/spicrawl-logo.png
json_schemas:
- name: BatchCreateRequest
  property_count: 50
  slug: spicrawl-com-batch-create-request
- name: BatchJob
  property_count: 24
  slug: spicrawl-com-batch-job
- name: BatchResultLine
  property_count: 16
  slug: spicrawl-com-batch-result-line
- name: FleetList
  property_count: 1
  slug: spicrawl-com-fleet-list
- name: HealthLive
  property_count: 1
  slug: spicrawl-com-health-live
- name: HealthReady
  property_count: 2
  slug: spicrawl-com-health-ready
- name: RequestLogEntry
  property_count: 19
  slug: spicrawl-com-request-log-entry
- name: RequestLogPage
  property_count: 2
  slug: spicrawl-com-request-log-page
- name: ScrapeRequest
  property_count: 41
  slug: spicrawl-com-scrape-request
- name: SessionCreateRequest
  property_count: 10
  slug: spicrawl-com-session-create-request
- name: Session
  property_count: 18
  slug: spicrawl-com-session
- name: UsageBreakdown
  property_count: 8
  slug: spicrawl-com-usage-breakdown
- name: UsageByKey
  property_count: 3
  slug: spicrawl-com-usage-by-key
- name: UsageReconciliation
  property_count: 6
  slug: spicrawl-com-usage-reconciliation
- name: UsageSummary
  property_count: 10
  slug: spicrawl-com-usage-summary
jsonld:
- class_count: 65
  name: Spicrawl Com Context
  property_count: 281
  slug: spicrawl-com-context
layout: provider
modified: '2026-10-31'
name: spicrawl-com
nav: Providers
network: true
overview: 'spicrawl-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Batch API, Browser API, Fleet API, and 5 more. Tagged areas include Company, Web Scraping, Data Extraction, Automation, and Artificial Intelligence.


  The spicrawl-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  spicrawl-com''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: spicrawl-com Plans Pricing
  plan_count: 1
  slug: spicrawl-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: spicrawl-com Rate Limits
  slug: spicrawl-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: spicrawl-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: spicrawl-com-rules
scopes:
- name: spicrawl-com Scopes
  scope_count: 5
  slug: spicrawl-com-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.81
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 73.7
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spicrawl-com/spicrawl-com-2026-11-03T143634.png
security:
- kind: authentication
  name: spicrawl-com Authentication
  slug: spicrawl-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: spicrawl-com Domain Security
  slug: spicrawl-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: batch
  slug: spicrawl-com-batch
  url: https://artifacts.apis.io/spicrawl-com/skills/spicrawl-com-batch.md
- name: browser
  slug: spicrawl-com-browser
  url: https://artifacts.apis.io/spicrawl-com/skills/spicrawl-com-browser.md
- name: scrape
  slug: spicrawl-com-scrape
  url: https://artifacts.apis.io/spicrawl-com/skills/spicrawl-com-scrape.md
- name: sessions
  slug: spicrawl-com-sessions
  url: https://artifacts.apis.io/spicrawl-com/skills/spicrawl-com-sessions.md
slug: spicrawl-com
tags:
- Company
- Web Scraping
- Data Extraction
- Automation
- Artificial Intelligence
website: https://spicrawl.com/
---
