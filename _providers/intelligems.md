---
access_model:
  confidence: high
  label: Paid plans with a 14-day free trial; API included with the subscription
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.intelligems.io/pricing
  - plans/intelligems-plans-pricing.yml
  - authentication
  trial: true
  try_now: false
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Intelligems Agentic Access
  operation_count: 16
  slug: intelligems-agentic-access
  summary_line: 16 operations · 13 acting
api_count: 1
apis:
- description: Official hosted Model Context Protocol server exposing 46 tools over HTTP and SSE — experiment discovery and lifecycle, price-test prepare/commit, experiment and sitewide analytics, seasonal benchmark
  name: Intelligems MCP Server
  slug: intelligems-mcp-server
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: 'The following custom event types are supported by the Intelligems Custom Events API: - `clickEvent` — Fires when a visitor clicks an element matching one or more CSS selectors - `scrollDepth` — Fires '
  name: Intelligems Create Custom Event API
  phrasing_intents:
  - id: putV2510BetaCustomEvents
    intent: Create or replace custom events
    question: How do I define a custom event like a scroll depth trigger?
  phrasing_ops: 1
  slug: intelligems-create-custom-event-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: 'The following experience types are supported by the Intelligems Experiments API: - `content/advanced` — Advanced content test (custom CSS/JS injection) - `content/onsiteEdits` — Onsite edits (visual e'
  name: Intelligems Create Experience API
  phrasing_intents:
  - id: postV2510BetaExperiences
    intent: Create a v25 10 beta experience
    question: How do I create a new experience with the v25 10 beta API?
  phrasing_ops: 1
  slug: intelligems-create-experience-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: The Fetch Experience Data API from Intelligems — 3 operation(s) for fetch experience data.
  name: Intelligems Fetch Experience Data API
  phrasing_intents:
  - id: postV2510BetaAnalyticsExperienceByExperienceIdTimeseries
    intent: Get per-variant time series for an A/B test
    question: How has each variation of my A/B test performed over time?
  - id: getV2510BetaAnalyticsResourceByExperienceId
    intent: Get experience analytics (legacy GET)
    question: Is the legacy GET analytics endpoint still supported for my experience?
  - id: postV2510BetaAnalyticsResourceByExperienceId
    intent: Analyze an experience's metrics and audience
    question: How do I analyze an experience's variation-level metrics and audience breakdown?
  - id: getV2510BetaExperiencesByExperienceId
    intent: Get one experience with full details
    question: What are the full details of a single experience, including its integrations and shipping methods?
  phrasing_ops: 4
  slug: intelligems-fetch-experience-data-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: The Fetch Experience List API from Intelligems — 1 operation(s) for fetch experience list.
  name: Intelligems Fetch Experience List API
  phrasing_intents:
  - id: getV2510BetaExperiencesList
    intent: List experiences (v25-10-beta)
    question: Which A/B tests and personalizations are running on my store?
  phrasing_ops: 1
  slug: intelligems-fetch-experience-list-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: The Fetch Sitewide Analytics API from Intelligems — 4 operation(s) for fetch sitewide analytics.
  name: Intelligems Fetch Sitewide Analytics API
  phrasing_intents:
  - id: postV2510BetaAnalyticsSitewideConversionFunnel
    intent: Get the sitewide conversion funnel
    question: How do I see the conversion funnel as a Sankey graph?
  - id: postV2510BetaAnalyticsSitewideOrderDistribution
    intent: Get order value distribution and unit mix
    question: What is the distribution of order values and unit mix?
  - id: postV2510BetaAnalyticsSitewideSnapshot
    intent: Get a sitewide snapshot of KPIs
    question: What are the sitewide KPIs for a period?
  - id: postV2510BetaAnalyticsSitewideTimeseries
    intent: Get sitewide KPI time series
    question: Can I get a time series of sitewide KPIs?
  phrasing_ops: 4
  slug: intelligems-fetch-sitewide-analytics-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: The Get Experience Export API from Intelligems — 1 operation(s) for get experience export.
  name: Intelligems Get Experience Export API
  phrasing_intents:
  - id: postV2510BetaAnalyticsExperienceByExperienceIdExport
    intent: Export order or line-item data for an experience
    question: Can I export order-level data for an A/B test as a CSV?
  phrasing_ops: 1
  slug: intelligems-get-experience-export-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: The Get Holiday Benchmark Data API from Intelligems — 2 operation(s) for get holiday benchmark data.
  name: Intelligems Get Holiday Benchmark Data API
  phrasing_intents:
  - id: postV2510BetaAnalyticsEventSnapshot
    intent: Get a seasonal event benchmark snapshot
    question: How did my brand perform against the Holiday Index for Black Friday this year?
  - id: postV2510BetaAnalyticsEventTimeseries
    intent: Get seasonal event benchmark timeseries
    question: What does the Holiday Index trend look like day by day for a holiday event?
  phrasing_ops: 2
  slug: intelligems-get-holiday-benchmark-data-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: Lifecycle actions for managing experience state transitions (start, pause, end).
  name: Intelligems Perform Experience Action API
  phrasing_intents:
  - id: postV2510BetaExperiencesByExperienceIdActionsByAction
    intent: Perform a lifecycle action on an experience
    question: How do I start an experience so it begins serving to visitors?
  phrasing_ops: 1
  slug: intelligems-perform-experience-action-api
- baseURL: https://api.intelligems.io
  baseurl_source: declared
  description: Updates an existing experience. This is a full PUT replacement — the entire experience configuration is replaced with the provided data. All required fields must be included in every request. Any opti
  name: Intelligems Update Experience API
  phrasing_intents:
  - id: putV2510BetaExperiencesByExperienceId
    intent: Replace an experience by ID
    question: How do I overwrite an existing experience configuration by its ID?
  phrasing_ops: 1
  slug: intelligems-update-experience-api
artifact_total: 28
asyncapis:
- description: ''
  name: Intelligems Webhooks
  slug: intelligems-webhooks
collections:
- collection_type: open
  name: Intelligems External Analytics API
  slug: open-intelligems-analytics-api
- collection_type: open
  name: Intelligems External Custom Events API
  slug: open-intelligems-custom-events-api
- collection_type: open
  name: Intelligems External Experiences API
  slug: open-intelligems-experiences-api
- collection_type: open
  name: Intelligems External Holiday Benchmark API
  slug: open-intelligems-holiday-benchmark-api
common:
- group: other
  href: https://artifacts.apis.io/intelligems/capabilities/intelligems-capability-edges.yml
  title: Intelligems Business Capability Map
  type: CapabilityMap
  url: capabilities/intelligems-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/intelligems/overlays/intelligems-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/intelligems-external-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/intelligems/agentic-access/intelligems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intelligems-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/intelligems/security/intelligems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intelligems-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/intelligems/mcp/intelligems-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intelligems-mcp.yml
- group: build
  href: https://artifacts.apis.io/intelligems/packages/intelligems-packages.yml
  title: ''
  type: Packages
  url: packages/intelligems-packages.yml
- group: build
  href: https://artifacts.apis.io/intelligems/packages/intelligems-packages.yml
  title: ''
  type: SDKs
  url: packages/intelligems-packages.yml
- group: design
  href: https://artifacts.apis.io/intelligems/components/intelligems-components.yml
  title: ''
  type: Components
  url: components/intelligems-components.yml
- group: agent
  href: https://artifacts.apis.io/intelligems/llms/intelligems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intelligems-llms.txt
- group: agent
  href: https://artifacts.apis.io/intelligems/llms/intelligems-docs-llms.txt
  title: Documentation llms.txt
  type: LLMsTxt
  url: llms/intelligems-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/intelligems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/intelligems/mcp/intelligems-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/intelligems-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/intelligems/well-known/intelligems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intelligems-well-known.yml
- group: auth
  href: https://artifacts.apis.io/intelligems/scopes/intelligems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/intelligems-scopes.yml
- group: design
  href: https://artifacts.apis.io/intelligems/asyncapi/intelligems-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/intelligems-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/intelligems/changelog/intelligems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/intelligems-changelog.yml
- group: operate
  title: Product Updates
  type: ChangeLog
  url: https://www.intelligems.io/resources/product-updates
- group: commercial
  href: https://artifacts.apis.io/intelligems/plans/intelligems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intelligems-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/intelligems/sandbox/intelligems-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/intelligems-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/intelligems/rate-limits/intelligems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intelligems-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/intelligems/authentication/intelligems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intelligems-authentication.yml
- group: design
  href: https://artifacts.apis.io/intelligems/conventions/intelligems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intelligems-conventions.yml
- group: design
  href: https://artifacts.apis.io/intelligems/errors/intelligems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intelligems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intelligems/lifecycle/intelligems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intelligems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/intelligems/conformance/intelligems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intelligems-conformance.yml
- group: design
  href: https://artifacts.apis.io/intelligems/data-model/intelligems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intelligems-data-model.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.intelligems.io/getting-started/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intelligems.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.intelligems.io/developer-resources/external-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.intelligems.io/getting-started/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.intelligems.io/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.intelligems.io/company/get-in-touch
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intelligems.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://apps.shopify.com/intelligems
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intelligems.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intelligems.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://intelligems.io/
- group: commercial
  href: https://artifacts.apis.io/intelligems/terms/intelligems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intelligems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intelligems/privacy/intelligems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intelligems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intelligems/eligibility/intelligems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intelligems-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/intelligems/ai-preferences/intelligems-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/intelligems-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/intelligems/data-license/intelligems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intelligems-data-license.yml
created: '2026-07-17'
description: Intelligems is an AI-powered A/B testing, pricing optimization, and personalization platform for ecommerce stores, built primarily as a Shopify app. Merchants use it to test and personalize product and subscription pricing, discounts and offers, shipping strategies, content and landing pages, the checkout experience, and post-purchase offers, then measure the profit impact with built-in analytics. For developers, Intelligems publishes a REST External API (v25-10-beta) that manages experiences, defines custom events, and pulls experiment, sitewide and seasonal-benchmark analytics — with its own OpenAPI 3.1 published inside the reference — plus signed webhooks for the experience lifecycle, a client-side JavaScript API (window.igData), a headless React SDK (@intelligems/headless), and an official hosted MCP server with 46 OAuth-authenticated tools that connects experiments, Shopify store data, and analytics to Claude, ChatGPT, and Gemini.
finops:
- has_sources: true
  method: derived
  name: Intelligems Finops
  primary_unit: store
  service_category: ''
  slug: intelligems-finops
  template: false
image: https://intelligems.io/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at ai.intelligems.io over HTTP requiring OAuth; 46 tools listed.
  name: Intelligems MCP Server
  slug: intelligems
modified: '2026-08-13'
name: Intelligems
nav: Providers
network: true
overview: 'Intelligems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Create Custom Event API, Create Experience API, Fetch Experience Data API, and 7 more. Tagged areas include Company, A/B Testing, E-Commerce, Pricing, and Personalization.


  The Intelligems catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Intelligems'' developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: Intelligems Plans Pricing
  plan_count: 4
  slug: intelligems-plans-pricing
- name: Intelligems Price Estimates
  plan_count: 0
  slug: intelligems-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: Intelligems Rate Limits
  slug: intelligems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Intelligems API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: intelligems-rules
scopes:
- name: Intelligems Scopes
  scope_count: 1
  slug: intelligems-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.54
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 63.8
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/intelligems/intelligems-2026-07-25T222646.png
security:
- kind: authentication
  name: Intelligems Authentication
  slug: intelligems-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Intelligems Domain Security
  slug: intelligems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Define Intelligems custom events as test goals
  slug: intelligems-manage-custom-events
  url: https://artifacts.apis.io/intelligems/skills/intelligems-manage-custom-events.md
- name: Pull Intelligems store analytics
  slug: intelligems-pull-store-analytics
  url: https://artifacts.apis.io/intelligems/skills/intelligems-pull-store-analytics.md
- name: Run and analyze an Intelligems A/B test
  slug: intelligems-run-and-analyze-ab-test
  url: https://artifacts.apis.io/intelligems/skills/intelligems-run-and-analyze-ab-test.md
slug: intelligems
tags:
- Company
- A/B Testing
- E-Commerce
- Pricing
- Personalization
- Conversion Rate Optimization
- Shopify
- Analytics
- Experimentation
- MCP
- Webhook
- Profit Optimization
website: https://intelligems.io/
---
