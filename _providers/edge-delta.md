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
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Edge Delta Agentic Access
  operation_count: 57
  slug: edge-delta-agentic-access
  summary_line: 57 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Access API from Edge Delta — 2 operation(s) for access.
  name: Edge Delta Access API
  phrasing_intents:
  - id: getV1OrgsByOrgIdAccess
    intent: List access entries for an org
    question: Which users and groups have access to my Edge Delta org?
  - id: postV1OrgsByOrgIdAccess
    intent: Create an access entry for an org
    question: How do I grant someone access to my organization?
  - id: putV1OrgsByOrgIdAccessByAccessId
    intent: Update an org access entry
    question: How do I change the type or owner of an existing access entry?
  - id: deleteV1OrgsByOrgIdAccessByAccessId
    intent: Delete an org access entry
    question: How do I revoke someone's access to my organization?
  phrasing_ops: 4
  slug: edge-delta-access-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Add Source API from Edge Delta — 1 operation(s) for add source.
  name: Edge Delta Add Source API
  phrasing_intents:
  - id: postV1OrgsByOrgIdPipelinesByConfIdAddSource
    intent: Add a source node to a pipeline
    question: How do I add a file input or other source node to a pipeline?
  phrasing_ops: 1
  slug: edge-delta-add-source-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Agent Configs API from Edge Delta — 3 operation(s) for agent configs.
  name: Edge Delta Agent Configs API
  phrasing_intents:
  - id: getV1OrgsByOrgIdConfs
    intent: List agent configurations
    question: Which agent configurations exist in my organization?
  - id: postV1OrgsByOrgIdConfs
    intent: Create an agent configuration
    question: How do I deploy a new agent configuration from YAML?
  - id: postV1OrgsByOrgIdConfsValidate
    intent: Validate an agent configuration
    question: Can I check an agent configuration YAML for errors before deploying it?
  - id: getV1OrgsByOrgIdConfsByConfId
    intent: Get an agent configuration
    question: How do I read one agent configuration by its ID?
  - id: putV1OrgsByOrgIdConfsByConfId
    intent: Update an agent configuration
    question: How do I change the content of an existing agent configuration?
  - id: deleteV1OrgsByOrgIdConfsByConfId
    intent: Delete an agent configuration
    question: How do I remove an agent configuration I no longer use?
  phrasing_ops: 6
  slug: edge-delta-agent-configs-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The AI API from Edge Delta — 10 operation(s) for ai.
  name: Edge Delta AI API
  phrasing_intents:
  - id: getV1OrgsByOrgIdClusteringStats
    intent: Get top log clusters and their stats
    question: What are the most common log patterns in my org and how much have they changed?
  - id: getV1OrgsByOrgIdDashboards
    intent: List dashboards in an organization
    question: Which dashboards exist in my organization?
  - id: getV1OrgsByOrgIdDashboardsByDashboardId
    intent: Get a dashboard by ID
    question: How do I fetch one dashboard's definition by its ID?
  - id: getV1OrgsByOrgIdEventsSearch
    intent: Search events with Edge Delta events search
    question: How do I search events for anomalies in my logs?
  - id: getV1OrgsByOrgIdLogsLogSearchSearch
    intent: Search logs and return time series data
    question: How do I get time series log data for a query?
  - id: getV1OrgsByOrgIdMetricsV2Graph
    intent: Get time series metrics for a query
    question: How do I get metrics as a time series graph?
  - id: postV1OrgsByOrgIdPipelinesBase
    intent: Create a pipeline with base config
    question: How do I create a new pipeline with base configuration for an environment?
  - id: postV1OrgsByOrgIdPipelinesByConfIdAddSource
    intent: Add a source node to a pipeline
    question: How do I add a file input source to an existing pipeline?
  phrasing_ops: 10
  slug: edge-delta-ai-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Event Search API from Edge Delta — 1 operation(s) for event search.
  name: Edge Delta Event Search API
  phrasing_intents:
  - id: getV1OrgsByOrgIdEventsSearch
    intent: Search logs in an organization
    question: How do I search logs in my organization with a query?
  phrasing_ops: 1
  slug: edge-delta-event-search-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Get Dashboard API from Edge Delta — 1 operation(s) for get dashboard.
  name: Edge Delta Get Dashboard API
  phrasing_intents:
  - id: getV1OrgsByOrgIdDashboardsByDashboardId
    intent: Get an organization dashboard
    question: How do I view one dashboard in my organization?
  phrasing_ops: 1
  slug: edge-delta-get-dashboard-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Get Dashboards API from Edge Delta — 1 operation(s) for get dashboards.
  name: Edge Delta Get Dashboards API
  phrasing_intents:
  - id: getV1OrgsByOrgIdDashboards
    intent: List dashboards in an organization
    question: Which dashboards exist in my organization?
  phrasing_ops: 1
  slug: edge-delta-get-dashboards-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Get Metrics API from Edge Delta — 1 operation(s) for get metrics.
  name: Edge Delta Get Metrics API
  phrasing_intents:
  - id: getV1OrgsByOrgIdMetricsV2Graph
    intent: Get time-series metrics for an organization
    question: How do I pull time-series metrics for my organization over a time range?
  phrasing_ops: 1
  slug: edge-delta-get-metrics-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Group Members API from Edge Delta — 2 operation(s) for group members.
  name: Edge Delta Group Members API
  phrasing_intents:
  - id: getV1OrgsByOrgIdGroupMember
    intent: List a user's group memberships
    question: Which groups is a particular user a member of in my organization?
  - id: postV1OrgsByOrgIdGroupMember
    intent: Add a user to a group
    question: How do I add a user to a group in my organization?
  - id: deleteV1OrgsByOrgIdGroupMemberByGroupMemberId
    intent: Remove a user from a group
    question: How do I remove a user from a group?
  phrasing_ops: 3
  slug: edge-delta-group-members-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Groups API from Edge Delta — 3 operation(s) for groups.
  name: Edge Delta Groups API
  phrasing_intents:
  - id: getV1OrgsByOrgIdGroup
    intent: List groups in an organization
    question: Which groups exist in my organization?
  - id: postV1OrgsByOrgIdGroup
    intent: Create a group
    question: How do I create a new group in my organization?
  - id: putV1OrgsByOrgIdGroupByGroupId
    intent: Rename a group
    question: Can I rename an existing group?
  - id: deleteV1OrgsByOrgIdGroupByGroupId
    intent: Delete a group
    question: How do I delete a group from my organization?
  - id: getV1OrgsByOrgIdGroupByGroupIdAccesses
    intent: List a group's access grants
    question: Which users or roles have access to a group?
  phrasing_ops: 5
  slug: edge-delta-groups-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Integrations API from Edge Delta — 5 operation(s) for integrations.
  name: Edge Delta Integrations API
  phrasing_intents:
  - id: postV1OrgsByOrgIdHttpWorkflowInputTest
    intent: Test an HTTP workflow input
    question: How do I test the steps of an HTTP workflow input?
  - id: getV1OrgsByOrgIdIntegrations
    intent: Get a streaming or trigger integration template
    question: What endpoints does a streaming integration template define?
  - id: postV1OrgsByOrgIdIntegrations
    intent: Save new integration endpoints
    question: How do I save new integration endpoints in my organization settings?
  - id: deleteV1OrgsByOrgIdIntegrations
    intent: Delete integration endpoints
    question: How do I remove old integration endpoints from organization settings?
  - id: getV1OrgsByOrgIdIntegrationsV2
    intent: Get a streaming or trigger integration template
    question: Can I fetch the template for a streaming integration?
  - id: postV1OrgsByOrgIdIntegrationsV2Test
    intent: Test integration connectivity
    question: How do I test that my integration endpoints can actually reach their destinations?
  - id: getV1OrgsByOrgIdIntegrationsV2TestSupported
    intent: List integrations that support connectivity testing
    question: Which integrations support a connectivity test?
  phrasing_ops: 7
  slug: edge-delta-integrations-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Log Search API from Edge Delta — 5 operation(s) for log search.
  name: Edge Delta Log Search API
  phrasing_intents:
  - id: getV1OrgsByOrgIdLogsLogSearchQueryExplain
    intent: Explain a log search query execution plan
    question: How do I see the execution plan for a SQL log search query?
  - id: getV1OrgsByOrgIdLogsLogSearchQueryLog
    intent: Get query metrics for a log search session
    question: How do I see the query execution metrics for a log search session?
  - id: getV1OrgsByOrgIdLogsLogSearchSearch
    intent: Search logs over a time range
    question: How do I search logs for the last hour?
  - id: getV1OrgsByOrgIdLogsLogSearchStream
    intent: Stream log search results row by row
    question: How do I stream log search results with per-row progress?
  - id: getV1OrgsByOrgIdLogsLogSearchTableSchema
    intent: Get a log table's schema
    question: What columns does the log table in my org have?
  phrasing_ops: 5
  slug: edge-delta-log-search-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Lookup Tables API from Edge Delta — 4 operation(s) for lookup tables.
  name: Edge Delta Lookup Tables API
  phrasing_intents:
  - id: postV1OrgsByOrgIdLookupTables
    intent: Create a lookup table
    question: How do I upload a CSV of values to use in log queries?
  - id: getV1OrgsByOrgIdLookupTablesMetadata
    intent: List lookup tables in an org
    question: Which lookup tables exist in my org?
  - id: getV1OrgsByOrgIdLookupTablesById
    intent: Get a lookup table's data
    question: What values are stored in a particular lookup table?
  - id: putV1OrgsByOrgIdLookupTablesById
    intent: Replace a lookup table's data
    question: How do I replace the values in a lookup table?
  - id: deleteV1OrgsByOrgIdLookupTablesById
    intent: Delete a lookup table
    question: How do I delete a lookup table?
  - id: getV1OrgsByOrgIdLookupTablesByIdMetadata
    intent: Get a lookup table's metadata
    question: What metadata is stored for a lookup table?
  phrasing_ops: 6
  slug: edge-delta-lookup-tables-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Pattern Stats API from Edge Delta — 1 operation(s) for pattern stats.
  name: Edge Delta Pattern Stats API
  phrasing_intents:
  - id: getV1OrgsByOrgIdClusteringStats
    intent: Get top log patterns and their stats
    question: What are the top log patterns in my org and how much have they changed?
  phrasing_ops: 1
  slug: edge-delta-pattern-stats-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Pipeline API from Edge Delta — 4 operation(s) for pipeline.
  name: Edge Delta Pipeline API
  phrasing_intents:
  - id: postV1OrgsByOrgIdPipelinesBase
    intent: Create a base pipeline
    question: How do I create a new pipeline with base configuration for an environment?
  - id: postV1OrgsByOrgIdPipelinesByConfIdDeployByVersion
    intent: Deploy a pipeline configuration
    question: How do I deploy a saved pipeline configuration to a cluster?
  - id: getV1OrgsByOrgIdPipelinesByConfIdHistory
    intent: Get a pipeline's configuration history
    question: What changes have been made to a pipeline over time?
  - id: postV1OrgsByOrgIdPipelinesByConfIdSave
    intent: Save a pipeline configuration
    question: How do I save a new pipeline configuration?
  phrasing_ops: 4
  slug: edge-delta-pipeline-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Public API from Edge Delta — 2 operation(s) for public.
  name: Edge Delta Public API
  phrasing_intents:
  - id: getPublicDashboardsByDashboardHash
    intent: Get a public dashboard by hash
    question: How do I open a public dashboard using its hash?
  - id: postV1OrgsByOrgIdPipelinesByConfIdSave
    intent: Save a pipeline configuration
    question: How do I save a pipeline configuration for my organization?
  phrasing_ops: 2
  slug: edge-delta-public-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Rehydrations API from Edge Delta — 5 operation(s) for rehydrations.
  name: Edge Delta Rehydrations API
  phrasing_intents:
  - id: getV1OrgsByOrgIdRehydration
    intent: List rehydrations for an org
    question: Which rehydrations have run in my org over the last day?
  - id: postV1OrgsByOrgIdRehydration
    intent: Rehydrate archived logs to a warehouse
    question: How do I replay archived logs into a warehouse for troubleshooting?
  - id: postV1OrgsByOrgIdRehydrationOverlap
    intent: Check for overlapping rehydrations
    question: Is my proposed rehydration going to overlap with any existing ones?
  - id: postV1OrgsByOrgIdRehydrationRehydrationBatch
    intent: Bulk create rehydrations from a CQL query
    question: Can I replay archived logs matching a CQL query in one batch?
  - id: getV1OrgsByOrgIdRehydrationByRehydrationId
    intent: Get a rehydration and its status
    question: Has my rehydration finished and how many records did it process?
  - id: putV1OrgsByOrgIdRehydrationByRehydrationId
    intent: Cancel a rehydration
    question: Can I cancel a rehydration that is still running?
  - id: deleteV1OrgsByOrgIdRehydrationByRehydrationId
    intent: Delete a rehydration
    question: How do I remove a rehydration from my org?
  - id: getV1OrgsByOrgIdRehydrationV2
    intent: List rehydrations with the v2 endpoint
    question: Is there a v2 endpoint for listing rehydrations?
  phrasing_ops: 8
  slug: edge-delta-rehydrations-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The ServedByMCP API from Edge Delta — 8 operation(s) for servedbymcp.
  name: Edge Delta ServedByMCP API
  phrasing_intents:
  - id: getV1OrgsByOrgIdClusteringStats
    intent: Get top log patterns and their stats
    question: What are the most common log patterns in my organization?
  - id: getV1OrgsByOrgIdDashboards
    intent: List dashboards in an organization
    question: Which dashboards exist in my organization?
  - id: getV1OrgsByOrgIdDashboardsByDashboardId
    intent: Get one dashboard by ID
    question: What does a specific dashboard in my organization contain?
  - id: getV1OrgsByOrgIdEventsSearch
    intent: Search events for anomaly patterns
    question: How do I search events for pattern anomalies in my logs?
  - id: getV1OrgsByOrgIdLogsLogSearchSearch
    intent: Get time series log data for a query
    question: How do I get time series log data for a query?
  - id: postV1OrgsByOrgIdPipelinesByConfIdAddSource
    intent: Add a source node to a pipeline
    question: How do I add a file input source to a pipeline?
  - id: postV1OrgsByOrgIdPipelinesByConfIdDeployByVersion
    intent: Deploy a pipeline configuration
    question: How do I deploy a pipeline configuration by version?
  - id: getV1OrgsByOrgIdPipelinesByConfIdHistory
    intent: Get a pipeline configuration's history
    question: What changes have been made to a pipeline configuration?
  phrasing_ops: 8
  slug: edge-delta-servedbymcp-api
- baseURL: https://api.edgedelta.com
  baseurl_source: declared
  description: The Users API from Edge Delta — 2 operation(s) for users.
  name: Edge Delta Users API
  phrasing_intents:
  - id: postV1OrgsByOrgIdInvite
    intent: Invite a user to an organization
    question: How do I invite a new person to my Edge Delta organization?
  - id: getV1OrgsByOrgIdUsers
    intent: List users in an organization
    question: Who are the users in my organization?
  phrasing_ops: 2
  slug: edge-delta-users-api
artifact_total: 48
collections:
- collection_type: open
  name: Edge Delta Access API
  slug: open-edge-delta-access-api
- collection_type: open
  name: Edge Delta Access Add Source API
  slug: open-edge-delta-add-source-api
- collection_type: open
  name: Edge Delta Access Agent Configs API
  slug: open-edge-delta-agent-configs-api
- collection_type: open
  name: Edge Delta Access AI API
  slug: open-edge-delta-ai-api
- collection_type: open
  name: Edge Delta Access Event Search API
  slug: open-edge-delta-event-search-api
- collection_type: open
  name: Edge Delta Access Get Dashboard API
  slug: open-edge-delta-get-dashboard-api
- collection_type: open
  name: Edge Delta Access Get Dashboards API
  slug: open-edge-delta-get-dashboards-api
- collection_type: open
  name: Edge Delta Access Get Metrics API
  slug: open-edge-delta-get-metrics-api
- collection_type: open
  name: Edge Delta Access Group Members API
  slug: open-edge-delta-group-members-api
- collection_type: open
  name: Edge Delta Access Groups API
  slug: open-edge-delta-groups-api
- collection_type: open
  name: Edge Delta Access Integrations API
  slug: open-edge-delta-integrations-api
- collection_type: open
  name: Edge Delta Access Log Search API
  slug: open-edge-delta-log-search-api
- collection_type: open
  name: Edge Delta Access Lookup Tables API
  slug: open-edge-delta-lookup-tables-api
- collection_type: open
  name: Edge Delta Access Pattern Stats API
  slug: open-edge-delta-pattern-stats-api
- collection_type: open
  name: Edge Delta Access Pipeline API
  slug: open-edge-delta-pipeline-api
- collection_type: open
  name: Edge Delta Access Public API
  slug: open-edge-delta-public-api
- collection_type: open
  name: Edge Delta Access Rehydrations API
  slug: open-edge-delta-rehydrations-api
- collection_type: open
  name: Edge Delta Access ServedByMCP API
  slug: open-edge-delta-servedbymcp-api
- collection_type: open
  name: Edge Delta Access Users API
  slug: open-edge-delta-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/edge-delta/plans/edge-delta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edge-delta-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://edgedelta.com/feed.xml
- group: other
  href: https://artifacts.apis.io/edge-delta/capabilities/edge-delta-capability-edges.yml
  title: Edge Delta Business Capability Map
  type: CapabilityMap
  url: capabilities/edge-delta-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.edgedelta.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.edgedelta.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.edgedelta.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.edgedelta.com/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://docs.edgedelta.com/contact-support/
- group: company
  title: ''
  type: Blog
  url: https://edgedelta.com/company/blog/page/1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edgedelta
- group: commercial
  title: ''
  type: Pricing
  url: https://edgedelta.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://edgedelta.com/start-free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edgedelta.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgedelta.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.edgedelta.com/
- group: operate
  href: https://artifacts.apis.io/edge-delta/changelog/edge-delta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/edge-delta-changelog.yml
- group: agent
  href: https://artifacts.apis.io/edge-delta/mcp/edge-delta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/edge-delta-mcp.yml
- group: build
  href: https://artifacts.apis.io/edge-delta/cli/edge-delta-cli.yml
  title: ''
  type: CLI
  url: cli/edge-delta-cli.yml
- group: agent
  href: https://artifacts.apis.io/edge-delta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/edge-delta/packages/edge-delta-packages.yml
  title: ''
  type: Packages
  url: packages/edge-delta-packages.yml
- group: agent
  href: https://artifacts.apis.io/edge-delta/llms/edge-delta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edge-delta-llms.txt
- group: auth
  href: https://artifacts.apis.io/edge-delta/authentication/edge-delta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edge-delta-authentication.yml
- group: design
  href: https://artifacts.apis.io/edge-delta/conventions/edge-delta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edge-delta-conventions.yml
- group: design
  href: https://artifacts.apis.io/edge-delta/errors/edge-delta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edge-delta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edge-delta/lifecycle/edge-delta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edge-delta-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/edge-delta/data-model/edge-delta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edge-delta-data-model.yml
- group: other
  href: https://artifacts.apis.io/edge-delta/overlays/edge-delta-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/edge-delta-overlay.yaml
- group: design
  href: https://artifacts.apis.io/edge-delta/conformance/edge-delta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edge-delta-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.edgedelta.com/
- group: agent
  href: https://artifacts.apis.io/edge-delta/agentic-access/edge-delta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edge-delta-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/edge-delta/security/edge-delta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/edge-delta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/edge-delta/security/edge-delta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edge-delta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgedelta.com
- group: commercial
  href: https://artifacts.apis.io/edge-delta/terms/edge-delta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edge-delta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edge-delta/privacy/edge-delta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edge-delta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edge-delta/eligibility/edge-delta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edge-delta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/edge-delta/ai-preferences/edge-delta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/edge-delta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/edge-delta/data-license/edge-delta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edge-delta-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edgedelta/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edgedelta/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edgedelta/claude-code-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edgedelta/edgedelta-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edgedelta/edx
created: '2026-07-17'
description: Edge Delta is an AI-powered observability platform that pairs enterprise-grade telemetry pipelines with agentic AI Teammates for SRE, security, and DevOps teams. Its intelligent pipelines control and route logs, metrics, traces, and events from any source to any destination with in-stream reduction, shaping, and enrichment, while AI Teammates continuously analyze streaming production data to automate root cause analysis and reduce alert fatigue. Edge Delta exposes a public REST API (X-ED-API-Token auth) for managing pipeline configurations, integrations, dashboards, lookup tables, and rehydrations, plus querying logs, metrics, and events — complemented by the edx CLI, an official MCP server, a Terraform provider, and published Agent Skills.
finops:
- has_sources: true
  method: derived
  name: Edge Delta Finops
  primary_unit: subscription
  service_category: ''
  slug: edge-delta-finops
  template: false
image: https://edgedelta.com/images/edge-delta-logo.png
layout: provider
mcp_servers:
- description: Official first-party Edge Delta MCP server. Self-hosted (Docker container or stdio transport) — no vendor-hosted remote URL is published. Exposes Edge Delta pipeline management, live-capture, and proc
  name: Edge Delta MCP Server
  slug: edgedelta-mcp-server
modified: '2026-10-06'
name: Edge Delta
nav: Providers
network: true
overview: 'Edge Delta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Access API, Add Source API, Agent Configs API, and 16 more. Tagged areas include Company, Observability, Telemetry Pipelines, Logging, and Metrics.


  The Edge Delta catalog on APIs.io includes 1 Spectral governance ruleset.


  Edge Delta''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Edge Delta Plans Pricing
  plan_count: 3
  slug: edge-delta-plans-pricing
- name: Edge Delta Price Estimates
  plan_count: 0
  slug: edge-delta-price-estimates
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Edge Delta API Rules
  rule_count: 61
  severity_counts:
    error: 48
    hint: 0
    info: 5
    warn: 8
  slug: edge-delta-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.75
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 56.5
    developer_ergonomics: 72.1
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/edge-delta/edge-delta-2026-07-25T212824.png
security:
- kind: authentication
  name: Edge Delta Authentication
  slug: edge-delta-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Edge Delta Domain Security
  slug: edge-delta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Edge Delta Trust Center
  slug: edge-delta-trust-center
  summary_line: SOC 2, GDPR, CSA STAR
skill_count: 1
skills:
- name: Manage an Edge Delta pipeline configuration via the REST API
  slug: edge-delta-manage-pipeline-config
  url: https://artifacts.apis.io/edge-delta/skills/edge-delta-manage-pipeline-config.md
slug: edge-delta
tags:
- Company
- Observability
- Telemetry Pipelines
- Logging
- Metrics
- Tracing
- Monitoring
- DevOps
- SRE
- Artificial Intelligence
website: https://edgedelta.com
---
