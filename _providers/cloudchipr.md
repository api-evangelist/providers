---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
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
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, fully remote Model Context Protocol server at https://mcp.cloudchipr.com/mcp exposing 25 read-only tools across five categories - cloud accounts and organizations, Billing Explorer, savings op
  name: CloudChipr MCP Server
  slug: cloudchipr-mcp-server
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about accounts
  name: CloudChipr Accounts API
  phrasing_intents:
  - id: get-accounts-accountId
    intent: Get an account by ID
    question: How do I look up one account by its ID?
  - id: get-accounts
    intent: List accounts
    question: Which accounts are connected to my CloudChipr Enterprise tenant?
  phrasing_ops: 2
  slug: cloudchipr-accounts-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about budgets
  name: CloudChipr Budgets API
  phrasing_intents:
  - id: listBudgets
    intent: List budgets
    question: What budgets exist for my organisation?
  - id: getBudget
    intent: Get a budget
    question: What amount and scope does one budget have?
  - id: getBudgetHistory
    intent: Get a budget's history
    question: How did a budget's amount change over time?
  phrasing_ops: 3
  slug: cloudchipr-budgets-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about categories
  name: CloudChipr Categories API
  phrasing_intents:
  - id: listDimensions
    intent: List cost dimensions and categories
    question: Which cost dimensions and categories does my organisation have?
  - id: updateCategoryStructure
    intent: Update the organisation's category structure
    question: How do I change how costs are attributed to teams?
  phrasing_ops: 2
  slug: cloudchipr-categories-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about custom data sources
  name: CloudChipr Custom Data API
  phrasing_intents:
  - id: createDataSource
    intent: Create a custom data source
    question: How do I add a custom data source for my own data?
  - id: listTelemetries
    intent: List telemetry data sources
    question: Which telemetry sources are available?
  - id: listCustomSources
    intent: List custom data sources
    question: What custom sources have I created?
  - id: ingestCustomData
    intent: Ingest custom data into a destination
    question: How do I load my own JSON data into a telemetry source?
  phrasing_ops: 4
  slug: cloudchipr-custom-data-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about dashboards
  name: CloudChipr Dashboards API
  phrasing_intents:
  - id: get-dashboard-dashboardId
    intent: Get a dashboard
    question: How do I fetch one dashboard by its ID?
  phrasing_ops: 1
  slug: cloudchipr-dashboards-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about filters
  name: CloudChipr Filters API
  phrasing_intents:
  - id: get-filters
    intent: Get filters for a cloud provider
    question: What filters are available for a given cloud provider?
  phrasing_ops: 1
  slug: cloudchipr-filters-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: The Regions API from CloudChipr — 1 operation(s) for regions.
  name: CloudChipr Regions API
  phrasing_intents:
  - id: get-regions
    intent: List regions available for a cloud provider
    question: Which regions can I deploy into for AWS or Azure?
  phrasing_ops: 1
  slug: cloudchipr-regions-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about Resource Explorer
  name: CloudChipr Resource Explorer API
  phrasing_intents:
  - id: billingDataByOrganisation
    intent: Run a billing explorer aggregation
    question: How do I get a cost trend for one cloud account?
  - id: get-resource-explorer-possible-groupings
    intent: List resource explorer groupings
    question: What can I group resources by in the resource explorer?
  - id: get-billing-explorer-report-billing-data
    intent: Get saved billing explorer report data
    question: How do I pull the cost data from a saved billing explorer report?
  - id: get-resource-explorer-possible-filters
    intent: List resource explorer filter types
    question: Which filter types are available in the resource explorer?
  - id: get-resource-explorer-filter-values
    intent: Get values for a resource explorer filter
    question: What values can I pick for a resource filter like tag key?
  - id: validate-billing-explorer
    intent: Validate a billing explorer request
    question: Can I check a billing explorer request body for errors without running it?
  phrasing_ops: 6
  slug: cloudchipr-resource-explorer-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Endpoints for resources
  name: CloudChipr Resources API
  phrasing_intents:
  - id: lookupResource
    intent: Look up a live cloud resource by ID
    question: How do I get the full details of a live EC2 instance or RDS instance by its ID?
  - id: get-resources
    intent: List resources in an account
    question: How do I list all resources in one of my connected cloud accounts?
  phrasing_ops: 2
  slug: cloudchipr-resources-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about savings opportunities
  name: CloudChipr Savings Opportunities API
  phrasing_intents:
  - id: filterSavingsOpportunities
    intent: Find cloud cost savings opportunities
    question: Which underutilised resources could save my cloud spend?
  phrasing_ops: 1
  slug: cloudchipr-savings-opportunities-api
- baseURL: https://api.cloudchipr.com
  baseurl_source: declared
  description: Everything about widgets
  name: CloudChipr Widgets API
  phrasing_intents:
  - id: get-users-me-organisations-current-widgets-largest-cost-changes
    intent: Get the largest cost changes widget
    question: Which resources had the biggest cost changes over a period?
  - id: get-widgets-cost-and-usage-summary
    intent: Get a cost and usage summary widget
    question: What does the cost and usage summary widget show?
  - id: get-users-me-organisations-current-widgets-cost-breakdown
    intent: Get a cost breakdown widget
    question: How is a widget's cost broken down by category?
  phrasing_ops: 3
  slug: cloudchipr-widgets-api
artifact_total: 27
asyncapis:
- description: ''
  name: Cloudchipr Webhooks
  slug: cloudchipr-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cloudchipr/capabilities/cloudchipr-capability-edges.yml
  title: CloudChipr Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudchipr-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/cloudchipr/security/cloudchipr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudchipr-trust-center.yml
- group: docs
  title: ''
  type: APIReference
  url: https://cloudchipr.github.io/api-service/
- group: agent
  href: https://artifacts.apis.io/cloudchipr/mcp/cloudchipr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudchipr-mcp.yml
- group: build
  href: https://artifacts.apis.io/cloudchipr/mcp/cloudchipr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudchipr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudchipr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/cloudchipr/authentication/cloudchipr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudchipr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudchipr/scopes/cloudchipr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudchipr-scopes.yml
- group: design
  href: https://artifacts.apis.io/cloudchipr/conventions/cloudchipr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudchipr-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudchipr/conventions/cloudchipr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudchipr-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudchipr/errors/cloudchipr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudchipr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudchipr/data-model/cloudchipr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudchipr-data-model.yml
- group: other
  href: https://artifacts.apis.io/cloudchipr/overlays/cloudchipr-enterprise-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudchipr-enterprise-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/cloudchipr/conformance/cloudchipr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudchipr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cloudchipr/conformance/cloudchipr-conformance.yml
  title: ''
  type: Compliance
  url: conformance/cloudchipr-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloudchipr/lifecycle/cloudchipr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudchipr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cloudchipr/changelog/cloudchipr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudchipr-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudchipr/asyncapi/cloudchipr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudchipr-webhooks.yml
- group: build
  href: https://artifacts.apis.io/cloudchipr/packages/cloudchipr-packages.yml
  title: ''
  type: Packages
  url: packages/cloudchipr-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudchipr/packages/cloudchipr-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudchipr-packages.yml
- group: agent
  href: https://artifacts.apis.io/cloudchipr/well-known/cloudchipr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudchipr-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/cloudchipr/plans/cloudchipr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudchipr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudchipr/rate-limits/cloudchipr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudchipr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudchipr/finops/cloudchipr-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudchipr-finops.yml
- group: agent
  href: https://artifacts.apis.io/cloudchipr/llms/cloudchipr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudchipr-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cloudchipr.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudchipr.com/docs/welcome
- group: operate
  title: ''
  type: Support
  url: https://cloudchipr.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudchipr.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudchipr.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.cloudchipr.com/registration
- group: start
  title: ''
  type: Login
  url: https://app.cloudchipr.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudchipr
- group: other
  title: ''
  type: X
  url: https://x.com/cloudchipr
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cloudchipr
- group: other
  title: ''
  type: X-AWSMarketplace
  url: https://aws.amazon.com/marketplace/pp/prodview-enwub346vrmva
- group: auth
  href: https://artifacts.apis.io/cloudchipr/security/cloudchipr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudchipr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cloudchipr/security/cloudchipr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudchipr-trust-center.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudchipr
- group: company
  title: ''
  type: Website
  url: https://cloudchipr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudchipr.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudchipr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://cloudchipr.com/blog
- group: commercial
  title: ''
  type: FinOpsMember
  url: https://www.finops.org/members/cloudchipr/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.cloudchipr.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloudchipr/terms/cloudchipr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudchipr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudchipr/privacy/cloudchipr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudchipr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudchipr/compliance/cloudchipr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cloudchipr-compliance.yml
- group: other
  href: https://artifacts.apis.io/cloudchipr/eligibility/cloudchipr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudchipr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudchipr/ai-preferences/cloudchipr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudchipr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudchipr/data-license/cloudchipr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudchipr-data-license.yml
created: '2026-03-27'
description: 'CloudChipr is a cloud cost-management and FinOps platform that consolidates AWS, Azure, GCP, Kubernetes and AI-vendor spend (OpenAI, Anthropic, Datadog, Snowflake, MongoDB, Confluent) in a single console and automates resource cleanup, rightsizing, and cost governance. The product surface centres on Billing Explorer, dashboards, live resource management, savings opportunities, commitments, budgets and anomaly alerts, no-code automation workflows, and integrations with email, Slack, Jira and webhooks. Two machine surfaces are published: a 26-operation OpenAPI 3.0.3 Enterprise API at api.cloudchipr.com, authenticated with an x-api-key header and served as a spec at cloudchipr.github.io/api-service, and a hosted remote MCP server at mcp.cloudchipr.com/mcp exposing 25 read-only tools over OAuth 2.0 or a bearer API key. CloudChipr is a FinOps Foundation member, states SOC 2 Type II certification, and lists on AWS Marketplace.'
finops:
- has_sources: true
  method: derived
  name: CloudChipr Finops
  primary_unit: up to $5k monthly cloud spend
  service_category: ''
  slug: cloudchipr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudchipr.png
layout: provider
mcp_servers:
- description: 'CloudChipr ships a first-party, fully hosted remote MCP server. Nothing is self-hosted and no package is installed: an MCP client points at one HTTPS endpoint and authenticates. The server is read-onl'
  name: CloudChipr MCP Server
  slug: cloudchipr
modified: '2026-09-05'
name: CloudChipr
nav: Providers
network: true
overview: 'CloudChipr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Budgets API, Categories API, and 9 more. Tagged areas include Amazon Web Services, Microsoft Azure, Cloud Cost Management, Cost Optimization, and FinOps.


  The CloudChipr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CloudChipr''s developer surface includes API reference, authentication, changelog, getting-started guide, support, signup flow, YouTube channel, and 44 more developer resources.'
plans:
- name: CloudChipr Plans Pricing
  plan_count: 8
  slug: cloudchipr-plans-pricing
- name: CloudChipr Price Estimates
  plan_count: 0
  slug: cloudchipr-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: CloudChipr Rate Limits
  slug: cloudchipr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: CloudChipr API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: cloudchipr-rules
scopes:
- name: CloudChipr Scopes
  scope_count: 4
  slug: cloudchipr-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.3
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 59.5
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 62.3
  provenance:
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudchipr/cloudchipr-2026-06-20T174545.png
security:
- kind: authentication
  name: CloudChipr Authentication
  slug: cloudchipr-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: CloudChipr Domain Security
  slug: cloudchipr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CloudChipr Trust Center
  slug: cloudchipr-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: cloudchipr-budget-monitoring
  slug: cloudchipr-budget-monitoring
  url: https://artifacts.apis.io/cloudchipr/skills/cloudchipr-budget-monitoring.md
- name: cloudchipr-cost-breakdown
  slug: cloudchipr-cost-breakdown
  url: https://artifacts.apis.io/cloudchipr/skills/cloudchipr-cost-breakdown.md
- name: cloudchipr-custom-cost-ingestion
  slug: cloudchipr-custom-cost-ingestion
  url: https://artifacts.apis.io/cloudchipr/skills/cloudchipr-custom-cost-ingestion.md
- name: cloudchipr-savings-opportunities
  slug: cloudchipr-savings-opportunities
  url: https://artifacts.apis.io/cloudchipr/skills/cloudchipr-savings-opportunities.md
slug: cloudchipr
tags:
- Amazon Web Services
- Microsoft Azure
- Cloud Cost Management
- Cost Optimization
- FinOps
- GCP
- Multi-Cloud
- Resource Cleanup
- Rightsizing
website: https://cloudchipr.com/
---
