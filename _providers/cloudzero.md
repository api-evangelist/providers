---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: CloudZero Agentic Access
  operation_count: 19
  slug: cloudzero-agentic-access
  summary_line: 19 operations · 13 acting
api_count: 1
apis:
- description: The Billing API exposes cost and dimension data for analysis. Endpoints under /v2/billing return cost rows over a date range with selectable dimensions (account, service, region, custom dimension) and
  name: CloudZero Billing API
  slug: billing
- description: The Insights API stores and surfaces actionable cost insights and recommendations. Endpoints under /v2/insights support listing, creating, updating, and deleting insight records, including assigned ow
  name: CloudZero Insights API
  slug: insights
- description: The Budgets API manages cost-and-usage budgets, alerts, thresholds, and actuals tracking. Endpoints under /v2/budgets list, create, update, and delete budgets and surface current consumption against l
  name: CloudZero Budgets API
  slug: budgets
- description: Allocation Telemetry sends, edits, and deletes allocation telemetry data for splitting cloud cost across custom allocation dimensions. Endpoints under /v1/telemetry/allocation/{stream_name} support su
  name: CloudZero Allocation Telemetry API
  slug: allocation-telemetry
- description: Unit Metric Telemetry ingests business metrics that drive unit-economics calculations (cost per customer, cost per transaction, cost per tenant). Endpoints under /v1/telemetry/{stream_name} support su
  name: CloudZero Unit Metric Telemetry API
  slug: unit-metric-telemetry
- description: AnyCost ingests cost data from any source using the AnyCost Stream Adaptor and Common Bill Format (CBF). Endpoints under /v2/connections/billing/anycost/{connection_id}/billing_drops accept uploads of
  name: CloudZero AnyCost API
  slug: anycost
- baseURL: https://api.cloudzero.com
  baseurl_source: declared
  description: Send, edit, and delete allocation telemetry data for splitting cloud cost data through custom allocation dimensions.
  name: CloudZero Allocation Telemetry API
  phrasing_intents:
  - id: postAllocationTelemetrySum
    intent: Sum allocation telemetry records into a stream
    question: How do I add allocation telemetry data to a stream by summing it with existing data?
  - id: postAllocationTelemetryReplace
    intent: Replace allocation telemetry records
    question: How do I send allocation telemetry records that overwrite the existing ones at each timestamp?
  - id: deleteAllocationTelemetry
    intent: Delete allocation telemetry records from a stream
    question: How do I remove allocation telemetry data from a stream?
  phrasing_ops: 3
  slug: cloudzero-allocation-telemetry-api
- baseURL: https://api.cloudzero.com
  baseurl_source: declared
  description: Ingest cost data from any source using the AnyCost Stream Adaptor and Common Bill Format (CBF).
  name: CloudZero AnyCost API
  phrasing_intents:
  - id: createAnyCostBillingDrop
    intent: Send AnyCost billing data to a stream
    question: How do I send cost data in Common Bill Format to an AnyCost Stream connection?
  phrasing_ops: 1
  slug: cloudzero-anycost-api
- baseURL: https://api.cloudzero.com
  baseurl_source: declared
  description: Retrieve cost and dimension data for billing analysis.
  name: CloudZero Billing API
  phrasing_intents:
  - id: getBillingCosts
    intent: Get cloud cost data for a date range
    question: How much did my cloud spend cost last month?
  - id: getBillingDimensions
    intent: List dimensions available for cost queries
    question: What dimensions can I group or filter cloud costs by?
  phrasing_ops: 2
  slug: cloudzero-billing-api
- baseURL: https://api.cloudzero.com
  baseurl_source: declared
  description: Create, read, update, and delete budgets for cost tracking.
  name: CloudZero Budgets API
  phrasing_intents:
  - id: getBudgets
    intent: List spend budgets
    question: Which budgets have I set up for tracking spend against views?
  - id: createBudget
    intent: Create a spend budget
    question: How do I set up a budget to track spend against a business view?
  - id: getOneBudget
    intent: Get a spend budget
    question: What amount and period does one specific budget have?
  - id: updateOneBudget
    intent: Update a spend budget
    question: Can I change the amount or period of an existing budget?
  - id: deleteOneBudget
    intent: Delete a spend budget
    question: How do I remove a budget I no longer track?
  phrasing_ops: 5
  slug: cloudzero-budgets-api
- baseURL: https://api.cloudzero.com
  baseurl_source: declared
  description: Create, read, update, and delete cost insights.
  name: CloudZero Insights API
  phrasing_intents:
  - id: getInsights
    intent: List cost anomaly insights
    question: Which cost anomalies and patterns am I tracking?
  - id: createInsight
    intent: Create a cost anomaly insight
    question: How do I start tracking a recurring cost spike?
  - id: getOneInsight
    intent: Get a cost anomaly insight
    question: What filters and groupings does one insight use?
  - id: updateOneInsight
    intent: Update a cost anomaly insight
    question: Can I change the filters on an existing insight?
  - id: deleteOneInsight
    intent: Delete a cost anomaly insight
    question: How do I stop tracking a cost anomaly?
  phrasing_ops: 5
  slug: cloudzero-insights-api
- baseURL: https://api.cloudzero.com
  baseurl_source: declared
  description: Send, edit, and delete unit metric telemetry data related to your system operations.
  name: CloudZero Unit Metric Telemetry API
  phrasing_intents:
  - id: postMetricTelemetry
    intent: Send unit metric telemetry records
    question: How do I send unit metric telemetry data for my operations?
  - id: deleteMetricTelemetry
    intent: Delete unit metric telemetry records
    question: How do I delete unit metric records from a stream?
  - id: deleteMetricTelemetryStream
    intent: Delete a unit metric telemetry stream
    question: How do I delete an entire unit metric telemetry stream?
  phrasing_ops: 3
  slug: cloudzero-unit-metric-telemetry-api
artifact_total: 50
collections:
- collection_type: postman
  name: CloudZero Allocation Telemetry API
  slug: postman-cloudzero-allocation-telemetry-api
- collection_type: postman
  name: CloudZero Allocation Telemetry AnyCost API
  slug: postman-cloudzero-anycost-api
- collection_type: postman
  name: CloudZero Allocation Telemetry Billing API
  slug: postman-cloudzero-billing-api
- collection_type: postman
  name: CloudZero Allocation Telemetry Budgets API
  slug: postman-cloudzero-budgets-api
- collection_type: postman
  name: CloudZero Allocation Telemetry Insights API
  slug: postman-cloudzero-insights-api
- collection_type: postman
  name: CloudZero Allocation Telemetry Unit Metric Telemetry API
  slug: postman-cloudzero-unit-metric-telemetry-api
- collection_type: open
  name: CloudZero Allocation Telemetry API
  slug: open-cloudzero-allocation-telemetry-api
- collection_type: open
  name: CloudZero Allocation Telemetry AnyCost API
  slug: open-cloudzero-anycost-api
- collection_type: open
  name: CloudZero API
  slug: open-cloudzero-api
- collection_type: open
  name: CloudZero Allocation Telemetry Billing API
  slug: open-cloudzero-billing-api
- collection_type: open
  name: CloudZero Allocation Telemetry Budgets API
  slug: open-cloudzero-budgets-api
- collection_type: open
  name: CloudZero Allocation Telemetry Insights API
  slug: open-cloudzero-insights-api
- collection_type: open
  name: CloudZero Allocation Telemetry Unit Metric Telemetry API
  slug: open-cloudzero-unit-metric-telemetry-api
common:
- group: commercial
  href: https://artifacts.apis.io/cloudzero/plans/cloudzero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudzero-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudzero/rate-limits/cloudzero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudzero-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudzero/finops/cloudzero-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudzero-finops.yml
- group: other
  href: https://artifacts.apis.io/cloudzero/capabilities/cloudzero-capability-edges.yml
  title: CloudZero Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudzero-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cloudzero/overview
- group: agent
  href: https://artifacts.apis.io/cloudzero/agentic-access/cloudzero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudzero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudzero/security/cloudzero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudzero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloudzero/security/cloudzero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudzero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudzero/authentication/cloudzero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudzero-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudzero
- group: company
  title: ''
  type: Website
  url: https://www.cloudzero.com/
- group: start
  title: ''
  type: Portal
  url: https://app.cloudzero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudzero.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudzero.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudzero.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Cloudzero
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudzero.com/terms-of-service/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.cloudzero.com/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://www.cloudzero.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.cloudzero.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.cloudzero.com/feed
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://docs.cloudzero.com/docs/ai-mcp-oauth-clients
- group: other
  href: https://artifacts.apis.io/cloudzero/privacy/cloudzero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudzero-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudzero/cloudzero-claude-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudzero/cloudzero-agent
created: '2026-01-02'
description: CloudZero is a cloud cost intelligence and FinOps platform that automates the collection, allocation, and analysis of infrastructure spend to uncover waste and improve unit economics. The CloudZero API V2 is REST-oriented, uses API key authentication, and exposes endpoints for querying billing costs and dimensions, managing insights and budgets, sending unit metric and allocation telemetry, and ingesting cost data from any source via the AnyCost framework.
finops:
- has_sources: true
  method: derived
  name: CloudZero Finops
  primary_unit: ''
  service_category: ''
  slug: cloudzero-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudzero.png
json_schemas:
- name: AllocationTelemetryRecord
  property_count: 4
  slug: cloudzero-allocationtelemetryrecord
- name: CloudZero Billing Drop
  property_count: 1
  slug: cloudzero-billing-drop
- name: BillingDrop
  property_count: 1
  slug: cloudzero-billingdrop
- name: Budget
  property_count: 8
  slug: cloudzero-budget
- name: CloudZero Budget
  property_count: 8
  slug: cloudzero-budget
- name: BudgetInput
  property_count: 5
  slug: cloudzero-budgetinput
- name: CloudZero Cost
  property_count: 2
  slug: cloudzero-cost
- name: Insight
  property_count: 7
  slug: cloudzero-insight
- name: CloudZero Insight
  property_count: 7
  slug: cloudzero-insight
- name: InsightInput
  property_count: 4
  slug: cloudzero-insightinput
- name: MetricTelemetryRecord
  property_count: 4
  slug: cloudzero-metrictelemetryrecord
- name: Pagination
  property_count: 3
  slug: cloudzero-pagination
- name: CloudZero Telemetry Record
  property_count: 5
  slug: cloudzero-telemetry-record
json_structures:
- name: CloudZero Structure
  property_count: 0
  slug: cloudzero-structure
jsonld:
- class_count: 2
  name: Cloudzero Context
  property_count: 11
  slug: cloudzero-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cloudzero.com over HTTP; 5 tools listed.
  name: CloudZero MCP Server
  slug: cloudzero
modified: '2026-09-06'
name: CloudZero
nav: Providers
network: true
overview: 'CloudZero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Allocation Telemetry API, AnyCost API, Billing API, and 9 more. Tagged areas include Budgets, Cloud Cost Management, Cost Allocation, Cost Optimization, and FinOps.


  The CloudZero catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CloudZero''s developer surface includes authentication, developer portal, documentation, pricing, GitHub presence, privacy policy, engineering blog, and 18 more developer resources.'
plans:
- name: CloudZero Plans Pricing
  plan_count: 1
  slug: cloudzero-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: CloudZero Rate Limits
  slug: cloudzero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CloudZero — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cloudzero-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: CloudZero API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 7
  slug: cloudzero-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.86
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.5
    catalog_earned_first_party: 8.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 74.3
    developer_ergonomics: 40.0
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudzero/cloudzero-2026-06-20T174620.png
security:
- kind: authentication
  name: CloudZero Authentication
  slug: cloudzero-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CloudZero Domain Security
  slug: cloudzero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CloudZero Trust Center
  slug: cloudzero-trust-center
  summary_line: SOC 2, GDPR
slug: cloudzero
tags:
- Budgets
- Cloud Cost Management
- Cost Allocation
- Cost Optimization
- FinOps
- Telemetry
- Unit Economics
website: https://www.cloudzero.com/
---
