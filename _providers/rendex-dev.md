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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: rendex-dev Agentic Access
  operation_count: 21
  slug: rendex-dev-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.rendex.dev
  baseurl_source: declared
  description: Plan, usage, and upgrade information
  name: rendex-dev Account API
  phrasing_intents:
  - id: getAccount
    intent: Check my plan, usage and rate limit
    question: Which plan am I on and how many credits have I used this month?
  phrasing_ops: 1
  slug: rendex-dev-account-api
- baseURL: https://api.rendex.dev
  baseurl_source: declared
  description: Multi-URL batch capture
  name: rendex-dev Batch API
  phrasing_intents:
  - id: postScreenshotBatch
    intent: Capture screenshots of many URLs
    question: How do I capture screenshots of up to 500 URLs in one request?
  phrasing_ops: 1
  slug: rendex-dev-batch-api
- baseURL: https://api.rendex.dev
  baseurl_source: declared
  conformant_ops: 2
  description: Service health checks
  name: rendex-dev Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check that the rendering API is running
    question: Is the Rendex rendering API up and responding?
  - id: deepHealthCheck
    intent: Check that dependencies are connected
    question: Are the database and billing dependencies reachable?
  phrasing_ops: 2
  slug: rendex-dev-health-api
- baseURL: https://api.rendex.dev
  baseurl_source: declared
  description: Async job and batch status polling
  name: rendex-dev Jobs API
  phrasing_intents:
  - id: getJobStatus
    intent: Check an async screenshot job
    question: Has my async screenshot job finished?
  - id: getBatchStatus
    intent: Check a batch screenshot request
    question: How far along is my batch of URL screenshots?
  phrasing_ops: 2
  slug: rendex-dev-jobs-api
- baseURL: https://api.rendex.dev
  baseurl_source: declared
  description: Capture webpage screenshots
  name: rendex-dev Screenshot API
  phrasing_intents:
  - id: getScreenshot
    intent: Capture a screenshot from a URL
    question: Can I capture a screenshot of a webpage with a simple GET request?
  - id: postScreenshot
    intent: Capture a screenshot with a JSON body
    question: How do I capture a screenshot of a page that loads JavaScript?
  - id: postScreenshotJson
    intent: Capture a screenshot and return it as base64 JSON
    question: Can I get a screenshot back as a base64 string inside a JSON object?
  - id: createRenderLink
    intent: Mint a signed hosted render URL
    question: How do I create a shareable link that renders a page on the first visit?
  - id: serveRenderLink
    intent: Serve a hosted render link
    question: What happens when someone visits a signed render link for the first time?
  - id: extractContent
    intent: Extract clean reader-mode content from a URL
    question: Can I pull clean text from a JavaScript-heavy page without the ads?
  - id: renderArtifact
    intent: Render a branded PDF and PNG from Markdown
    question: Can I turn a Markdown document into a branded PDF and PNG in one call?
  phrasing_ops: 7
  slug: rendex-dev-screenshot-api
- baseURL: https://api.rendex.dev
  baseurl_source: declared
  description: 'Website change monitoring — create watches, read run history, receive change webhooks. Rendex renders each check in real Chrome, runs a before/after visual (and/or text) diff, and alerts you by email '
  name: rendex-dev Watch API
  phrasing_intents:
  - id: createWatch
    intent: Start monitoring a URL for changes
    question: How do I get alerted when a webpage changes?
  - id: listWatches
    intent: List change watches
    question: Which pages am I monitoring for changes?
  - id: getWatch
    intent: Get a change watch
    question: What is the current status of one of my watches?
  - id: updateWatch
    intent: Pause, resume or re-point a watch
    question: Can I pause a watch without deleting it?
  - id: deleteWatch
    intent: Delete a change watch
    question: How do I stop monitoring a page and delete its history?
  - id: listWatchRuns
    intent: List a watch's run history
    question: What did a watch find in its last few runs?
  - id: runWatchNow
    intent: Run a watch check immediately
    question: Can I trigger a change check on a watch right now?
  - id: testWatch
    intent: Dry-run a watch config before scheduling
    question: How do I check a selector works on a live page before scheduling a watch?
  phrasing_ops: 8
  slug: rendex-dev-watch-api
artifact_total: 31
asyncapis:
- description: ''
  name: Rendex Dev Webhooks
  slug: rendex-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/rendex-dev/agentic-access/rendex-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rendex-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rendex-dev/rate-limits/rendex-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rendex-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rendex-dev/plans/rendex-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rendex-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rendex-dev/rules/rendex-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/rendex-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/rendex-dev/json-ld/rendex-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rendex-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/rendex-dev/vocabulary/rendex-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rendex-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rendex-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rendex-dev/asyncapi/rendex-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rendex-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rendex-dev/data-model/rendex-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rendex-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rendex-dev/authentication/rendex-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rendex-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/rendex-dev/lifecycle/rendex-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rendex-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rendex-dev/errors/rendex-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rendex-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rendex-dev/conformance/rendex-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rendex-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rendex-dev/llms/rendex-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rendex-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/rendex-dev/mcp/rendex-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rendex-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rendex-dev/mcp/rendex-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rendex-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rendex-dev/well-known/rendex-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rendex-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/rendex-dev/well-known/rendex-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rendex-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/rendex-dev/hosts/rendex-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rendex-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rendex-dev/vendors/rendex-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rendex-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/rendex-dev/packages/rendex-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/rendex-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/rendex-dev/packages/rendex-dev-packages.yml
  title: ''
  type: Packages
  url: packages/rendex-dev-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://rendex.dev/status
- group: auth
  title: ''
  type: Security
  url: https://rendex.dev/security
- group: start
  title: ''
  type: Login
  url: https://rendex.dev/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://rendex.dev/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.rendex.dev</span
- group: auth
  href: https://artifacts.apis.io/rendex-dev/security/rendex-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rendex-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rendex-dev/security/rendex-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rendex-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rendex.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://rendex.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rendex.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://rendex.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://rendex.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rendex.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rendex.dev/privacy
- group: company
  title: ''
  type: Blog
  url: https://rendex.dev/blog
- group: commercial
  href: https://artifacts.apis.io/rendex-dev/terms/rendex-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rendex-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rendex-dev/privacy/rendex-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rendex-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rendex-dev/eligibility/rendex-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rendex-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rendex-dev/ai-preferences/rendex-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rendex-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rendex-dev/data-license/rendex-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rendex-dev-data-license.yml
created: '2026-10-31'
description: Rendex provides a rendering API that converts HTML, URLs, or Markdown into images, PDFs, and OG graphics. It supports batch processing, geo‑targeted captures, signed webhooks, and integrates with automation platforms like n8n, Make, Zapier, and AI agents via MCP. Free tier offers 100 renders per month, with paid plans scaling to enterprise needs.
finops:
- has_sources: true
  method: derived
  name: rendex-dev Finops
  primary_unit: ''
  service_category: ''
  slug: rendex-dev-finops
  template: true
image: https://rendex.dev/opengraph-image?8389e348edd4f2d1
json_schemas:
- name: BatchStatusResponse
  property_count: 3
  slug: rendex-dev-batch-status-response
- name: CreateWatchRequest
  property_count: 10
  slug: rendex-dev-create-watch-request
- name: DeepHealthResponse
  property_count: 5
  slug: rendex-dev-deep-health-response
- name: HealthResponse
  property_count: 4
  slug: rendex-dev-health-response
- name: JobStatusResponse
  property_count: 3
  slug: rendex-dev-job-status-response
- name: ScreenshotJsonResponse
  property_count: 3
  slug: rendex-dev-screenshot-json-response
- name: ScreenshotRequest
  property_count: 43
  slug: rendex-dev-screenshot-request
- name: UpdateWatchRequest
  property_count: 10
  slug: rendex-dev-update-watch-request
- name: WatchRun
  property_count: 18
  slug: rendex-dev-watch-run
- name: Watch
  property_count: 22
  slug: rendex-dev-watch
jsonld:
- class_count: 19
  name: Rendex Dev Context
  property_count: 107
  slug: rendex-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rendex.dev requiring OAuth.
  name: rendex-dev MCP Server
  slug: rendex-dev-mcp-yml
modified: '2026-10-31'
name: rendex-dev
nav: Providers
network: true
overview: 'rendex-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Batch API, Health API, and 3 more. Tagged areas include Rendering, Screenshots, PDF, and Automation.


  The rendex-dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  rendex-dev''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, engineering blog, and 35 more developer resources.'
plans:
- name: rendex-dev Plans Pricing
  plan_count: 5
  slug: rendex-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: rendex-dev Rate Limits
  slug: rendex-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: rendex-dev API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 2
    warn: 1
  slug: rendex-dev-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.91
  coverage:
    artifact_dirs: 45
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 59.8
    discoverability: 76.7
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rendex-dev/rendex-dev-2026-11-03T142144.png
security:
- kind: authentication
  name: rendex-dev Authentication
  slug: rendex-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: rendex-dev Domain Security
  slug: rendex-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: rendex-dev Vulnerability Disclosure
  slug: rendex-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: rendex-account
  slug: rendex-dev-account
  url: https://artifacts.apis.io/rendex-dev/skills/rendex-dev-account.md
- name: rendex-extract
  slug: rendex-dev-extract
  url: https://artifacts.apis.io/rendex-dev/skills/rendex-dev-extract.md
- name: rendex-render-link
  slug: rendex-dev-render-link
  url: https://artifacts.apis.io/rendex-dev/skills/rendex-dev-render-link.md
- name: rendex-screenshot
  slug: rendex-dev-screenshot
  url: https://artifacts.apis.io/rendex-dev/skills/rendex-dev-screenshot.md
slug: rendex-dev
tags:
- Rendering
- Screenshots
- PDF
- Automation
website: https://rendex.dev/
---
