---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Lightup Agentic Access
  operation_count: 54
  slug: lightup-agentic-access
  summary_line: 54 operations · 30 acting
api_count: 1
apis:
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The API Credentials API from Lightup — 1 operation(s) for api credentials.
  name: Lightup API Credentials API
  phrasing_intents:
  - id: postApiV1TokenRefresh
    intent: Get a new access token from a refresh token
    question: How do I exchange a refresh token for a new access token?
  phrasing_ops: 1
  slug: lightup-api-credentials-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Catalogs API from Lightup — 2 operation(s) for catalogs.
  name: Lightup Catalogs API
  phrasing_intents:
  - id: getApiByApiVersionSystemIntegrations
    intent: List the catalogs
    question: Which catalogs are available in my Lightup account?
  - id: postApiByApiVersionSystemIntegrations
    intent: Create a catalog
    question: How do I add a new catalog to an API version?
  - id: deleteApiByApiVersionSystemIntegrationsByIntegrationId
    intent: Delete a catalog
    question: How do I remove a catalog?
  - id: getApiByApiVersionSystemIntegrationsByIntegrationId
    intent: Get a catalog
    question: What are the details of one catalog?
  - id: putApiByApiVersionSystemIntegrationsByIntegrationId
    intent: Update a catalog
    question: How do I change an existing catalog's settings?
  phrasing_ops: 5
  slug: lightup-catalogs-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Dashboard chart API from Lightup — 1 operation(s) for dashboard chart.
  name: Lightup Dashboard chart API
  phrasing_intents:
  - id: getApiByApiVersionWsByWorkspaceIdDashboard
    intent: List a workspace's dashboard charts
    question: Which charts are on a workspace's dashboard?
  - id: postApiByApiVersionWsByWorkspaceIdDashboard
    intent: Create a dashboard chart
    question: How do I add a new chart to a workspace dashboard?
  phrasing_ops: 2
  slug: lightup-dashboard-chart-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Datapoints API from Lightup — 1 operation(s) for datapoints.
  name: Lightup Datapoints API
  phrasing_intents:
  - id: getApiByApiVersionWsByWorkspaceIdMetricsByMetricUuidDatapoints
    intent: Get datapoints for a metric
    question: How do I pull historical datapoints for one of my metrics in Lightup?
  phrasing_ops: 1
  slug: lightup-datapoints-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Health check API from Lightup — 1 operation(s) for health check.
  name: Lightup Health check API
  phrasing_intents:
  - id: getApiV0Healthz
    intent: Check the API health endpoint
    question: Is the Lightup API up and responding?
  phrasing_ops: 1
  slug: lightup-health-check-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Incidents API from Lightup — 4 operation(s) for incidents.
  name: Lightup Incidents API
  phrasing_intents:
  - id: getApiV0WsByWorkspaceIdIncidents
    intent: List incidents in a workspace
    question: Which incidents are showing up in my workspace?
  - id: getApiV0WsByWorkspaceIdIncidentsByIncidentUuid
    intent: Get an incident's details
    question: What are the details of one incident?
  - id: getApiV0WsByWorkspaceIdIncidentsByIncidentUuidComments
    intent: List comments on an incident
    question: What comments have been left on an incident?
  - id: postApiV0WsByWorkspaceIdIncidentsByIncidentUuidComments
    intent: Comment on an incident
    question: How do I add a comment to an incident?
  - id: deleteApiV0WsByWorkspaceIdIncidentsByIncidentUuidCommentsByCommentId
    intent: Delete an incident comment
    question: Can I delete a comment on an incident?
  - id: getApiV0WsByWorkspaceIdIncidentsByIncidentUuidCommentsByCommentId
    intent: Get one incident comment
    question: Can I read a single comment on an incident?
  - id: putApiV0WsByWorkspaceIdIncidentsByIncidentUuidCommentsByCommentId
    intent: Edit an incident comment
    question: Can I edit a comment I already left on an incident?
  phrasing_ops: 7
  slug: lightup-incidents-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Integrations API from Lightup — 2 operation(s) for integrations.
  name: Lightup Integrations API
  phrasing_intents:
  - id: getApiByApiVersionWsByWorkspaceIdIntegrations
    intent: List integrations in a workspace
    question: Which integrations are connected to my workspace?
  - id: postApiByApiVersionWsByWorkspaceIdIntegrations
    intent: Create a dashboard integration
    question: How do I add a new email or webhook alert integration to my Lightup workspace?
  - id: deleteApiByApiVersionWsByWorkspaceIdIntegrationsByPk
    intent: Delete a dashboard integration
    question: Can I remove an alert integration I no longer use?
  - id: getApiByApiVersionWsByWorkspaceIdIntegrationsByPk
    intent: Get a dashboard integration
    question: What type and status is one of my workspace integrations?
  - id: putApiByApiVersionWsByWorkspaceIdIntegrationsByPk
    intent: Update a dashboard integration
    question: How do I change the configuration of an existing integration?
  phrasing_ops: 5
  slug: lightup-integrations-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Metrics API from Lightup — 2 operation(s) for metrics.
  name: Lightup Metrics API
  phrasing_intents:
  - id: getApiByApiVersionWsByWorkspaceIdMetrics
    intent: List metrics in a workspace
    question: Which metrics have been created in my workspace?
  - id: postApiByApiVersionWsByWorkspaceIdMetrics
    intent: Create a metric
    question: How do I add a new metric to my workspace?
  - id: deleteApiByApiVersionWsByWorkspaceIdMetricsByPk
    intent: Delete a metric
    question: How do I delete a metric I no longer use?
  - id: getApiByApiVersionWsByWorkspaceIdMetricsByPk
    intent: Get a metric
    question: What is the configuration of one specific metric?
  - id: putApiByApiVersionWsByWorkspaceIdMetricsByPk
    intent: Update a metric
    question: How do I change an existing metric?
  phrasing_ops: 5
  slug: lightup-metrics-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Monitors API from Lightup — 3 operation(s) for monitors.
  name: Lightup Monitors API
  phrasing_intents:
  - id: getApiByApiVersionWsByWorkspaceIdMonitors
    intent: List monitors in a workspace
    question: Which monitors are running against metric sources in my workspace?
  - id: postApiByApiVersionWsByWorkspaceIdMonitors
    intent: Create a monitor
    question: How do I create a new monitor that watches several metrics?
  - id: deleteApiByApiVersionWsByWorkspaceIdMonitorsByFilterUuid
    intent: Delete a monitor
    question: How do I stop and remove a monitor?
  - id: getApiByApiVersionWsByWorkspaceIdMonitorsByFilterUuid
    intent: Get a monitor
    question: What is the current configuration of one monitor?
  - id: putApiByApiVersionWsByWorkspaceIdMonitorsByFilterUuid
    intent: Update a monitor
    question: How do I change the config of an existing monitor?
  - id: getApiByApiVersionWsByWorkspaceIdMonitorsByFilterUuidSlices
    intent: List slices of a monitor
    question: Which slices belong to a given monitor?
  phrasing_ops: 6
  slug: lightup-monitors-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Users API from Lightup — 4 operation(s) for users.
  name: Lightup Users API
  phrasing_intents:
  - id: getApiV0Users
    intent: List application users
    question: Who are the users in my Lightup application?
  - id: postApiV0Users
    intent: Invite a user to the application
    question: How do I invite a new person to the application?
  - id: deleteApiV0UsersByUserId
    intent: Delete a user from the application
    question: How do I remove a user from the application entirely?
  - id: getApiV0UsersByUserId
    intent: Get a user's profile
    question: What role and expiration does a specific user have?
  - id: patchApiV0UsersByUserId
    intent: Change a user's app role or expiration
    question: Can I change a user's application-level role?
  - id: getApiV0WsByWorkspaceIdUsers
    intent: List users in a workspace
    question: Who has access to a particular workspace?
  - id: postApiV0WsByWorkspaceIdUsers
    intent: Add a user to a workspace
    question: How do I add a user to a workspace?
  - id: deleteApiV0WsByWorkspaceIdUsersByUserId
    intent: Remove a user from a workspace
    question: How do I revoke someone's access to a workspace?
  phrasing_ops: 9
  slug: lightup-users-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Workspaces API from Lightup — 2 operation(s) for workspaces.
  name: Lightup Workspaces API
  phrasing_intents:
  - id: getApiByApiVersionWorkspaces
    intent: List workspaces
    question: Which workspaces exist in my Lightup account?
  - id: postApiByApiVersionWorkspaces
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: deleteApiByApiVersionWorkspacesByWorkspaceId
    intent: Deactivate a workspace
    question: How do I deactivate a workspace?
  - id: getApiByApiVersionWorkspacesByWorkspaceId
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: patchApiByApiVersionWorkspacesByWorkspaceId
    intent: Rename or reconfigure a workspace
    question: How do I rename an existing workspace?
  phrasing_ops: 5
  slug: lightup-workspaces-api
- baseURL: https://app.demo.lightup.ai
  baseurl_source: declared
  description: The Data Sources API from Lightup — 3 operation(s) for data sources.
  name: Lightup Data Sources API
  phrasing_intents:
  - id: getApiByApiVersionWsByWorkspaceIdSources
    intent: List a workspace's datasources
    question: Which datasources feed my Lightup workspace?
  - id: postApiByApiVersionWsByWorkspaceIdSources
    intent: Create a datasource
    question: How do I add a new datasource to a dashboard workspace?
  - id: getApiByApiVersionWsByWorkspaceIdSourcesByPkTrigger
    intent: See a datasource's trigger details
    question: What does a particular trigger on my datasource do?
  - id: postApiByApiVersionWsByWorkspaceIdSourcesByPkTrigger
    intent: Trigger a datasource to collect metrics
    question: Can I trigger a datasource to collect metrics for specific tables?
  - id: deleteApiByApiVersionWsByWorkspaceIdSourcesBySourceUuid
    intent: Delete a datasource
    question: How do I remove a datasource from a workspace?
  - id: getApiByApiVersionWsByWorkspaceIdSourcesBySourceUuid
    intent: Get a datasource
    question: How do I look up one datasource's configuration?
  - id: putApiByApiVersionWsByWorkspaceIdSourcesBySourceUuid
    intent: Update a datasource
    question: How do I change the config of an existing datasource?
  phrasing_ops: 7
  slug: lightup-data-sources-api
artifact_total: 37
collections:
- collection_type: open
  name: Lightup Dashboard API Credentials API
  slug: open-lightup-api-credentials-api
- collection_type: open
  name: Lightup Dashboard API Credentials Catalogs API
  slug: open-lightup-catalogs-api
- collection_type: open
  name: Lightup Dashboard API Credentials Dashboard chart API
  slug: open-lightup-dashboard-chart-api
- collection_type: open
  name: Lightup Dashboard API Credentials Datapoints API
  slug: open-lightup-datapoints-api
- collection_type: open
  name: Lightup Dashboard API Credentials Datasources API
  slug: open-lightup-datasources-api
- collection_type: open
  name: Lightup Dashboard API Credentials Health check API
  slug: open-lightup-health-check-api
- collection_type: open
  name: Lightup Dashboard API Credentials Incidents API
  slug: open-lightup-incidents-api
- collection_type: open
  name: Lightup Dashboard API Credentials Integrations API
  slug: open-lightup-integrations-api
- collection_type: open
  name: Lightup Dashboard API Credentials Metrics API
  slug: open-lightup-metrics-api
- collection_type: open
  name: Lightup Dashboard API Credentials Monitors API
  slug: open-lightup-monitors-api
- collection_type: open
  name: Lightup Dashboard API Credentials Users API
  slug: open-lightup-users-api
- collection_type: open
  name: Lightup Dashboard API Credentials Workspaces API
  slug: open-lightup-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/lightup/plans/lightup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightup-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lightup/capabilities/lightup-capability-edges.yml
  title: Lightup Business Capability Map
  type: CapabilityMap
  url: capabilities/lightup-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lightup/overlays/lightup-dashboard-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightup-dashboard-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.lightup.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lightup.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightup.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lightup.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lightup.ai/docs/quick-start
- group: operate
  title: ''
  type: Support
  url: https://www.lightup.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.lightup.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightup-data
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lightup.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://my.lightup.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lightup.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lightup.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.lightup.ai/disclosure
- group: auth
  title: ''
  type: Compliance
  url: https://docs.lightup.ai/docs/key-security-features
- group: auth
  href: https://artifacts.apis.io/lightup/security/lightup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightup-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/lightup/changelog/lightup-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightup-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lightup/authentication/lightup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightup-authentication.yml
- group: design
  href: https://artifacts.apis.io/lightup/conventions/lightup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightup-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightup/lifecycle/lightup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lightup/conformance/lightup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightup-conformance.yml
- group: design
  href: https://artifacts.apis.io/lightup/data-model/lightup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightup-data-model.yml
- group: build
  href: https://artifacts.apis.io/lightup/packages/lightup-packages.yml
  title: ''
  type: Packages
  url: packages/lightup-packages.yml
- group: build
  href: https://artifacts.apis.io/lightup/packages/lightup-packages.yml
  title: ''
  type: SDKs
  url: packages/lightup-packages.yml
- group: build
  href: https://artifacts.apis.io/lightup/cli/lightup-cli.yml
  title: ''
  type: CLI
  url: cli/lightup-cli.yml
- group: agent
  href: https://artifacts.apis.io/lightup/mcp/lightup-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightup-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lightup/llms/lightup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightup-llms.txt
- group: start
  href: https://artifacts.apis.io/lightup/sandbox/lightup-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lightup-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/lightup/security/lightup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lightup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lightup/security/lightup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightup-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lightup/agentic-access/lightup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightup-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lightup/terms/lightup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lightup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lightup/privacy/lightup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lightup/compliance/lightup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lightup-compliance.yml
- group: other
  href: https://artifacts.apis.io/lightup/eligibility/lightup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lightup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lightup/ai-preferences/lightup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lightup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lightup/data-license/lightup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lightup-data-license.yml
created: '2026-07-17'
description: Lightup Data, Inc. is an enterprise data quality and data observability platform that lets data teams detect, diagnose, and resolve data issues across cloud and hybrid data stacks. The platform runs pushdown data quality checks (DQIs) directly against customer datasources — Snowflake, Databricks, Redshift, BigQuery, Postgres, Athena, Oracle, Teradata, SAP HANA, Dremio, Incorta, ksqlDB and S3/Azure blob storage — so no customer source data is copied into the Lightup environment. Capabilities include zero-config auto metrics, sliced metrics, AI-based anomaly detection, data profiling, data reconciliation, data lineage, incident management, and an agentic interface (Lightup Agentic) that exposes the platform to MCP-compatible AI agents. Lightup exposes a REST API for workspaces, datasources, metrics, monitors, incidents, integrations, dashboards and users, a Python CLI (lightctl), an Airflow provider, and an official MCP server. Founded by Manu Bansal; backed by a16z; SOC 2 Type
  2 and ISAE 3000 compliant.
finops:
- has_sources: true
  method: derived
  name: Lightup Finops
  primary_unit: ''
  service_category: ''
  slug: lightup-finops
  template: true
image: https://www.lightup.ai/images/Lightup-Data-Quality-and-Data-Observability-platform-UI-2048x1068.webp
layout: provider
mcp_servers:
- description: Remote MCP server at raw.githubusercontent.com over SSE; 7 tools listed.
  name: Lightup MCP Server
  slug: lightup
modified: '2026-07-19'
name: Lightup
nav: Providers
network: true
overview: 'Lightup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Credentials API, Catalogs API, Dashboard chart API, and 9 more. Tagged areas include Data Quality, Data Observability, Data Monitoring, Anomaly Detection, and Data Engineering.


  The Lightup catalog on APIs.io includes 1 Spectral governance ruleset.


  Lightup''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Lightup Plans Pricing
  plan_count: 2
  slug: lightup-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Lightup API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: lightup-rules
score:
  band: strong
  composite: 55.7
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
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.67
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 47.9
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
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
screenshot: https://apis.io/screenshots/lightup/lightup-2026-07-25T225143.png
security:
- kind: authentication
  name: Lightup Authentication
  slug: lightup-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lightup Domain Security
  slug: lightup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lightup Vulnerability Disclosure
  slug: lightup-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Lightup Trust Center
  slug: lightup-trust-center
  summary_line: SOC 2 Type 2, ISAE 3000
skill_count: 4
skills:
- name: Authenticate to Lightup and explore data quality state
  slug: lightup-authenticate-and-explore
  url: https://artifacts.apis.io/lightup/skills/lightup-authenticate-and-explore.md
- name: Create a Lightup metric and attach a monitor
  slug: lightup-create-metric-and-monitor
  url: https://artifacts.apis.io/lightup/skills/lightup-create-metric-and-monitor.md
- name: Manage Lightup workspace access and alert routing
  slug: lightup-manage-access-and-notifications
  url: https://artifacts.apis.io/lightup/skills/lightup-manage-access-and-notifications.md
- name: Triage a Lightup data quality incident
  slug: lightup-triage-incidents
  url: https://artifacts.apis.io/lightup/skills/lightup-triage-incidents.md
slug: lightup
tags:
- Data Quality
- Data Observability
- Data Monitoring
- Anomaly Detection
- Data Engineering
- Analytics
- Incident Management
- Artificial Intelligence
- Data Governance
- Company
website: https://www.lightup.ai/
---
