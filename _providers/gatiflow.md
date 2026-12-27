---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: true
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.gatiflow.io
  baseurl_source: declared
  conformant_ops: 1
  description: The public operations of the GatiFlow Intelligence API — the Daily Insights payload (web-app session auth, not an API key; an API key receives 401 there) and the latest Saturday Deep Dive preview (tit
  name: GatiFlow Public API
  phrasing_intents:
  - id: weekly_report_api_v1_public_weekly_report_get
    intent: Get the Daily Insights report
    question: How do I read today's Daily Insights report that backs the Insights page?
  - id: get_latest_deep_dive_api_v1_public_deep_dive_get
    intent: Preview the latest Deep Dive article
    question: What is the topic of the most recent Gatiflow Deep Dive article?
  phrasing_ops: 2
  slug: gatiflow-public-api
- baseURL: https://api.gatiflow.io
  baseurl_source: declared
  description: The usage operation of the GatiFlow Intelligence API — recent calls made with the API key used on the request (limit up to 500), so a scheduled job can audit its own traffic without a second log.
  name: GatiFlow Usage API
  phrasing_intents:
  - id: get_my_usage_api_v1_usage_get
    intent: List recent calls made with my API key
    question: Which endpoints has my Gatiflow API key called recently, and with what status codes?
  phrasing_ops: 1
  slug: gatiflow-usage-api
- baseURL: https://api.gatiflow.io
  baseurl_source: declared
  description: The intelligence:alert webhook GatiFlow pushes to HTTPS endpoints registered by Pro and Business organizations — spike, emerging and new_hirer alerts matching the watchlist, signed with HMAC-SHA256 (X
  name: GatiFlow Webhooks API
  slug: gatiflow-webhooks-api
- baseURL: https://api.gatiflow.io
  baseurl_source: declared
  description: 'Topic signals and package momentum for AI agents, paid per call in USDC on Base over x402: no account, no API key. GET /api/v1/agent/signals returns topic signals and GET /api/v1/agent/package (an npm'
  name: GatiFlow Agent API
  phrasing_intents:
  - id: agent_signals_api_v1_agent_signals_get
    intent: Get market and hiring signals for a topic
    question: What hiring and market signals exist for a given topic?
  phrasing_ops: 1
  slug: gatiflow-agent-api
- description: First-party remote MCP server (Streamable HTTP, stateless) exposing read-only tools over the GatiFlow Intelligence API. initialize and tools/list answer without a key; the Deep Dive preview tool needs
  name: GatiFlow MCP Server
  slug: gatiflow-mcp-server
- baseURL: https://api.gatiflow.io
  baseurl_source: declared
  description: The intelligence report for the calling organization, its file export and the snapshots the plan retains. Every operation here takes an API key.
  name: GatiFlow Intelligence API
  phrasing_intents:
  - id: report_api_v1_intelligence_report_get
    intent: Generate a fresh intelligence report
    question: How do I generate a current intelligence report for my organization in Gatiflow?
  - id: export_report_api_v1_intelligence_report_export_get
    intent: Export the intelligence report as a file
    question: Can I download the intelligence report as a CSV or PDF file instead of JSON?
  - id: report_history_list_api_v1_intelligence_report_history_get
    intent: List retained report snapshots
    question: Which past report snapshots are still retained for my organization?
  - id: report_at_snapshot_api_v1_intelligence_report_at__snapshot_id__get
    intent: Retrieve an archived report snapshot
    question: Can I open the intelligence report exactly as it was collected on an earlier date?
  phrasing_ops: 4
  slug: gatiflow-intelligence-api
artifact_total: 26
asyncapis:
- description: ''
  name: Gatiflow Webhooks
  slug: gatiflow-webhooks
common:
- group: design
  href: https://artifacts.apis.io/gatiflow/rules/gatiflow-provider-rules.yaml
  title: Provider-published copy (first-party)
  type: SpectralRules
  url: rules/gatiflow-provider-rules.yaml
- group: design
  href: https://artifacts.apis.io/gatiflow/vocabulary/gatiflow-provider-vocabulary.json
  title: Provider-published copy (first-party)
  type: Vocabulary
  url: vocabulary/gatiflow-provider-vocabulary.json
- group: design
  href: https://artifacts.apis.io/gatiflow/conformance/gatiflow-provider-conformance.json
  title: Provider-published copy (first-party)
  type: Conformance
  url: conformance/gatiflow-provider-conformance.json
- group: other
  href: https://artifacts.apis.io/gatiflow/overlays/gatiflow-provider-overlay.json
  title: Provider-published copy (first-party)
  type: Overlay
  url: overlays/gatiflow-provider-overlay.json
- group: auth
  title: security.txt
  type: SecurityTxt
  url: https://gatiflow.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/gatiflow/well-known/gatiflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatiflow-security.txt
- group: auth
  title: Responsible disclosure
  type: Security
  url: https://gatiflow.io/aup#responsible-disclosure
- group: design
  href: https://artifacts.apis.io/gatiflow/conformance/gatiflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gatiflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/gatiflow/rules/gatiflow-rules.yml
  title: ''
  type: Spectral
  url: rules/gatiflow-rules.yml
- group: design
  href: https://artifacts.apis.io/gatiflow/json-ld/gatiflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gatiflow-context.jsonld
- group: other
  href: https://artifacts.apis.io/gatiflow/capabilities/gatiflow-capability-edges.yml
  title: GatiFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/gatiflow-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gatiflow/asyncapi/gatiflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gatiflow-webhooks.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://gatiflow.io/api-docs#versioning
- group: agent
  href: https://artifacts.apis.io/gatiflow/well-known/gatiflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gatiflow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gatiflow/security/gatiflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gatiflow-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/gatiflow/hosts/gatiflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gatiflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/gatiflow/vendors/gatiflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gatiflow-vendors.yml
- group: agent
  title: ''
  type: AgenticAccess
  url: https://gatiflow.io/agentic-access.json
- group: operate
  href: https://artifacts.apis.io/gatiflow/rate-limits/gatiflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gatiflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gatiflow/plans/gatiflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gatiflow-plans-pricing.yml
- group: design
  title: ''
  type: Spectral
  url: https://gatiflow.io/spectral.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://gatiflow.io/context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://gatiflow.io/vocabulary.json
- group: agent
  title: ''
  type: AgentSkill
  url: https://gatiflow.io/.well-known/agent-skills/gatiflow-intelligence/SKILL.md
- group: other
  title: ''
  type: Overlay
  url: https://gatiflow.io/overlays/api-key-client.json
- group: design
  href: https://artifacts.apis.io/gatiflow/data-model/gatiflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gatiflow-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gatiflow/changelog/gatiflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gatiflow-changelog.yml
- group: design
  href: https://artifacts.apis.io/gatiflow/conventions/gatiflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gatiflow-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gatiflow.io/compliance
- group: auth
  href: https://artifacts.apis.io/gatiflow/security/gatiflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gatiflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gatiflow/security/gatiflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatiflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gatiflow/authentication/gatiflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gatiflow-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/9fR5IzLq0q
- group: design
  href: https://artifacts.apis.io/gatiflow/lifecycle/gatiflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gatiflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gatiflow/errors/gatiflow-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gatiflow-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gatiflow/errors/gatiflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gatiflow-problem-types.yml
- group: design
  title: ''
  type: Conformance
  url: https://gatiflow.io/conformance.json
- group: agent
  href: https://artifacts.apis.io/gatiflow/llms/gatiflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gatiflow-llms.txt
- group: operate
  title: ''
  type: ChangeLog
  url: https://gatiflow.io/changelog
- group: company
  title: ''
  type: Website
  url: https://gatiflow.io
- group: start
  title: ''
  type: Login
  url: https://gatiflow.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gatiflow.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gatiflow.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://gatiflow.io/compliance
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gatiflow.io/opt-out
- group: start
  title: ''
  type: APIOnboarding
  url: https://gatiflow.io/.well-known/api-onboarding
- group: other
  title: ''
  type: APIsJSON
  url: https://gatiflow.io/apis.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gatiflow.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://gatiflow.io/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://gatiflow.io/#pricing
- group: auth
  title: ''
  type: Security
  url: https://gatiflow.io/aup
- group: operate
  title: ''
  type: Support
  url: mailto:support@gatiflow.io
- group: company
  title: ''
  type: Blog
  url: https://gatiflow.io/academy
- group: design
  title: ''
  type: Webhooks
  url: https://gatiflow.io/api-docs/webhooks
- group: operate
  title: ''
  type: Roadmap
  url: https://gatiflow.io/roadmap
- group: build
  title: ''
  type: PostmanCollection
  url: https://gatiflow.io/postman_collection.json
- group: other
  title: ''
  type: SBOM
  url: https://api.gatiflow.io/sbom.cdx.json
- group: operate
  title: ''
  type: SupportLifetime
  url: https://gatiflow.io/api-docs#versioning
- group: build
  title: ''
  type: CodeExamples
  url: https://gatiflow.io/api-docs/examples
- group: other
  title: ''
  type: APICatalog
  url: https://gatiflow.io/.well-known/api-catalog
- group: other
  title: ''
  type: ContentSignal
  url: https://gatiflow.io/robots.txt
- group: start
  title: ''
  type: Console
  url: https://api.gatiflow.io/docs
- group: commercial
  href: https://artifacts.apis.io/gatiflow/finops/gatiflow-finops.yml
  title: ''
  type: FinOps
  url: finops/gatiflow-finops.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://gatiflow.io/privacy#processors
- group: other
  title: ''
  type: DataResidency
  url: https://gatiflow.io/privacy#data-residency
- group: operate
  title: ''
  type: IncidentNotification
  url: https://gatiflow.io/privacy#incident-notification
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://gatiflow.io/privacy#global-privacy-control
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://gatiflow.io/compliance#training-data
- group: other
  title: ''
  type: ExitAssistance
  url: https://gatiflow.io/terms#effect-of-termination
- group: commercial
  href: https://artifacts.apis.io/gatiflow/terms/gatiflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gatiflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gatiflow/privacy/gatiflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gatiflow-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/gatiflow/deprecation/gatiflow-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/gatiflow-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/gatiflow/compliance/gatiflow-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gatiflow-compliance.yml
- group: other
  href: https://artifacts.apis.io/gatiflow/eligibility/gatiflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gatiflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gatiflow/ai-preferences/gatiflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gatiflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gatiflow/data-license/gatiflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gatiflow-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gatiflow.io/.well-known/agent-skills/index.json
created: '2026-09-21'
description: 'GatiFlow is a market, talent and hiring intelligence product that turns public developer activity into structured signals and serves them as a read-only JSON API. Public sources including GitHub, StackOverflow, HackerNews, Dev.to, arXiv, OpenReview, npm, PyPI, HuggingFace, Adzuna, Remotive, Greenhouse and Lever job postings and SEC EDGAR are polled on a six-hour cycle; a trend-category signal is published only once two independent sources confirm it or one source repeats it across two collection cycles, and confidence is computed from source authority, diversity and persistence rather than raw mention count. The GatiFlow API covers the current intelligence report, snapshot history, point-in-time snapshots, CSV/PDF export, the daily insights payload, the latest Deep Dive preview and per-key usage, authenticated with a gf_-prefixed key in the X-API-Key header and priced across Free, Starter ($49/mo), Pro ($149/mo) and Business ($499/mo) plans. A separate agent endpoint, GET https://api.gatiflow.io/api/v1/agent/signals,
  needs no account or key and is paid per call in USDC over the x402 protocol: the first request answers HTTP 402 with a PAYMENT-REQUIRED x402 v2 challenge (exact scheme, USDC on Base) on GatiFlow''s own API host. Every operation is a read-only GET. How a caller gets in is published as an API Onboarding Descriptor (AOD 0.1) at https://gatiflow.io/.well-known/api-onboarding, naming three doors: the open Deep Dive preview, the pay-per-call x402 agent endpoint and a console-issued API key.'
finops:
- has_sources: true
  method: authored
  name: GatiFlow Finops
  primary_unit: subscription
  service_category: Analytics
  slug: gatiflow-finops
  template: false
image: https://gatiflow.io/favicon.svg
json_schemas:
- name: AgentSignals
  property_count: 9
  slug: gatiflow-agent-signals
- name: DailyInsights
  property_count: 9
  slug: gatiflow-daily-insights
- name: DeepDivePreview
  property_count: 10
  slug: gatiflow-deep-dive-preview
- name: IntelligenceReport
  property_count: 11
  slug: gatiflow-intelligence-report
- name: ReportHistory
  property_count: 4
  slug: gatiflow-report-history
- name: UsageLog
  property_count: 3
  slug: gatiflow-usage-log
jsonld:
- class_count: 12
  name: Gatiflow Context
  property_count: 22
  slug: gatiflow-context
layout: provider
mcp_servers:
- description: Market, developer and hiring signals from public sources, as read-only tools.
  name: GatiFlow MCP Server
  slug: gatiflow
modified: '2026-12-11'
name: GatiFlow
nav: Providers
network: true
overview: 'GatiFlow publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Public API, Usage API, Webhooks API, and 3 more. Tagged areas include Market Intelligence, Developer Signals, Trends, Hiring, and Open Source.


  The GatiFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  GatiFlow''s developer surface includes changelog, authentication, getting-started guide, pricing, support, engineering blog, code examples, and 70 more developer resources.'
plans:
- name: GatiFlow Plans Pricing
  plan_count: 4
  slug: gatiflow-plans-pricing
- name: GatiFlow Price Estimates
  plan_count: 0
  slug: gatiflow-price-estimates
random_paper: 21
rate_limits:
- limit_count: 8
  name: GatiFlow Rate Limits
  slug: gatiflow-rate-limits
rules:
- authorship: provider
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: GatiFlow — provider rules
  rule_count: 29
  severity_counts:
    error: 18
    hint: 0
    info: 3
    warn: 8
  slug: gatiflow-provider-rules
- authorship: provider
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: GatiFlow API Rules
  rule_count: 29
  severity_counts:
    error: 18
    hint: 0
    info: 3
    warn: 8
  slug: gatiflow-rules
score:
  band: exemplar
  composite: 96.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.87
      facet: regulatory
      mean: 15.1
      score: 67.6
      weight: 0.15
    base: 88.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 96.82
  coverage:
    artifact_dirs: 49
    catalog_earned: 114.0
    catalog_earned_first_party: 47.0
    catalog_gap: 1.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 100.0
    contract_quality: 86.5
    developer_ergonomics: 73.7
    discoverability: 96.7
    operational_transparency: 90.5
  previous_composite: 96.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: unknown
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
    score: 67.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gatiflow/gatiflow-2026-10-11T104741.png
security:
- kind: authentication
  name: GatiFlow Authentication
  slug: gatiflow-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GatiFlow Domain Security
  slug: gatiflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GatiFlow Vulnerability Disclosure
  slug: gatiflow-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GatiFlow Trust Center
  slug: gatiflow-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: gatiflow-intelligence
  slug: gatiflow-intelligence
  url: https://artifacts.apis.io/gatiflow/skills/gatiflow-intelligence.md
slug: gatiflow
tags:
- Market Intelligence
- Developer Signals
- Trends
- Hiring
- Open Source
- Research
- B2B SaaS
- Artificial Intelligence
- x402
- Agentic Commerce
website: https://gatiflow.io
---
