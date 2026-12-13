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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Azure Monitor Agentic Access
  operation_count: 72
  slug: microsoft-azure-monitor-agentic-access
  summary_line: 72 operations · 33 acting
api_count: 17
apis:
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The DataCollectionRuleConfigurationMetadata API from Azure Monitor — 1 operation(s) for datacollectionruleconfigurationmetadata.
  name: Azure Monitor Data Collection Rule Configuration Metadata API
  phrasing_intents:
  - id: DataCollectionRuleConfigurationMetadata_Fetch
    intent: Get data collection rule configuration metadata
    question: What data sources and destinations can I use in a data collection rule?
  phrasing_ops: 1
  slug: microsoft-azure-monitor-datacollectionruleconfigurationmetadata-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Monitor — 1 operation(s) for operations.
  name: Azure Monitor Operations API
  phrasing_intents:
  - id: Operations_List
    intent: List Azure Monitor provider operations
    question: What operations does the Microsoft.Insights provider support?
  phrasing_ops: 1
  slug: microsoft-azure-monitor-operations-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The ScheduledQueryRules API from Azure Monitor — 3 operation(s) for scheduledqueryrules.
  name: Azure Monitor Scheduled Query Rules API
  phrasing_intents:
  - id: ScheduledQueryRules_ListBySubscription
    intent: List scheduled query rules across a subscription
    question: Which scheduled query rules exist across my whole subscription?
  - id: ScheduledQueryRules_ListByResourceGroup
    intent: List scheduled query rules in a resource group
    question: What scheduled query rules are defined in one resource group?
  - id: ScheduledQueryRules_Get
    intent: Get a scheduled query rule
    question: How do I read the definition of one scheduled query rule?
  - id: ScheduledQueryRules_CreateOrUpdate
    intent: Create or replace a scheduled query rule
    question: How do I create a scheduled query rule that runs a Log Analytics query?
  - id: ScheduledQueryRules_Update
    intent: Update a scheduled query rule
    question: How do I change the schedule or queries of an existing scheduled query rule?
  - id: ScheduledQueryRules_Delete
    intent: Delete a scheduled query rule
    question: How do I delete a scheduled query rule?
  phrasing_ops: 6
  slug: microsoft-azure-monitor-scheduledqueryrules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing action groups
  name: Azure Monitor Action Groups API
  slug: microsoft-azure-monitor-action-groups-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for querying Azure Activity Log events
  name: Azure Monitor Activity Logs API
  slug: microsoft-azure-monitor-activity-logs-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing classic metric alert rules
  name: Azure Monitor Alert Rules API
  slug: microsoft-azure-monitor-alert-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing autoscale settings
  name: Azure Monitor Autoscale Settings API
  slug: microsoft-azure-monitor-autoscale-settings-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing data collection endpoints
  name: Azure Monitor Data Collection Endpoints API
  slug: microsoft-azure-monitor-data-collection-endpoints-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing data collection rules
  name: Azure Monitor Data Collection Rules API
  slug: microsoft-azure-monitor-data-collection-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing diagnostic settings on Azure resources
  name: Azure Monitor Diagnostic Settings API
  slug: microsoft-azure-monitor-diagnostic-settings-api
- baseURL: https://api.applicationinsights.io/v1
  baseurl_source: declared
  description: Operations for retrieving Application Insights events
  name: Azure Monitor Events API
  slug: microsoft-azure-monitor-events-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for ingesting custom log data into Azure Monitor
  name: Azure Monitor Logs Ingestion API
  slug: microsoft-azure-monitor-logs-ingestion-api
- baseURL: https://api.applicationinsights.io/v1
  baseurl_source: declared
  description: Operations for retrieving Application Insights metadata
  name: Azure Monitor Metadata API
  slug: microsoft-azure-monitor-metadata-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for listing metric definitions
  name: Azure Monitor Metric Definitions API
  slug: microsoft-azure-monitor-metric-definitions-api
- baseURL: https://api.applicationinsights.io/v1
  baseurl_source: declared
  description: Operations for retrieving Application Insights metrics
  name: Azure Monitor Metrics API
  slug: microsoft-azure-monitor-metrics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for batch querying Azure Monitor metrics across multiple resources
  name: Azure Monitor Metrics Batch API
  slug: microsoft-azure-monitor-metrics-batch-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for getting predictive autoscale metrics
  name: Azure Monitor Predictive Metrics API
  slug: microsoft-azure-monitor-predictive-metrics-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing Azure Monitor Private Link Scopes
  name: Azure Monitor Private Link Scopes API
  slug: microsoft-azure-monitor-private-link-scopes-api
- baseURL: https://api.applicationinsights.io/v1
  baseurl_source: declared
  description: Operations for querying Application Insights telemetry data
  name: Azure Monitor Query API
  slug: microsoft-azure-monitor-query-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing scheduled query-based alert rules
  name: Azure Monitor Scheduled Query Rules API
  slug: microsoft-azure-monitor-scheduled-query-rules-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for managing scoped resources within a Private Link Scope
  name: Azure Monitor Scoped Resources API
  slug: microsoft-azure-monitor-scoped-resources-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: Operations for sending and retrieving test notifications
  name: Azure Monitor Test Notifications API
  slug: microsoft-azure-monitor-test-notifications-api
arazzos:
- description: Create an action group, read it back, and send a test notification to validate its receivers.
  name: Azure Monitor Action Group Lifecycle
  slug: microsoft-azure-monitor-action-group-lifecycle-workflow
- description: Read an action group, then re-enable a receiver that had been unsubscribed.
  name: Azure Monitor Action Group Receiver Recovery
  slug: microsoft-azure-monitor-action-group-receiver-recovery-workflow
- description: Create an action group, attach it to a new classic metric alert rule, and confirm the rule.
  name: Azure Monitor Action Group With Metric Alert
  slug: microsoft-azure-monitor-action-group-with-metric-alert-workflow
- description: Pull recent Activity Log events for a subscription, then drill into a resource's metric definitions and values.
  name: Azure Monitor Activity Log To Metrics
  slug: microsoft-azure-monitor-activity-log-to-metrics-workflow
- description: List classic alert rules in a resource group, branch on whether any exist, then inspect and re-tag the first rule.
  name: Azure Monitor Alert Rule Audit
  slug: microsoft-azure-monitor-alert-rule-audit-workflow
- description: List autoscale settings in a resource group, branch on whether any exist, then inspect and disable a named setting.
  name: Azure Monitor Autoscale Inventory And Reconfigure
  slug: microsoft-azure-monitor-autoscale-inventory-reconfigure-workflow
- description: Create an autoscale setting with a CPU-driven scale rule, confirm it, and pull its predictive metrics.
  name: Azure Monitor Autoscale Setting Provision
  slug: microsoft-azure-monitor-autoscale-setting-provision-workflow
- description: Resolve a resource's metric definitions, then batch-query the same metric across many resources at once.
  name: Azure Monitor Batch Metrics Query
  slug: microsoft-azure-monitor-batch-metrics-query-workflow
- description: Inventory existing diagnostic settings on a resource, route its logs and metrics to a destination, and confirm.
  name: Azure Monitor Diagnostic Setting Provision
  slug: microsoft-azure-monitor-diagnostic-setting-provision-workflow
- description: Discover the metric definitions available for a resource and then pull the metric values for them.
  name: Azure Monitor Resource Metrics Explorer
  slug: microsoft-azure-monitor-resource-metrics-explorer-workflow
artifact_total: 210
collections:
- collection_type: postman
  name: Azure Monitor Action Groups API
  slug: postman-azure-monitor-action-groups
- collection_type: postman
  name: Azure Monitor Activity Log API
  slug: postman-azure-monitor-activity-log
- collection_type: postman
  name: Azure Monitor Alerts API
  slug: postman-azure-monitor-alerts
- collection_type: postman
  name: Azure Monitor Azure Application Insights API
  slug: postman-azure-monitor-application-insights
- collection_type: postman
  name: Azure Monitor Autoscale API
  slug: postman-azure-monitor-autoscale
- collection_type: postman
  name: Azure Monitor Data Collection Endpoints API
  slug: postman-azure-monitor-data-collection-endpoints
- collection_type: postman
  name: Azure Monitor Data Collection Rules API
  slug: postman-azure-monitor-data-collection-rules
- collection_type: postman
  name: Azure Monitor Diagnostic Settings API
  slug: postman-azure-monitor-diagnostic-settings
- collection_type: postman
  name: Azure Monitor Logs Ingestion API
  slug: postman-azure-monitor-logs-ingestion
- collection_type: postman
  name: Azure Monitor Logs API
  slug: postman-azure-monitor-logs
- collection_type: postman
  name: Azure Monitor Metric Definitions API
  slug: postman-azure-monitor-metric-definitions
- collection_type: postman
  name: Azure Monitor Metrics Batch API
  slug: postman-azure-monitor-metrics-batch
- collection_type: postman
  name: Azure Monitor Metrics API
  slug: postman-azure-monitor-metrics
- collection_type: postman
  name: Azure Monitor Private Link Scopes API
  slug: postman-azure-monitor-private-link-scopes
- collection_type: postman
  name: Azure Monitor Scheduled Query Rules API
  slug: postman-azure-monitor-scheduled-query-rules
- collection_type: open
  name: Azure Monitor Action Groups API
  slug: open-azure-monitor-action-groups
- collection_type: open
  name: Azure Monitor Activity Log API
  slug: open-azure-monitor-activity-log
- collection_type: open
  name: Azure Monitor Alerts API
  slug: open-azure-monitor-alerts
- collection_type: open
  name: Azure Monitor Azure Application Insights API
  slug: open-azure-monitor-application-insights
- collection_type: open
  name: Azure Monitor Autoscale API
  slug: open-azure-monitor-autoscale
- collection_type: open
  name: Azure Monitor Data Collection Endpoints API
  slug: open-azure-monitor-data-collection-endpoints
- collection_type: open
  name: Azure Monitor Data Collection Rules API
  slug: open-azure-monitor-data-collection-rules
- collection_type: open
  name: Azure Monitor Diagnostic Settings API
  slug: open-azure-monitor-diagnostic-settings
- collection_type: open
  name: Azure Monitor Logs Ingestion API
  slug: open-azure-monitor-logs-ingestion
- collection_type: open
  name: Azure Monitor Logs API
  slug: open-azure-monitor-logs
- collection_type: open
  name: Azure Monitor Metric Definitions API
  slug: open-azure-monitor-metric-definitions
- collection_type: open
  name: Azure Monitor Metrics Batch API
  slug: open-azure-monitor-metrics-batch
- collection_type: open
  name: Azure Monitor Metrics API
  slug: open-azure-monitor-metrics
- collection_type: open
  name: Azure Monitor Private Link Scopes API
  slug: open-azure-monitor-private-link-scopes
- collection_type: open
  name: Azure Monitor Scheduled Query Rules API
  slug: open-azure-monitor-scheduled-query-rules
- collection_type: open
  name: Azure Monitor Action Groups API
  slug: open-microsoft-azure-monitor-action-groups-api
- collection_type: open
  name: Azure Monitor Action Groups Activity Logs API
  slug: open-microsoft-azure-monitor-activity-logs-api
- collection_type: open
  name: Azure Monitor Action Groups Alert Rules API
  slug: open-microsoft-azure-monitor-alert-rules-api
- collection_type: open
  name: Azure Monitor Action Groups Autoscale Settings API
  slug: open-microsoft-azure-monitor-autoscale-settings-api
- collection_type: open
  name: Azure Monitor Action Groups Data Collection Endpoints API
  slug: open-microsoft-azure-monitor-data-collection-endpoints-api
- collection_type: open
  name: Azure Monitor Action Groups Data Collection Rules API
  slug: open-microsoft-azure-monitor-data-collection-rules-api
- collection_type: open
  name: Azure Monitor Action Groups Diagnostic Settings API
  slug: open-microsoft-azure-monitor-diagnostic-settings-api
- collection_type: open
  name: Azure Monitor Action Groups Events API
  slug: open-microsoft-azure-monitor-events-api
- collection_type: open
  name: Azure Monitor Action Groups Logs Ingestion API
  slug: open-microsoft-azure-monitor-logs-ingestion-api
- collection_type: open
  name: Azure Monitor Action Groups Metadata API
  slug: open-microsoft-azure-monitor-metadata-api
- collection_type: open
  name: Azure Monitor Action Groups Metric Definitions API
  slug: open-microsoft-azure-monitor-metric-definitions-api
- collection_type: open
  name: Azure Monitor Action Groups Metrics API
  slug: open-microsoft-azure-monitor-metrics-api
- collection_type: open
  name: Azure Monitor Action Groups Metrics Batch API
  slug: open-microsoft-azure-monitor-metrics-batch-api
- collection_type: open
  name: Azure Monitor Action Groups Predictive Metrics API
  slug: open-microsoft-azure-monitor-predictive-metrics-api
- collection_type: open
  name: Azure Monitor Action Groups Private Link Scopes API
  slug: open-microsoft-azure-monitor-private-link-scopes-api
- collection_type: open
  name: Azure Monitor Action Groups Query API
  slug: open-microsoft-azure-monitor-query-api
- collection_type: open
  name: Azure Monitor Action Groups Scheduled Query Rules API
  slug: open-microsoft-azure-monitor-scheduled-query-rules-api
- collection_type: open
  name: Azure Monitor Action Groups Scoped Resources API
  slug: open-microsoft-azure-monitor-scoped-resources-api
- collection_type: open
  name: Azure Monitor Action Groups Test Notifications API
  slug: open-microsoft-azure-monitor-test-notifications-api
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-monitor/well-known/microsoft-azure-monitor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-monitor-well-known.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/rules/microsoft-azure-monitor-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-monitor-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/rules/microsoft-azure-monitor-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-monitor-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/json-ld/microsoft-azure-monitor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-monitor-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/vocabulary/microsoft-azure-monitor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-monitor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/data-model/microsoft-azure-monitor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-monitor-data-model.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-monitor/changelog/microsoft-azure-monitor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-monitor-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/conventions/microsoft-azure-monitor-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microsoft-azure-monitor-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/conventions/microsoft-azure-monitor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-monitor-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/whats-new
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/lifecycle/microsoft-azure-monitor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-monitor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/errors/microsoft-azure-monitor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-monitor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/conformance/microsoft-azure-monitor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-monitor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-monitor/llms/microsoft-azure-monitor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-monitor-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-azure-monitor/mcp/microsoft-azure-monitor-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-azure-monitor-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-monitor/mcp/microsoft-azure-monitor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-azure-monitor-mcp.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-monitor/well-known/microsoft-azure-monitor-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-monitor-www-security.txt
- group: other
  href: https://artifacts.apis.io/microsoft-azure-monitor/hosts/microsoft-azure-monitor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-monitor-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-monitor/integrations/microsoft-azure-monitor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-azure-monitor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-monitor/vendors/microsoft-azure-monitor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-monitor-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-monitor/packages/microsoft-azure-monitor-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-monitor-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-monitor/plans/microsoft-azure-monitor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-monitor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-monitor/rate-limits/microsoft-azure-monitor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-monitor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-monitor/finops/microsoft-azure-monitor-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-monitor-finops.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-monitor/capabilities/microsoft-azure-monitor-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-azure-monitor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-monitor/agentic-access/microsoft-azure-monitor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-monitor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-monitor/security/microsoft-azure-monitor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-monitor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-monitor/authentication/microsoft-azure-monitor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-monitor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-monitor/scopes/microsoft-azure-monitor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-monitor-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-monitor/overview
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-action-group-lifecycle-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-action-group-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-action-group-receiver-recovery-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-action-group-receiver-recovery-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-action-group-with-metric-alert-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-action-group-with-metric-alert-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-activity-log-to-metrics-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-activity-log-to-metrics-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-alert-rule-audit-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-alert-rule-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-autoscale-inventory-reconfigure-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-autoscale-inventory-reconfigure-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-autoscale-setting-provision-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-autoscale-setting-provision-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-batch-metrics-query-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-batch-metrics-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-diagnostic-setting-provision-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-diagnostic-setting-provision-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/arazzo/microsoft-azure-monitor-resource-metrics-explorer-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/microsoft-azure-monitor-resource-metrics-explorer-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/overview
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/logs/api/access-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/whats-new
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/azure-monitor/app/platforms
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/monitor/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://azure.microsoft.com/en-us/explore/trusted-cloud/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: operate
  title: ''
  type: Community
  url: https://techcommunity.microsoft.com/t5/azure-monitor/bd-p/AzureMonitor
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/monitor
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: design
  href: https://artifacts.apis.io/microsoft-azure-monitor/json-ld/azure-monitor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azure-monitor-context.jsonld
- group: other
  href: https://artifacts.apis.io/microsoft-azure-monitor/privacy/microsoft-azure-monitor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-azure-monitor-privacy-policy.yml
created: '2024'
description: Azure Monitor helps you maximize the availability and performance of your applications and services. It delivers a comprehensive solution for collecting, analyzing, and acting on telemetry from your cloud and on-premises environments.
finops:
- has_sources: true
  method: derived
  name: Azure Monitor Finops
  primary_unit: gb
  service_category: ''
  slug: microsoft-azure-monitor-finops
  template: false
image: https://azure.microsoft.com/svghandler/monitor/
json_schemas:
- name: Azure Monitor Action Group
  property_count: 6
  slug: azure-monitor-action-group
- name: Azure Monitor Activity Log Event
  property_count: 24
  slug: azure-monitor-activity-log-event
- name: Azure Monitor Alert Rule
  property_count: 6
  slug: azure-monitor-alert-rule
- name: Azure Monitor Autoscale Setting
  property_count: 6
  slug: azure-monitor-autoscale-setting
- name: Azure Monitor Data Collection Rule
  property_count: 7
  slug: azure-monitor-data-collection-rule
- name: Azure Monitor Diagnostic Setting
  property_count: 4
  slug: azure-monitor-diagnostic-setting
- name: Azure Monitor Log Query
  property_count: 2
  slug: azure-monitor-log-query
- name: Azure Monitor Metric Definition
  property_count: 13
  slug: azure-monitor-metric-definition
- name: Azure Monitor Metric
  property_count: 8
  slug: azure-monitor-metric
- name: ActionGroup
  property_count: 13
  slug: microsoft-azure-monitor-actiongroup
- name: ActionGroupList
  property_count: 2
  slug: microsoft-azure-monitor-actiongrouplist
- name: ActionGroupPatchBody
  property_count: 2
  slug: microsoft-azure-monitor-actiongrouppatchbody
- name: ActionGroupResource
  property_count: 6
  slug: microsoft-azure-monitor-actiongroupresource
- name: Actions
  property_count: 2
  slug: microsoft-azure-monitor-actions
- name: AlertRule
  property_count: 7
  slug: microsoft-azure-monitor-alertrule
- name: AlertRuleResource
  property_count: 6
  slug: microsoft-azure-monitor-alertruleresource
- name: AlertRuleResourceCollection
  property_count: 1
  slug: microsoft-azure-monitor-alertruleresourcecollection
- name: AlertRuleResourcePatch
  property_count: 2
  slug: microsoft-azure-monitor-alertruleresourcepatch
- name: ArmRoleReceiver
  property_count: 3
  slug: microsoft-azure-monitor-armrolereceiver
- name: AutomationRunbookReceiver
  property_count: 7
  slug: microsoft-azure-monitor-automationrunbookreceiver
- name: AutoscaleNotification
  property_count: 3
  slug: microsoft-azure-monitor-autoscalenotification
- name: AutoscaleProfile
  property_count: 5
  slug: microsoft-azure-monitor-autoscaleprofile
- name: AutoscaleSetting
  property_count: 7
  slug: microsoft-azure-monitor-autoscalesetting
- name: AutoscaleSettingResource
  property_count: 6
  slug: microsoft-azure-monitor-autoscalesettingresource
- name: AutoscaleSettingResourceCollection
  property_count: 2
  slug: microsoft-azure-monitor-autoscalesettingresourcecollection
- name: AutoscaleSettingResourcePatch
  property_count: 2
  slug: microsoft-azure-monitor-autoscalesettingresourcepatch
- name: AzureAppPushReceiver
  property_count: 2
  slug: microsoft-azure-monitor-azureapppushreceiver
- name: AzureFunctionReceiver
  property_count: 5
  slug: microsoft-azure-monitor-azurefunctionreceiver
- name: AzureMonitorPrivateLinkScope
  property_count: 7
  slug: microsoft-azure-monitor-azuremonitorprivatelinkscope
- name: AzureMonitorPrivateLinkScopeListResult
  property_count: 2
  slug: microsoft-azure-monitor-azuremonitorprivatelinkscopelistresult
- name: AzureMonitorPrivateLinkScopeProperties
  property_count: 3
  slug: microsoft-azure-monitor-azuremonitorprivatelinkscopeproperties
- name: Column
  property_count: 2
  slug: microsoft-azure-monitor-column
- name: Condition
  property_count: 9
  slug: microsoft-azure-monitor-condition
- name: DataCollectionRuleConfigurationMetadataRequest
  property_count: 3
  slug: microsoft-azure-monitor-data-collection-rule-configuration-metadata-request
- name: DataCollectionRuleConfigurationMetadataResponse
  property_count: 1
  slug: microsoft-azure-monitor-data-collection-rule-configuration-metadata-response
- name: DataCollectionEndpoint
  property_count: 10
  slug: microsoft-azure-monitor-datacollectionendpoint
- name: DataCollectionEndpointResource
  property_count: 9
  slug: microsoft-azure-monitor-datacollectionendpointresource
- name: DataCollectionEndpointResourceListResult
  property_count: 2
  slug: microsoft-azure-monitor-datacollectionendpointresourcelistresult
- name: DataCollectionRule
  property_count: 8
  slug: microsoft-azure-monitor-datacollectionrule
- name: DataCollectionRuleResource
  property_count: 9
  slug: microsoft-azure-monitor-datacollectionruleresource
- name: DataCollectionRuleResourceListResult
  property_count: 2
  slug: microsoft-azure-monitor-datacollectionruleresourcelistresult
- name: DataFlow
  property_count: 5
  slug: microsoft-azure-monitor-dataflow
- name: DataSources
  property_count: 5
  slug: microsoft-azure-monitor-datasources
- name: Destinations
  property_count: 7
  slug: microsoft-azure-monitor-destinations
- name: DiagnosticSettings
  property_count: 9
  slug: microsoft-azure-monitor-diagnosticsettings
- name: DiagnosticSettingsResource
  property_count: 5
  slug: microsoft-azure-monitor-diagnosticsettingsresource
- name: DiagnosticSettingsResourceCollection
  property_count: 1
  slug: microsoft-azure-monitor-diagnosticsettingsresourcecollection
- name: Dimension
  property_count: 3
  slug: microsoft-azure-monitor-dimension
- name: EmailReceiver
  property_count: 4
  slug: microsoft-azure-monitor-emailreceiver
- name: EnableRequest
  property_count: 1
  slug: microsoft-azure-monitor-enablerequest
- name: ErrorResponse
  property_count: 2
  slug: microsoft-azure-monitor-errorresponse
- name: EventData
  property_count: 24
  slug: microsoft-azure-monitor-eventdata
- name: EventDataCollection
  property_count: 2
  slug: microsoft-azure-monitor-eventdatacollection
- name: EventHubReceiver
  property_count: 6
  slug: microsoft-azure-monitor-eventhubreceiver
- name: EventsResultData
  property_count: 10
  slug: microsoft-azure-monitor-eventsresultdata
- name: EventsResults
  property_count: 4
  slug: microsoft-azure-monitor-eventsresults
- name: ItsmReceiver
  property_count: 5
  slug: microsoft-azure-monitor-itsmreceiver
- name: LocalizableString
  property_count: 2
  slug: microsoft-azure-monitor-localizablestring
- name: LogicAppReceiver
  property_count: 4
  slug: microsoft-azure-monitor-logicappreceiver
- name: LogSettings
  property_count: 4
  slug: microsoft-azure-monitor-logsettings
- name: ManagedServiceIdentity
  property_count: 4
  slug: microsoft-azure-monitor-managedserviceidentity
- name: MetadataFunction
  property_count: 4
  slug: microsoft-azure-monitor-metadatafunction
- name: MetadataResults
  property_count: 2
  slug: microsoft-azure-monitor-metadataresults
- name: MetadataTable
  property_count: 4
  slug: microsoft-azure-monitor-metadatatable
- name: MetadataValue
  property_count: 2
  slug: microsoft-azure-monitor-metadatavalue
- name: Metric
  property_count: 6
  slug: microsoft-azure-monitor-metric
- name: MetricAvailability
  property_count: 2
  slug: microsoft-azure-monitor-metricavailability
- name: MetricDefinition
  property_count: 13
  slug: microsoft-azure-monitor-metricdefinition
- name: MetricDefinitionCollection
  property_count: 1
  slug: microsoft-azure-monitor-metricdefinitioncollection
- name: MetricResultsResponse
  property_count: 7
  slug: microsoft-azure-monitor-metricresultsresponse
- name: MetricsBatchRequest
  property_count: 1
  slug: microsoft-azure-monitor-metricsbatchrequest
- name: MetricsBatchResponse
  property_count: 1
  slug: microsoft-azure-monitor-metricsbatchresponse
- name: MetricSettings
  property_count: 4
  slug: microsoft-azure-monitor-metricsettings
- name: MetricsPostBody
  property_count: 2
  slug: microsoft-azure-monitor-metricspostbody
- name: MetricsResponse
  property_count: 6
  slug: microsoft-azure-monitor-metricsresponse
- name: MetricsResult
  property_count: 1
  slug: microsoft-azure-monitor-metricsresult
- name: MetricTrigger
  property_count: 12
  slug: microsoft-azure-monitor-metrictrigger
- name: MetricUnit
  property_count: 0
  slug: microsoft-azure-monitor-metricunit
- name: MetricValue
  property_count: 6
  slug: microsoft-azure-monitor-metricvalue
- name: NotificationRequestBody
  property_count: 6
  slug: microsoft-azure-monitor-notificationrequestbody
- name: OperationListResult
  property_count: 2
  slug: microsoft-azure-monitor-operation-list-result
- name: PredictiveAutoscalePolicy
  property_count: 2
  slug: microsoft-azure-monitor-predictiveautoscalepolicy
- name: PredictiveResponse
  property_count: 5
  slug: microsoft-azure-monitor-predictiveresponse
- name: QueryBody
  property_count: 3
  slug: microsoft-azure-monitor-querybody
- name: QueryResults
  property_count: 1
  slug: microsoft-azure-monitor-queryresults
- name: Recurrence
  property_count: 2
  slug: microsoft-azure-monitor-recurrence
- name: RecurrentSchedule
  property_count: 4
  slug: microsoft-azure-monitor-recurrentschedule
- name: ResourceForUpdate
  property_count: 2
  slug: microsoft-azure-monitor-resourceforupdate
- name: RetentionPolicy
  property_count: 2
  slug: microsoft-azure-monitor-retentionpolicy
- name: RuleAction
  property_count: 1
  slug: microsoft-azure-monitor-ruleaction
- name: RuleCondition
  property_count: 2
  slug: microsoft-azure-monitor-rulecondition
- name: RuleDataSource
  property_count: 5
  slug: microsoft-azure-monitor-ruledatasource
- name: ScaleAction
  property_count: 4
  slug: microsoft-azure-monitor-scaleaction
- name: ScaleCapacity
  property_count: 3
  slug: microsoft-azure-monitor-scalecapacity
- name: ScaleRule
  property_count: 2
  slug: microsoft-azure-monitor-scalerule
- name: ScaleRuleMetricDimension
  property_count: 3
  slug: microsoft-azure-monitor-scalerulemetricdimension
- name: ScheduledQueryRuleResourceCollection
  property_count: 2
  slug: microsoft-azure-monitor-scheduled-query-rule-resource-collection
- name: ScheduledQueryRuleResourcePatch
  property_count: 3
  slug: microsoft-azure-monitor-scheduled-query-rule-resource-patch
- name: ScheduledQueryRuleResource
  property_count: 10
  slug: microsoft-azure-monitor-scheduled-query-rule-resource
- name: ScheduledQueryRuleCriteria
  property_count: 1
  slug: microsoft-azure-monitor-scheduledqueryrulecriteria
- name: ScheduledQueryRuleProperties
  property_count: 18
  slug: microsoft-azure-monitor-scheduledqueryruleproperties
- name: ScheduledQueryRuleResource
  property_count: 9
  slug: microsoft-azure-monitor-scheduledqueryruleresource
- name: ScheduledQueryRuleResourceCollection
  property_count: 2
  slug: microsoft-azure-monitor-scheduledqueryruleresourcecollection
- name: ScheduledQueryRuleResourcePatch
  property_count: 2
  slug: microsoft-azure-monitor-scheduledqueryruleresourcepatch
- name: ScopedResource
  property_count: 5
  slug: microsoft-azure-monitor-scopedresource
- name: ScopedResourceListResult
  property_count: 2
  slug: microsoft-azure-monitor-scopedresourcelistresult
- name: SmsReceiver
  property_count: 4
  slug: microsoft-azure-monitor-smsreceiver
- name: SubscriptionScopeMetricsRequestBody
  property_count: 12
  slug: microsoft-azure-monitor-subscriptionscopemetricsrequestbody
- name: SystemData
  property_count: 6
  slug: microsoft-azure-monitor-systemdata
- name: Table
  property_count: 3
  slug: microsoft-azure-monitor-table
- name: TagsResource
  property_count: 1
  slug: microsoft-azure-monitor-tagsresource
- name: TestNotificationDetailsResponse
  property_count: 4
  slug: microsoft-azure-monitor-testnotificationdetailsresponse
- name: TimeSeriesElement
  property_count: 2
  slug: microsoft-azure-monitor-timeserieselement
- name: TimeWindow
  property_count: 3
  slug: microsoft-azure-monitor-timewindow
- name: VoiceReceiver
  property_count: 3
  slug: microsoft-azure-monitor-voicereceiver
- name: WebhookReceiver
  property_count: 7
  slug: microsoft-azure-monitor-webhookreceiver
json_structures:
- name: Azure Monitor Structure
  property_count: 0
  slug: microsoft-azure-monitor-structure
jsonld:
- class_count: 0
  name: Azure Monitor Context
  property_count: 13
  slug: azure-monitor-context
- class_count: 105
  name: Microsoft Azure Monitor Context
  property_count: 255
  slug: microsoft-azure-monitor-context
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 22 tools listed.
  name: Azure MCP Server - Azure Monitor tools
  slug: azure-mcp-server---azure-monitor-tools
modified: '2026-05-19'
name: Azure Monitor
nav: Providers
network: true
overview: 'Azure Monitor publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Data Collection Rule Configuration Metadata API, Operations API, Scheduled Query Rules API, and 19 more. Tagged areas include Application Insights, Cloud, Logs, Metrics, and Monitoring.


  The Azure Monitor catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Azure Monitor''s developer surface includes changelog, engineering blog, authentication, developer portal, documentation, getting-started guide, pricing, and 53 more developer resources.'
plans:
- name: Azure Monitor Plans Pricing
  plan_count: 4
  slug: microsoft-azure-monitor-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 8
  name: Azure Monitor Rate Limits
  slug: microsoft-azure-monitor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Azure Monitor — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-azure-monitor-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Azure Monitor API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 1
  slug: microsoft-azure-monitor-rules
scopes:
- name: Azure Monitor Scopes
  scope_count: 4
  slug: microsoft-azure-monitor-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.86
  coverage:
    artifact_dirs: 40
    catalog_earned: 83.8
    catalog_earned_first_party: 12.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 64.0
    discoverability: 86.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 13.6
      total: 22
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-monitor/microsoft-azure-monitor-2026-06-20T185425.png
security:
- kind: authentication
  name: Azure Monitor Authentication
  slug: microsoft-azure-monitor-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Azure Monitor Domain Security
  slug: microsoft-azure-monitor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: microsoft-azure-monitor
tags:
- Application Insights
- Cloud
- Logs
- Metrics
- Monitoring
- Observability
website: https://azure.microsoft.com/en-us/products/monitor
---
