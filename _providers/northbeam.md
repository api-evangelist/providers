---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 56.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: First-party remote Model Context Protocol server giving an agent read-only access to the caller's Northbeam dashboards — performance, attribution, spend and orders. Documented as a custom connector fo
  name: Northbeam MCP Server
  slug: mcp
- baseURL: https://api.northbeam.io/v2/orders
  baseurl_source: declared
  description: The Attribution Models API from Northbeam — 1 operation(s) for attribution models.
  name: Northbeam Attribution Models API
  phrasing_intents:
  - id: getAttributionModels
    intent: List available attribution models
    question: Which attribution models can I choose from when exporting data from Northbeam?
  phrasing_ops: 1
  slug: northbeam-attribution-models-api
- baseURL: https://api.northbeam.io/v2/orders
  baseurl_source: declared
  description: The Breakdowns API from Northbeam — 1 operation(s) for breakdowns.
  name: Northbeam Breakdowns API
  phrasing_intents:
  - id: getBreakdowns
    intent: List labels available for breakdowns
    question: What breakdown labels can I split my Northbeam data by?
  phrasing_ops: 1
  slug: northbeam-breakdowns-api
- baseURL: https://api.northbeam.io/v2/orders
  baseurl_source: declared
  description: The Data Export API from Northbeam — 2 operation(s) for data export.
  name: Northbeam Data Export API
  phrasing_intents:
  - id: postDataExport
    intent: Create a data export configuration
    question: How do I start a new data export from Northbeam?
  - id: getDataExportResultByExportId
    intent: Fetch the result of a data export
    question: Where do I get the output of a data export I already started?
  phrasing_ops: 2
  slug: northbeam-data-export-api
- baseURL: https://api.northbeam.io/v2/orders
  baseurl_source: declared
  description: The Metrics API from Northbeam — 1 operation(s) for metrics.
  name: Northbeam Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: List available metrics
    question: Which metrics can I pull out of Northbeam in an export?
  phrasing_ops: 1
  slug: northbeam-metrics-api
- baseURL: https://api.northbeam.io/v2/orders
  baseurl_source: declared
  description: The Orders API from Northbeam — 2 operation(s) for orders.
  name: Northbeam Orders API
  phrasing_intents:
  - id: postOrders
    intent: Upsert a batch of orders
    question: How do I send new orders from my shop into Northbeam?
  - id: patchOrders
    intent: Partially update fields on existing orders
    question: How do I change just a few fields on orders I already synced to Northbeam?
  - id: getOrders
    intent: List orders in a date range
    question: Which orders has Northbeam received between two dates?
  - id: addOrderAliases
    intent: Attach alternate IDs to existing orders
    question: Can I link an alternate order ID to an order that's already been synced?
  phrasing_ops: 4
  slug: northbeam-orders-api
- baseURL: https://api.northbeam.io/v2/orders
  baseurl_source: declared
  description: The Spend API from Northbeam — 1 operation(s) for spend.
  name: Northbeam Spend API
  phrasing_intents:
  - id: getSpend
    intent: List daily spend records
    question: What ad spend have I recorded for a given day?
  - id: postSpend
    intent: Upsert daily spend records
    question: How do I upload daily ad spend for a platform that isn't connected?
  - id: deleteSpend
    intent: Delete a daily spend record
    question: How do I remove a daily spend entry I uploaded by mistake?
  phrasing_ops: 3
  slug: northbeam-spend-api
- baseURL: https://api.northbeam.io/v2/orders
  baseurl_source: declared
  description: The Spend Hourly API from Northbeam — 1 operation(s) for spend hourly.
  name: Northbeam Spend Hourly API
  phrasing_intents:
  - id: getSpendHourly
    intent: List hourly spend records
    question: What hourly ad spend have I recorded within a time window?
  - id: postSpendHourly
    intent: Upsert hourly spend records
    question: How do I upload ad spend broken down by hour?
  - id: deleteSpendHourly
    intent: Delete an hourly spend record
    question: How do I remove an hourly spend entry that was wrong?
  phrasing_ops: 3
  slug: northbeam-spend-hourly-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/northbeam/capabilities/northbeam-capability-edges.yml
  title: Northbeam Business Capability Map
  type: CapabilityMap
  url: capabilities/northbeam-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/northbeam/overlays/northbeam-orders-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/northbeam-orders-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/northbeam/overlays/northbeam-orders-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/northbeam-orders-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/northbeam/skills/northbeam-sync-orders.md
  title: ''
  type: AgentSkill
  url: skills/northbeam-sync-orders.md
- group: other
  href: https://artifacts.apis.io/northbeam/overlays/northbeam-spend-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/northbeam-spend-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/northbeam/skills/northbeam-sync-ad-spend.md
  title: ''
  type: AgentSkill
  url: skills/northbeam-sync-ad-spend.md
- group: other
  href: https://artifacts.apis.io/northbeam/overlays/northbeam-data-export-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/northbeam-data-export-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/northbeam/skills/northbeam-export-attribution-data.md
  title: ''
  type: AgentSkill
  url: skills/northbeam-export-attribution-data.md
- group: company
  title: ''
  type: Website
  url: https://www.northbeam.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.northbeam.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.northbeam.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.northbeam.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.northbeam.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.northbeam.io/submit-a-support-ticket
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.northbeam.io/docs/frequently-asked-questions
- group: company
  title: ''
  type: Blog
  url: https://www.northbeam.io/blog
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/north-beam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/northbeam
- group: other
  title: ''
  type: X
  url: https://x.com/northbeam
- group: commercial
  title: ''
  type: Pricing
  url: https://www.northbeam.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.northbeam.io/demo
- group: start
  title: ''
  type: Login
  url: https://dashboard.northbeam.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.northbeam.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northbeam.io/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.northbeam.io/data-security
- group: auth
  href: https://artifacts.apis.io/northbeam/security/northbeam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/northbeam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/northbeam/security/northbeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northbeam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/northbeam/authentication/northbeam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/northbeam-authentication.yml
- group: design
  href: https://artifacts.apis.io/northbeam/conventions/northbeam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/northbeam-conventions.yml
- group: design
  href: https://artifacts.apis.io/northbeam/conventions/northbeam-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/northbeam-conventions.yml
- group: design
  href: https://artifacts.apis.io/northbeam/conformance/northbeam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/northbeam-conformance.yml
- group: design
  href: https://artifacts.apis.io/northbeam/errors/northbeam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/northbeam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/northbeam/lifecycle/northbeam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/northbeam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/northbeam/data-model/northbeam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/northbeam-data-model.yml
- group: start
  href: https://artifacts.apis.io/northbeam/sandbox/northbeam-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/northbeam-sandbox.yml
- group: design
  href: https://artifacts.apis.io/northbeam/components/northbeam-components.yml
  title: ''
  type: Components
  url: components/northbeam-components.yml
- group: build
  href: https://artifacts.apis.io/northbeam/packages/northbeam-packages.yml
  title: ''
  type: Packages
  url: packages/northbeam-packages.yml
- group: agent
  href: https://artifacts.apis.io/northbeam/well-known/northbeam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northbeam-well-known.yml
- group: agent
  href: https://artifacts.apis.io/northbeam/llms/northbeam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northbeam-llms.txt
- group: agent
  href: https://artifacts.apis.io/northbeam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/northbeam/mcp/northbeam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/northbeam-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/northbeam/plans/northbeam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/northbeam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/northbeam/rate-limits/northbeam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/northbeam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/northbeam/finops/northbeam-finops.yml
  title: ''
  type: FinOps
  url: finops/northbeam-finops.yml
- group: design
  href: https://artifacts.apis.io/northbeam/vocabulary/northbeam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/northbeam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/northbeam/json-ld/northbeam-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/northbeam-context.jsonld
- group: company
  href: https://artifacts.apis.io/northbeam/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: commercial
  href: https://artifacts.apis.io/northbeam/terms/northbeam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/northbeam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/northbeam/privacy/northbeam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/northbeam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/northbeam/compliance/northbeam-compliance.yml
  title: ''
  type: Attestations
  url: compliance/northbeam-compliance.yml
- group: other
  href: https://artifacts.apis.io/northbeam/eligibility/northbeam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/northbeam-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/northbeam/data-license/northbeam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/northbeam-data-license.yml
created: '2026-06-13'
description: 'Northbeam is a multi-touch marketing attribution platform for e-commerce brands. It joins first-party click and view data collected by its own browser pixel to order-level revenue and to ad spend across every channel, then reports channel, campaign, adset and ad level ROAS, CAC, AOV and creative performance under a choice of attribution models and windows. The developer surface is three REST APIs published as OpenAPI: an Orders API for pushing purchase data in as the revenue ground truth, a Spend API for uploading cost from channels Northbeam does not integrate with natively, and an asynchronous Data Export API for pulling attribution metrics back out to Northbeam documents, GCS or S3. Northbeam also runs a first-party remote MCP server at mcp.northbeam.io, OAuth-secured and read-only, which it documents as a custom connector for Claude and ChatGPT.'
finops:
- has_sources: true
  method: derived
  name: Northbeam Finops
  primary_unit: subscription
  service_category: ''
  slug: northbeam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/northbeam.png
jsonld:
- class_count: 11
  name: Northbeam Context
  property_count: 38
  slug: northbeam-context
layout: provider
mcp_servers:
- description: Northbeam ships a first-party remote MCP server that gives an agent read-only access to the caller's Northbeam dashboards — performance, attribution, spend and orders. Northbeam documents it as a cust
  name: Northbeam MCP
  slug: northbeam
modified: '2026-08-13'
name: Northbeam
nav: Providers
network: true
overview: 'Northbeam publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Attribution Models API, Breakdowns API, Data Export API, and 5 more. Tagged areas include Marketing Attribution, Multi-Touch Attribution, E-Commerce, ROAS, and Media Mix Modeling.


  The Northbeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Northbeam''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 45 more developer resources.'
plans:
- name: Northbeam Plans Pricing
  plan_count: 4
  slug: northbeam-plans-pricing
- name: Northbeam Price Estimates
  plan_count: 0
  slug: northbeam-price-estimates
random_paper: 0
rate_limits:
- limit_count: 8
  name: Northbeam Rate Limits
  slug: northbeam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Northbeam API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 7
    warn: 4
  slug: northbeam-rules
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.02
  coverage:
    artifact_dirs: 40
    catalog_earned: 87.0
    catalog_earned_first_party: 24.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 45.5
    contract_quality: 61.8
    developer_ergonomics: 64.5
    discoverability: 80.0
    operational_transparency: 33.3
  previous_composite: 70.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/northbeam/northbeam-2026-06-20T190413.png
security:
- kind: authentication
  name: Northbeam Authentication
  slug: northbeam-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Northbeam Domain Security
  slug: northbeam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Northbeam Trust Center
  slug: northbeam-trust-center
  summary_line: SOC 2 Type 2
skill_count: 3
skills:
- name: northbeam-export-attribution-data
  slug: northbeam-export-attribution-data
  url: https://artifacts.apis.io/northbeam/skills/northbeam-export-attribution-data.md
- name: northbeam-sync-ad-spend
  slug: northbeam-sync-ad-spend
  url: https://artifacts.apis.io/northbeam/skills/northbeam-sync-ad-spend.md
- name: northbeam-sync-orders
  slug: northbeam-sync-orders
  url: https://artifacts.apis.io/northbeam/skills/northbeam-sync-orders.md
slug: northbeam
tags:
- Marketing Attribution
- Multi-Touch Attribution
- E-Commerce
- ROAS
- Media Mix Modeling
- Creative Analytics
- Performance Marketing
- Advertising
- Marketing Analytics
- Agents
- Attribution
website: https://www.northbeam.io
---
