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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The documented v1 API on HyperDX Cloud, covering alerts, dashboards and chart series queries at api.hyperdx.io under /api/v1, authenticated with a Bearer personal API key. Documented as prose on hyper
  name: HyperDX Cloud API (v1)
  slug: hyperdx-cloud-api-v1
- description: 'First-party Model Context Protocol server shipped inside the HyperDX API package, served at /api/mcp on your instance over Streamable HTTP with Bearer authentication. Exposes 27 tools covering source '
  name: HyperDX (ClickStack) MCP Server
  slug: hyperdx-mcp-server
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: Endpoints for managing monitoring alerts
  name: HyperDX Alerts API
  phrasing_intents:
  - id: getAlert
    intent: Get an alert
    question: How do I look up one alert by its ID?
  - id: updateAlert
    intent: Update an alert
    question: How do I change the threshold on an existing alert?
  - id: deleteAlert
    intent: Delete an alert
    question: How do I stop an alert from firing by deleting it?
  - id: listAlerts
    intent: List alerts
    question: Which alerts are set up on my team?
  - id: createAlert
    intent: Create an alert
    question: How do I create a new alert that watches a saved search?
  phrasing_ops: 5
  slug: hyperdx-alerts-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: Endpoints for querying chart data
  name: HyperDX Charts API
  phrasing_intents:
  - id: queryChartSeries
    intent: Query time series data for charts
    question: How do I get chart series data for a time range?
  phrasing_ops: 1
  slug: hyperdx-charts-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: Endpoints for managing ClickHouse connections
  name: HyperDX Connections API
  phrasing_intents:
  - id: listConnections
    intent: List ClickHouse connections
    question: Which ClickHouse connections does my team have configured?
  - id: createConnection
    intent: Create a ClickHouse connection
    question: How do I connect a ClickHouse instance so HyperDX can query it?
  - id: getConnection
    intent: Get a ClickHouse connection
    question: What host and username does a particular ClickHouse connection use?
  - id: updateConnection
    intent: Update a ClickHouse connection
    question: How do I change the host or username of an existing ClickHouse connection?
  - id: deleteConnection
    intent: Delete a ClickHouse connection
    question: How do I remove a ClickHouse connection?
  phrasing_ops: 5
  slug: hyperdx-connections-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: Endpoints for managing dashboards and their visualizations
  name: HyperDX Dashboards API
  phrasing_intents:
  - id: listDashboards
    intent: List dashboards
    question: Which dashboards exist in my HyperDX team?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard with tiles?
  - id: getDashboard
    intent: Get a dashboard
    question: How do I view one dashboard's tiles and filters?
  - id: updateDashboard
    intent: Update a dashboard
    question: How do I change the tiles on an existing dashboard?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: validateDashboard
    intent: Validate a dashboard config before creating
    question: Can I check a dashboard config for errors before creating it?
  phrasing_ops: 6
  slug: hyperdx-dashboards-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: The Saved Searches API from HyperDX — 2 operation(s) for saved searches.
  name: HyperDX Saved Searches API
  phrasing_intents:
  - id: listSavedSearches
    intent: List saved searches
    question: Which saved searches does my team have?
  - id: createSavedSearch
    intent: Create a saved search
    question: How do I save a frequently run query as a search?
  - id: getSavedSearch
    intent: Get a saved search
    question: What columns and filters does a saved search use?
  - id: updateSavedSearch
    intent: Update a saved search
    question: How do I change the columns shown in a saved search?
  - id: deleteSavedSearch
    intent: Delete a saved search
    question: Can I delete a saved search along with its alerts?
  phrasing_ops: 5
  slug: hyperdx-saved-searches-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: Endpoints for querying raw data from log and trace sources
  name: HyperDX Search API
  phrasing_intents:
  - id: searchEvents
    intent: Search raw logs or traces
    question: How do I pull individual log rows from a source?
  phrasing_ops: 1
  slug: hyperdx-search-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: Endpoints for managing data sources
  name: HyperDX Sources API
  phrasing_intents:
  - id: listSources
    intent: List data sources
    question: Which data sources does my team have?
  - id: createSource
    intent: Create a data source
    question: How do I add a new data source?
  - id: getSource
    intent: Get a data source
    question: What are the settings of one source?
  - id: updateSource
    intent: Replace a data source
    question: How do I replace an existing source?
  - id: deleteSource
    intent: Delete a data source
    question: How do I remove a data source?
  phrasing_ops: 5
  slug: hyperdx-sources-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: The Team API from HyperDX — 6 operation(s) for team.
  name: HyperDX Team API
  phrasing_intents:
  - id: getTeam
    intent: Get my team's settings
    question: What are the basic settings of the team I'm signed in to?
  - id: listTeamMembers
    intent: List my team's members
    question: Who are the members of my team?
  - id: inviteTeamMember
    intent: Invite someone to my team
    question: How do I add a new person to my team?
  - id: listTeamInvitations
    intent: List pending team invitations
    question: Which invitations to my team are still pending?
  - id: deleteTeamInvitation
    intent: Delete a pending team invitation
    question: How do I cancel an invitation I sent to someone?
  - id: removeTeamMember
    intent: Remove a member from my team
    question: How do I remove someone from my team?
  phrasing_ops: 6
  slug: hyperdx-team-api
- baseURL: https://{hyperdx-instance-host}/api/v2
  baseurl_source: declared
  description: Endpoints for managing webhooks
  name: HyperDX Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my team?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send alert notifications to a Slack channel?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook?
  phrasing_ops: 4
  slug: hyperdx-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Hyperdx Webhooks
  slug: hyperdx-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hyperdx/capabilities/hyperdx-capability-edges.yml
  title: HyperDX Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperdx-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/hyperdxio/hyperdx/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/hyperdx/security/hyperdx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperdx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hyperdx/authentication/hyperdx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperdx-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperdx.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hyperdx.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.hyperdx.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.hyperdx.io/docs/api/alerts
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hyperdx.io/docs/install
- group: company
  title: ''
  type: Blog
  url: https://www.hyperdx.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hyperdx.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.hyperdx.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hyperdx.io/terms/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperdx.io/terms/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hyperdxio
- group: operate
  title: ''
  type: Support
  url: https://www.hyperdx.io/discord
- group: operate
  title: ''
  type: StatusPage
  url: https://hyperdx.statuspage.io/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/hyperdxio/hyperdx
- group: build
  href: https://artifacts.apis.io/hyperdx/packages/hyperdx-packages.yml
  title: ''
  type: Packages
  url: packages/hyperdx-packages.yml
- group: build
  href: https://artifacts.apis.io/hyperdx/packages/hyperdx-packages.yml
  title: ''
  type: SDKs
  url: packages/hyperdx-packages.yml
- group: build
  href: https://artifacts.apis.io/hyperdx/cli/hyperdx-cli.yml
  title: ''
  type: CLI
  url: cli/hyperdx-cli.yml
- group: start
  href: https://artifacts.apis.io/hyperdx/sandbox/hyperdx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hyperdx-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/hyperdx/plans/hyperdx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperdx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperdx/rate-limits/hyperdx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperdx-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/hyperdx/changelog/hyperdx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hyperdx-changelog.yml
- group: design
  href: https://artifacts.apis.io/hyperdx/lifecycle/hyperdx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyperdx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hyperdx/conventions/hyperdx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hyperdx-conventions.yml
- group: design
  href: https://artifacts.apis.io/hyperdx/errors/hyperdx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperdx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hyperdx/data-model/hyperdx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperdx-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hyperdx/mcp/hyperdx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hyperdx-mcp.yml
- group: build
  href: https://artifacts.apis.io/hyperdx/mcp/hyperdx-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hyperdx-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hyperdx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hyperdx/asyncapi/hyperdx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hyperdx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hyperdx/conformance/hyperdx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperdx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hyperdx/llms/hyperdx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperdx-llms.txt
- group: other
  href: https://artifacts.apis.io/hyperdx/overlays/hyperdx-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hyperdx-external-api-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/hyperdx/openapi/_original/hyperdx-external-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/hyperdx-external-api-openapi.json
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/hyperdxio/hyperdx/blob/398270105758da5a2724906749886a0a0587a177/packages/api/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/hyperdx/terms/hyperdx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hyperdx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hyperdx/privacy/hyperdx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hyperdx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hyperdx/eligibility/hyperdx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hyperdx-eligibility.yml
created: '2026-08-27'
description: HyperDX is an open-source observability platform that unifies logs, metrics, traces, session replay and errors on top of ClickHouse and OpenTelemetry, giving engineers one place to search raw events, correlate a log line to its trace and that span to a session replay, build dashboards and run threshold alerts. It ships as an MIT-licensed self-hostable stack (the app, a Node.js API, an opinionated OpenTelemetry collector distribution and ClickHouse), as HyperDX Cloud at hyperdx.io, and as the user interface of ClickStack after ClickHouse acquired the company in March 2025. Its developer surface is a REST management API for dashboards, alerts, sources, saved searches, connections and webhooks, plus a first-party MCP server and an agent-friendly terminal CLI.
finops:
- has_sources: true
  method: derived
  name: HyperDX Finops
  primary_unit: subscription
  service_category: ''
  slug: hyperdx-finops
  template: false
image: https://avatars.githubusercontent.com/u/130113031?v=4
layout: provider
mcp_servers:
- description: HyperDX ships a first-party Model Context Protocol server inside the product itself. It is served by the HyperDX API package at the /api/mcp path on the instance you run, over the Streamable HTTP tran
  name: HyperDX (ClickStack) MCP Server
  slug: hyperdx-clickstack-mcp-server
modified: '2026-09-16'
name: HyperDX
nav: Providers
network: true
overview: 'HyperDX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Alerts API, Charts API, Connections API, and 8 more. Tagged areas include Company, Observability, Monitoring, Logging, and Tracing.


  The HyperDX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HyperDX''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: HyperDX Plans Pricing
  plan_count: 3
  slug: hyperdx-plans-pricing
- name: HyperDX Price Estimates
  plan_count: 0
  slug: hyperdx-price-estimates
random_paper: 12
rate_limits:
- limit_count: 1
  name: HyperDX Rate Limits
  slug: hyperdx-rate-limits
rules:
- authorship: provider
  effective_rule_count: 43
  extends:
  - spectral:oas
  name: HyperDX — hyperdx rules
  rule_count: 2
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 0
  slug: hyperdx-hyperdx-spectral-rules
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.67
  coverage:
    artifact_dirs: 36
    catalog_earned: 75.0
    catalog_earned_first_party: 35.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 50.0
    contract_quality: 65.5
    developer_ergonomics: 80.8
    discoverability: 68.3
    operational_transparency: 59.5
  previous_composite: 68.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperdx/hyperdx-2026-09-02T145808.png
security:
- kind: authentication
  name: HyperDX Authentication
  slug: hyperdx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HyperDX Domain Security
  slug: hyperdx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: hyperdx-configure-source
  slug: hyperdx-configure-source
  url: https://artifacts.apis.io/hyperdx/skills/hyperdx-configure-source.md
- name: hyperdx-connect-mcp
  slug: hyperdx-connect-mcp
  url: https://artifacts.apis.io/hyperdx/skills/hyperdx-connect-mcp.md
- name: hyperdx-create-alert
  slug: hyperdx-create-alert
  url: https://artifacts.apis.io/hyperdx/skills/hyperdx-create-alert.md
- name: hyperdx-investigate-incident
  slug: hyperdx-investigate-incident
  url: https://artifacts.apis.io/hyperdx/skills/hyperdx-investigate-incident.md
- name: hyperdx-manage-dashboards
  slug: hyperdx-manage-dashboards
  url: https://artifacts.apis.io/hyperdx/skills/hyperdx-manage-dashboards.md
slug: hyperdx
tags:
- Company
- Observability
- Monitoring
- Logging
- Tracing
- Metrics
- OpenTelemetry
- ClickHouse
- Open Source
- Alerting
- Dashboards
- Session Replay
- Developer Tools
- Agents
website: https://www.hyperdx.io/
---
