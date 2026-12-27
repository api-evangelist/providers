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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: SnapRender Agentic Access
  operation_count: 23
  slug: snap-render-com-agentic-access
  summary_line: 23 operations · 11 acting
api_count: 3
apis:
- baseURL: https://app.snap-render.com
  baseurl_source: declared
  description: The Extract API from snap-render-com — 1 operation(s) for extract.
  name: snap-render-com Extract API
  phrasing_intents:
  - id: extractContentGet
    intent: Extract structured content from a page (GET)
    question: How do I pull readable text out of a web page with a GET request?
  - id: extractContentPost
    intent: Extract structured content from a page (POST)
    question: Can I send a JSON body to extract structured content from a page?
  phrasing_ops: 2
  slug: snap-render-com-extract-api
- baseURL: https://app.snap-render.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from snap-render-com — 1 operation(s) for health.
  name: snap-render-com Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check API health
    question: Is the screenshot API up and running?
  phrasing_ops: 1
  slug: snap-render-com-health-api
- baseURL: https://app.snap-render.com
  baseurl_source: declared
  description: The Schedules API from snap-render-com — 4 operation(s) for schedules.
  name: snap-render-com Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Schedule regular screenshots of a page
    question: How do I capture a page's screenshot every hour or day?
  - id: listSchedules
    intent: List scheduled screenshot captures
    question: Which pages am I capturing screenshots of on a schedule?
  - id: getSchedule
    intent: Get a scheduled capture
    question: What interval and format does one of my schedules use?
  - id: updateSchedule
    intent: Rename, pause or resume a schedule
    question: How do I pause a schedule temporarily?
  - id: deleteSchedule
    intent: Delete a scheduled capture
    question: How do I stop a schedule and remove its captures?
  - id: runScheduleNow
    intent: Capture a page right now
    question: Can I make a scheduled capture run immediately?
  - id: listScheduleCaptures
    intent: List a schedule's capture history
    question: What screenshots has a schedule taken over time?
  phrasing_ops: 7
  slug: snap-render-com-schedules-api
- baseURL: https://app.snap-render.com
  baseurl_source: declared
  description: The Usage API from snap-render-com — 2 operation(s) for usage.
  name: snap-render-com Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get current month screenshot usage
    question: How many screenshots have I used this billing period?
  - id: getDailyUsage
    intent: Get daily screenshot usage
    question: How many screenshots did I take each day this month?
  phrasing_ops: 2
  slug: snap-render-com-usage-api
- baseURL: https://app.snap-render.com
  baseurl_source: declared
  description: The Webhooks API from snap-render-com — 3 operation(s) for webhooks.
  name: snap-render-com Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook for screenshot events
    question: How do I get notified when a screenshot is taken?
  - id: listWebhooks
    intent: List my screenshot webhooks
    question: Which webhook URLs am I receiving screenshot events on?
  - id: deleteWebhook
    intent: Remove a screenshot webhook
    question: How do I stop receiving screenshot events at a URL?
  - id: testWebhook
    intent: Send a test payload to a webhook
    question: Can I check that my webhook URL is receiving screenshot events?
  phrasing_ops: 4
  slug: snap-render-com-webhooks-api
- baseURL: https://app.snap-render.com
  baseurl_source: declared
  description: The Screenshot API from SnapRender — 6 operation(s) for screenshot.
  name: SnapRender Screenshot API
  phrasing_intents:
  - id: takeScreenshotPost
    intent: Take a screenshot from HTML or Markdown
    question: Can I render raw HTML or Markdown as a screenshot instead of a URL?
  - id: takeScreenshot
    intent: Take a screenshot of a website
    question: How do I capture a screenshot of a website and get it back as a base64 data URI?
  - id: getScreenshotInfo
    intent: Check whether a screenshot is cached
    question: Has a screenshot of this URL been captured recently?
  - id: signScreenshotUrl
    intent: Generate a signed URL for a screenshot
    question: How do I share a screenshot of a URL without giving out my API key?
  - id: renderSignedUrl
    intent: Render a screenshot from a signed URL
    question: What happens if I visit a signed screenshot URL after it expired?
  - id: createBatchJob
    intent: Capture screenshots for many URLs in one job
    question: Can I capture screenshots of up to 50 URLs in a single batch?
  - id: getBatchJobStatus
    intent: Get the status of a batch screenshot job
    question: How far along is my batch screenshot job?
  phrasing_ops: 7
  slug: snap-render-com-screenshot-api
artifact_total: 25
asyncapis:
- description: ''
  name: Snap Render Com Webhooks
  slug: snap-render-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/snap-render-com/finops/snap-render-com-finops.yml
  title: ''
  type: FinOps
  url: finops/snap-render-com-finops.yml
- group: other
  href: https://artifacts.apis.io/snap-render-com/overlays/snap-render-com-extract-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/snap-render-com-extract-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/snap-render-com/integrations/snap-render-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/snap-render-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/snap-render-com/capabilities/snap-render-com-capability-edges.yml
  title: SnapRender Business Capability Map
  type: CapabilityMap
  url: capabilities/snap-render-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/snap-render-com/security/snap-render-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/snap-render-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snap-render-com/well-known/snap-render-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snap-render-com-security.txt
- group: auth
  href: https://artifacts.apis.io/snap-render-com/well-known/snap-render-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snap-render-com-app-security.txt
- group: operate
  title: ''
  type: Support
  url: https://snap-render.com/support
- group: auth
  href: https://artifacts.apis.io/snap-render-com/security/snap-render-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snap-render-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/snap-render-com/mcp/snap-render-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snap-render-com-mcp.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://snap-render.com/pricing
- group: agent
  href: https://artifacts.apis.io/snap-render-com/agentic-access/snap-render-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snap-render-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/snap-render-com/plans/snap-render-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snap-render-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snap-render-com/rules/snap-render-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snap-render-com-rules.yml
- group: design
  href: https://artifacts.apis.io/snap-render-com/json-ld/snap-render-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snap-render-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/snap-render-com/vocabulary/snap-render-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snap-render-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snap-render-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/snap-render-com/asyncapi/snap-render-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/snap-render-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/snap-render-com/data-model/snap-render-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snap-render-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/snap-render-com/authentication/snap-render-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snap-render-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/snap-render-com/errors/snap-render-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snap-render-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snap-render-com/conformance/snap-render-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snap-render-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snap-render-com/llms/snap-render-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snap-render-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/snap-render-com/well-known/snap-render-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snap-render-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snap-render-com/hosts/snap-render-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snap-render-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snap-render-com/vendors/snap-render-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snap-render-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/snap-render-com/packages/snap-render-com-packages.yml
  title: ''
  type: Packages
  url: packages/snap-render-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snap-render.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://snap-render.com/status
- group: build
  title: ''
  type: SDKs
  url: https://snap-render.com/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snap-render.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.snap-render.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://snap-render.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://snap-render.com/blog
- group: auth
  href: https://artifacts.apis.io/snap-render-com/security/snap-render-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snap-render-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snap-render.com/
- group: docs
  title: ''
  type: Documentation
  url: https://snap-render.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://snap-render.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://snap-render.com/docs/
- group: commercial
  href: https://artifacts.apis.io/snap-render-com/terms/snap-render-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snap-render-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snap-render-com/privacy/snap-render-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snap-render-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snap-render-com/eligibility/snap-render-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snap-render-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/snap-render-com/ai-preferences/snap-render-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/snap-render-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/snap-render-com/data-license/snap-render-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snap-render-com-data-license.yml
- group: other
  title: ''
  type: APICatalog
  url: https://app.snap-render.com/.well-known/api-catalog
- group: docs
  title: ''
  type: X-OpenAPICanonical
  url: https://app.snap-render.com/openapi.json
- group: agent
  title: ''
  type: X-MCPServerCard
  url: https://app.snap-render.com/.well-known/mcp/server-card.json
- group: auth
  title: ''
  type: X-OAuthProtectedResource
  url: https://app.snap-render.com/.well-known/oauth-protected-resource/mcp
- group: other
  title: ''
  type: X-HealthCheck
  url: https://app.snap-render.com/health
- group: agent
  title: ''
  type: LLMsTxt
  url: https://snap-render.com/llms.txt
created: '2026-10-31'
description: SnapRender is a production‑grade screenshot and rendering API that lets developers and AI products capture any website as PNG, JPEG, WebP, or PDF using a real Chrome instance. It handles cookie walls, device emulation, and page change monitoring, offering 200 free captures per month. The service targets development teams, agencies, and AI applications, providing reliable website rendering for integration into apps, analytics, and automated workflows.
finops:
- has_sources: true
  method: derived
  name: SnapRender Finops
  primary_unit: subscription
  service_category: ''
  slug: snap-render-com-finops
  template: false
image: https://snap-render.com/og-image.png
json_schemas:
- name: BatchJobResponse
  property_count: 9
  slug: snap-render-com-batch-job-response
- name: ExtractResult
  property_count: 5
  slug: snap-render-com-extract-result
- name: ScheduleCapture
  property_count: 13
  slug: snap-render-com-schedule-capture
- name: Schedule
  property_count: 15
  slug: snap-render-com-schedule
- name: Usage
  property_count: 3
  slug: snap-render-com-usage
- name: WebhookResponse
  property_count: 6
  slug: snap-render-com-webhook-response
jsonld:
- class_count: 7
  name: Snap Render Com Context
  property_count: 43
  slug: snap-render-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.snap-render.com requiring OAuth.
  name: SnapRender MCP Server
  slug: snap-render-com-mcp-yml
modified: '2026-12-06'
name: SnapRender
nav: Providers
network: true
overview: 'SnapRender publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including snap-render-com Extract API, snap-render-com Health API, snap-render-com Schedules API, and 3 more. Tagged areas include Company, Screenshots, Rendering, Automation, and Cloud.


  The SnapRender catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SnapRender''s developer surface includes support, pricing, authentication, changelog, engineering blog, documentation, API reference, and 43 more developer resources.'
plans:
- name: SnapRender Plans Pricing
  plan_count: 5
  slug: snap-render-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: SnapRender Rate Limits
  slug: snap-render-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SnapRender API Rules
  rule_count: 64
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 8
  slug: snap-render-com-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.85
  coverage:
    artifact_dirs: 40
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 80.1
    developer_ergonomics: 55.2
    discoverability: 90.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snap-render-com/snap-render-com-2026-11-03T143405.png
security:
- kind: authentication
  name: SnapRender Authentication
  slug: snap-render-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SnapRender Domain Security
  slug: snap-render-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SnapRender Vulnerability Disclosure
  slug: snap-render-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: snap-render-com-capture-screenshot
  slug: snap-render-com-capture-screenshot
  url: https://artifacts.apis.io/snap-render-com/skills/snap-render-com-capture-screenshot.md
- name: screenshot
  slug: snap-render-com-screenshot
  url: https://artifacts.apis.io/snap-render-com/skills/snap-render-com-screenshot.md
slug: snap-render-com
tags:
- Company
- Screenshots
- Rendering
- Automation
- Cloud
website: https://snap-render.com/
---
