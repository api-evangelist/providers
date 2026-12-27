---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Mezmo Agentic Access
  operation_count: 51
  slug: mezmo-agentic-access
  summary_line: 51 operations · 31 acting
api_count: 8
apis:
- description: Open-source Rust log collection agent (logdna-agent-v2). Tails files, journald, and Kubernetes pod logs and ships to Mezmo's ingestion endpoint. MIT-licensed.
  name: Mezmo Agent (logdna-agent-v2)
  slug: mezmo-agent
- description: 'Mezmo''s open-source agentic orchestration framework. Apache 2.0 Rust framework for composing AI agents from declarative TOML config, with MCP tool integration, RAG pipelines (Qdrant, Bedrock KB), and '
  name: AURA Agent Framework
  slug: mezmo-aura
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Classification API from Mezmo — 3 operation(s) for classification.
  name: Mezmo Classification API
  slug: mezmo-classification-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Deployments API from Mezmo — 2 operation(s) for deployments.
  name: Mezmo Deployments API
  slug: mezmo-deployments-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Destinations API from Mezmo — 2 operation(s) for destinations.
  name: Mezmo Destinations API
  slug: mezmo-destinations-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The EdgeClients API from Mezmo — 2 operation(s) for edgeclients.
  name: Mezmo EdgeClients API
  slug: mezmo-edgeclients-api
- baseURL: https://api.mezmo.com
  baseurl_source: spec
  description: The Exclusions API from Mezmo — 2 operation(s) for exclusions.
  name: Mezmo Exclusions API
  slug: mezmo-exclusions-api
- baseURL: https://api.mezmo.com
  baseurl_source: spec
  description: Historical log export
  name: Mezmo Export API
  slug: mezmo-export-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Heartbeats API from Mezmo — 1 operation(s) for heartbeats.
  name: Mezmo Heartbeats API
  slug: mezmo-heartbeats-api
- baseURL: https://api.mezmo.com
  baseurl_source: spec
  description: The Metrics API from Mezmo — 1 operation(s) for metrics.
  name: Mezmo Metrics API
  slug: mezmo-metrics-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Pipelines API from Mezmo — 3 operation(s) for pipelines.
  name: Mezmo Pipelines API
  slug: mezmo-pipelines-api
- baseURL: https://api.mezmo.com
  baseurl_source: spec
  description: Preset alert configuration
  name: Mezmo PresetAlerts API
  slug: mezmo-presetalerts-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Processors API from Mezmo — 2 operation(s) for processors.
  name: Mezmo Processors API
  slug: mezmo-processors-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Sources API from Mezmo — 2 operation(s) for sources.
  name: Mezmo Sources API
  slug: mezmo-sources-api
- baseURL: https://api.mezmo.com
  baseurl_source: spec
  description: The Suspension API from Mezmo — 4 operation(s) for suspension.
  name: Mezmo Suspension API
  slug: mezmo-suspension-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: spec
  description: The Tasks API from Mezmo — 2 operation(s) for tasks.
  name: Mezmo Tasks API
  slug: mezmo-tasks-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Access token management endpoints
  name: Mezmo Access Token API
  slug: mezmo-access-token-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Platform account endpoints
  name: Mezmo Account API
  slug: mezmo-account-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: API to control alerts on pipelines
  name: Mezmo Alerting API
  slug: mezmo-alerting-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: '>*Authentication*: You can find instructions on authentication [here](/log-analysis-api/ref#authentication). The LogDNA Archiving API enables you to programmatically configure your archiving instances'
  name: Mezmo Archiving API
  slug: mezmo-archiving-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: '>*Authentication*: You can find instructions on authentication [here](/log-analysis-api/ref#authentication). The LogDNA''s API''s Board endpoints are used to create, get, list, and delete boards.'
  name: Mezmo Board API
  slug: mezmo-board-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: '>*Authentication*: You can find instructions on authentication [here](/log-analysis-api/ref#authentication). The LogDNA API''s Configuration endpoints are used to create, update, and delete views, aler'
  name: Mezmo Configuration API
  slug: mezmo-configuration-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: API for classifying and profiling data
  name: Mezmo Data Classification & Profiling API
  slug: mezmo-data-classification-profiling-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: User routes that are available to use with local Edge instances
  name: Mezmo Edge - Local Deploy API
  slug: mezmo-edge-local-deploy-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Routes for management enterprise level resources
  name: Mezmo Enterprise API
  slug: mezmo-enterprise-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Legacy enterprise management endpoints, superseded by the Enterprise API.
  name: Mezmo Enterprise v1 API
  slug: mezmo-enterprise-v1-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Manage log groups that scope which data is accessible to members in that group.
  name: Mezmo Groups API
  slug: mezmo-groups-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Change or read state of pipeline (incident mode on/off)
  name: Mezmo Incident Mode API
  slug: mezmo-incident-mode-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Configure alerts that fire when the log index rate crosses a threshold.
  name: Mezmo Index Rate Alert API
  slug: mezmo-index-rate-alert-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Ingestion API
  name: Mezmo Ingestion API
  slug: mezmo-ingestion-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Routes related to AI investigations
  name: Mezmo Investigation API
  slug: mezmo-investigation-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Create and manage ingestion and service keys for an account.
  name: Mezmo Keys API
  slug: mezmo-keys-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: CRUD operations for log volume reduction
  name: Mezmo Log Volume Reduction API
  slug: mezmo-log-volume-reduction-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Manage organization members, their roles, and RBAC group assignments.
  name: Mezmo Members API
  slug: mezmo-members-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Manage custom log parsing templates.
  name: Mezmo Parsing Template API
  slug: mezmo-parsing-template-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Manage account-wide pipeline settings and control pipeline processing.
  name: Mezmo Pipeline API
  slug: mezmo-pipeline-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Export pipeline to terraform
  name: Mezmo Pipeline Export API
  slug: mezmo-pipeline-export-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: CRUD Operations for pipeline
  name: Mezmo Pipeline Management API
  slug: mezmo-pipeline-management-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: CRUD operations for sources, processors, and destinations
  name: Mezmo Pipeline Nodes API
  slug: mezmo-pipeline-nodes-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: CRUD operations for Processor Groups
  name: Mezmo Processor Groups API
  slug: mezmo-processor-groups-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Role and permission management
  name: Mezmo Role API
  slug: mezmo-role-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Create samples of data and run them through a simulated pipeline without affecting your published pipeline
  name: Mezmo Sampling and Simulation API
  slug: mezmo-sampling-and-simulation-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Create and manage custom UI layouts for display on large format screens.
  name: Mezmo Screens API
  slug: mezmo-screens-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Service account management
  name: Mezmo Service Account API
  slug: mezmo-service-account-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: Create and manage sources for use across multiple pipelines
  name: Mezmo Shared Sources API
  slug: mezmo-shared-sources-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: '>*Authentication*: You can find instructions on authentication [here](/log-analysis-api/ref#authentication). The LogDNA Start/Stop Ingestion API allows users to programmatically manage their data inge'
  name: Mezmo Suspensions API
  slug: mezmo-suspensions-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: '>*Authentication*: You can find instructions on authentication [here](/log-analysis-api/ref#authentication). The Usage API provides endpoints for retrieving aggregated usage information for applicatio'
  name: Mezmo Usage v1 API
  slug: mezmo-usage-v1-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: '>*Authentication*: You can find instructions on authentication [here](/log-analysis-api/ref#authentication). The Usage API provides endpoints for retrieving aggregated usage information for applicatio'
  name: Mezmo Usage v2 API
  slug: mezmo-usage-v2-api
- baseURL: https://api.mezmo.com
  baseurl_source: declared
  description: User and access control management
  name: Mezmo User API
  slug: mezmo-user-api
- baseURL: https://api.mezmo.com/v3
  baseurl_source: declared
  description: The Audit Events API from Mezmo, for audit events.
  name: Mezmo Audit Events API
  slug: mezmo-audit-events-api
- baseURL: https://logs.mezmo.com
  baseurl_source: declared
  description: Log line ingestion
  name: Mezmo Logs API
  slug: mezmo-logs-api
artifact_total: 160
asyncapis:
- description: ''
  name: Mezmo Webhooks
  slug: mezmo-webhooks
collections:
- collection_type: postman
  name: Mezmo Alerts Archiving API
  slug: postman-mezmo-archiving-api
- collection_type: postman
  name: Mezmo Alerts Archiving AuditEvents API
  slug: postman-mezmo-auditevents-api
- collection_type: postman
  name: Mezmo Alerts Archiving Classification API
  slug: postman-mezmo-classification-api
- collection_type: postman
  name: Mezmo Alerts Archiving Deployments API
  slug: postman-mezmo-deployments-api
- collection_type: postman
  name: Mezmo Alerts Archiving Destinations API
  slug: postman-mezmo-destinations-api
- collection_type: postman
  name: Mezmo Alerts Archiving EdgeClients API
  slug: postman-mezmo-edgeclients-api
- collection_type: postman
  name: Mezmo Alerts Archiving Exclusions API
  slug: postman-mezmo-exclusions-api
- collection_type: postman
  name: Mezmo Alerts Archiving Export API
  slug: postman-mezmo-export-api
- collection_type: postman
  name: Mezmo Alerts Archiving Heartbeats API
  slug: postman-mezmo-heartbeats-api
- collection_type: postman
  name: Mezmo Alerts Archiving Logs API
  slug: postman-mezmo-logs-api
- collection_type: postman
  name: Mezmo Alerts Archiving Metrics API
  slug: postman-mezmo-metrics-api
- collection_type: postman
  name: Mezmo Alerts Archiving Pipelines API
  slug: postman-mezmo-pipelines-api
- collection_type: postman
  name: Mezmo Alerts Archiving PresetAlerts API
  slug: postman-mezmo-presetalerts-api
- collection_type: postman
  name: Mezmo Alerts Archiving Processors API
  slug: postman-mezmo-processors-api
- collection_type: postman
  name: Mezmo Alerts Archiving Sources API
  slug: postman-mezmo-sources-api
- collection_type: postman
  name: Mezmo Alerts Archiving Suspension API
  slug: postman-mezmo-suspension-api
- collection_type: postman
  name: Mezmo Alerts Archiving Tasks API
  slug: postman-mezmo-tasks-api
- collection_type: postman
  name: Mezmo Alerts Archiving Usage API
  slug: postman-mezmo-usage-api
- collection_type: postman
  name: Mezmo Alerts Archiving Views API
  slug: postman-mezmo-views-api
- collection_type: open
  name: Mezmo Alerts API
  slug: open-mezmo-alerts-api
- collection_type: open
  name: Mezmo Alerts Archiving API
  slug: open-mezmo-archiving-api
- collection_type: open
  name: Mezmo Alerts Archiving AuditEvents API
  slug: open-mezmo-auditevents-api
- collection_type: open
  name: Mezmo Alerts Archiving Classification API
  slug: open-mezmo-classification-api
- collection_type: open
  name: Mezmo Alerts Archiving Deployments API
  slug: open-mezmo-deployments-api
- collection_type: open
  name: Mezmo Alerts Archiving Destinations API
  slug: open-mezmo-destinations-api
- collection_type: open
  name: Mezmo Edge API
  slug: open-mezmo-edge-api
- collection_type: open
  name: Mezmo Alerts Archiving EdgeClients API
  slug: open-mezmo-edgeclients-api
- collection_type: open
  name: Mezmo Alerts Archiving Exclusions API
  slug: open-mezmo-exclusions-api
- collection_type: open
  name: Mezmo Alerts Archiving Export API
  slug: open-mezmo-export-api
- collection_type: open
  name: Mezmo Alerts Archiving Heartbeats API
  slug: open-mezmo-heartbeats-api
- collection_type: open
  name: Mezmo Ingestion Control API
  slug: open-mezmo-ingestion-control-api
- collection_type: open
  name: Mezmo Log Export API
  slug: open-mezmo-log-export-api
- collection_type: open
  name: Mezmo Log Ingestion API
  slug: open-mezmo-log-ingestion-api
- collection_type: open
  name: Mezmo Alerts Archiving Logs API
  slug: open-mezmo-logs-api
- collection_type: open
  name: Mezmo Alerts Archiving Metrics API
  slug: open-mezmo-metrics-api
- collection_type: open
  name: Mezmo Pipeline API
  slug: open-mezmo-pipeline-api
- collection_type: open
  name: Mezmo Pipeline Classification API
  slug: open-mezmo-pipeline-classification-api
- collection_type: open
  name: Mezmo Alerts Archiving Pipelines API
  slug: open-mezmo-pipelines-api
- collection_type: open
  name: Mezmo Alerts Archiving PresetAlerts API
  slug: open-mezmo-presetalerts-api
- collection_type: open
  name: Mezmo Alerts Archiving Processors API
  slug: open-mezmo-processors-api
- collection_type: open
  name: Mezmo Alerts Archiving Sources API
  slug: open-mezmo-sources-api
- collection_type: open
  name: Mezmo Alerts Archiving Suspension API
  slug: open-mezmo-suspension-api
- collection_type: open
  name: Mezmo Alerts Archiving Tasks API
  slug: open-mezmo-tasks-api
- collection_type: open
  name: Mezmo Alerts Archiving Usage API
  slug: open-mezmo-usage-api
- collection_type: open
  name: Mezmo Alerts Archiving Views API
  slug: open-mezmo-views-api
common:
- group: agent
  href: https://artifacts.apis.io/mezmo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mezmo/asyncapi/mezmo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mezmo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mezmo/rules/mezmo-rules.yml
  title: ''
  type: Spectral
  url: rules/mezmo-rules.yml
- group: design
  href: https://artifacts.apis.io/mezmo/rules/mezmo-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mezmo-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mezmo/data-model/mezmo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mezmo-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mezmo.com/compliance-security
- group: design
  href: https://artifacts.apis.io/mezmo/errors/mezmo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mezmo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mezmo/conformance/mezmo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mezmo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mezmo/llms/mezmo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mezmo-llms.txt
- group: other
  href: https://artifacts.apis.io/mezmo/a2a/mezmo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mezmo-a2a.yml
- group: auth
  href: https://artifacts.apis.io/mezmo/well-known/mezmo-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mezmo-support-security.txt
- group: agent
  href: https://artifacts.apis.io/mezmo/well-known/mezmo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mezmo-well-known.yml
- group: other
  href: https://artifacts.apis.io/mezmo/hosts/mezmo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mezmo-hosts.yml
- group: build
  href: https://artifacts.apis.io/mezmo/integrations/mezmo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mezmo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mezmo/vendors/mezmo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mezmo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mezmo.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.mezmo.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mezmo.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mezmo.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.mezmo.com/account/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mezmo
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mezmo.com/aura/quickstart
- group: other
  href: https://artifacts.apis.io/mezmo/capabilities/mezmo-capability-edges.yml
  title: Mezmo Business Capability Map
  type: CapabilityMap
  url: capabilities/mezmo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.mezmo.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mezmo/overview
- group: agent
  href: https://artifacts.apis.io/mezmo/agentic-access/mezmo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mezmo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mezmo/security/mezmo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mezmo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mezmo/security/mezmo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mezmo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mezmo/authentication/mezmo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mezmo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mezmo
- group: start
  title: Mezmo
  type: Portal
  url: https://www.mezmo.com/
- group: docs
  title: Mezmo Docs
  type: Documentation
  url: https://docs.mezmo.com/
- group: docs
  title: Log Analysis API Reference
  type: Documentation
  url: https://docs.mezmo.com/log-analysis-api
- group: docs
  title: Pipeline API Reference
  type: Documentation
  url: https://docs.mezmo.com/pipeline-api
- group: operate
  title: Mezmo Status
  type: StatusPage
  url: https://status.mezmo.com/
- group: operate
  title: Mezmo Changelog
  type: ChangeLog
  url: https://www.mezmo.com/changelog
- group: company
  title: Mezmo Blog
  type: Blog
  url: https://www.mezmo.com/blog
- group: build
  title: Mezmo GitHub
  type: SourceCode
  url: https://github.com/mezmo
- group: build
  title: LogDNA GitHub (legacy)
  type: SourceCode
  url: https://github.com/logdna
- group: build
  title: Mezmo CLI
  type: CLI
  url: https://github.com/mezmo/cli
- group: build
  title: Terraform Provider for Mezmo
  type: SDKs
  url: https://registry.terraform.io/providers/mezmo/mezmo/latest
- group: build
  title: Terraform Provider for LogDNA (legacy)
  type: SDKs
  url: https://github.com/logdna/terraform-provider-logdna
- group: build
  title: Mezmo Agent (logdna-agent-v2)
  type: SDKs
  url: https://github.com/logdna/logdna-agent-v2
- group: build
  title: LogDNA Node.js SDK
  type: SDKs
  url: https://github.com/logdna/nodejs
- group: build
  title: LogDNA Python SDK
  type: SDKs
  url: https://github.com/logdna/python
- group: build
  title: LogDNA Rust SDK
  type: SDKs
  url: https://github.com/logdna/logdna-rust
- group: agent
  title: Mezmo MCP Server
  type: MCPServer
  url: https://github.com/mezmo/mezmo-mcp
- group: build
  title: AURA — Agentic Framework
  type: SourceCode
  url: https://github.com/mezmo/aura
- group: build
  title: Mezmo Helm Charts
  type: SDKs
  url: https://github.com/mezmo/helm-charts
- group: commercial
  title: Mezmo Pricing
  type: Pricing
  url: https://www.mezmo.com/pricing
- group: commercial
  href: https://artifacts.apis.io/mezmo/plans/mezmo-plans-pricing.yml
  title: Plans (API Commons)
  type: Plans
  url: plans/mezmo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mezmo/rate-limits/mezmo-rate-limits.yml
  title: Rate Limits (API Commons)
  type: RateLimits
  url: rate-limits/mezmo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mezmo/finops/mezmo-finops.yml
  title: FinOps Surface
  type: FinOps
  url: finops/mezmo-finops.yml
- group: design
  href: https://artifacts.apis.io/mezmo/vocabulary/mezmo-vocabulary.yml
  title: Mezmo Vocabulary
  type: Vocabulary
  url: vocabulary/mezmo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mezmo/rules/mezmo-rules.yml
  title: Mezmo Spectral Ruleset
  type: SpectralRuleset
  url: rules/mezmo-rules.yml
- group: design
  href: https://artifacts.apis.io/mezmo/json-ld/mezmo-context.jsonld
  title: Mezmo JSON-LD Context
  type: JSONLD
  url: json-ld/mezmo-context.jsonld
- group: other
  href: https://artifacts.apis.io/mezmo/compliance/mezmo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mezmo-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mezmo/agent-plugins
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec could be retrieved.
  evidence:
  - status: 404
    url: https://api.mezmo.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: Mezmo is an observability platform that helps teams scale production work with AI‑driven agentic SRE. It provides a unified telemetry pipeline for logs, metrics, and traces, supporting ingestion, export, alerts, audit events, classification, and OpenTelemetry‑based collection. The platform includes the open‑source AURA framework for building AI agents that can act on telemetry data, offering governance, context, and memory features to automate root‑cause analysis and operational insights.
finops:
- has_sources: true
  method: derived
  name: Mezmo Finops
  primary_unit: ''
  service_category: ''
  slug: mezmo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mezmo.png
json_schemas:
- name: Access Token
  property_count: 13
  slug: mezmo-accesstoken
- name: Account
  property_count: 7
  slug: mezmo-account-create-request
- name: accountId
  property_count: 0
  slug: mezmo-account-id
- name: Account Owner
  property_count: 8
  slug: mezmo-account-owner
- name: Account
  property_count: 13
  slug: mezmo-account
- name: AI Investigation
  property_count: 11
  slug: mezmo-ai-investigation
- name: archivingConfigRequest
  property_count: 16
  slug: mezmo-archiving-config-request
- name: Account
  property_count: 11
  slug: mezmo-auth-account
- name: Role
  property_count: 11
  slug: mezmo-auth-role
- name: boardRequest
  property_count: 3
  slug: mezmo-board-request
- name: categoryName
  property_count: 1
  slug: mezmo-category-name
- name: configRequest
  property_count: 9
  slug: mezmo-config-request
- name: EdgeClient
  property_count: 4
  slug: mezmo-edge-client
- name: enterprisePut
  property_count: 2
  slug: mezmo-enterprise-put
- name: enterpriseResource
  property_count: 7
  slug: mezmo-enterprise-resource
- name: ExclusionRule
  property_count: 6
  slug: mezmo-exclusion-rule
- name: ExportPage
  property_count: 2
  slug: mezmo-export-page
- name: groupsRequest
  property_count: 2
  slug: mezmo-groups-request
- name: Heartbeat
  property_count: 3
  slug: mezmo-heartbeat
- name: indexRateAlertConfigResponse
  property_count: 6
  slug: mezmo-index-rate-alert-config-response
- name: IngestAck
  property_count: 2
  slug: mezmo-ingest-ack
- name: IngestBatch
  property_count: 1
  slug: mezmo-ingest-batch
- name: IngestionStatus
  property_count: 2
  slug: mezmo-ingestion-status
- name: ingestlines
  property_count: 1
  slug: mezmo-ingestlines
- name: keyResource
  property_count: 5
  slug: mezmo-key-resource
- name: keysPut
  property_count: 1
  slug: mezmo-keys-put
- name: Mezmo Log Line
  property_count: 8
  slug: mezmo-log-line
- name: memberResource
  property_count: 3
  slug: mezmo-member-resource
- name: membersPut
  property_count: 2
  slug: mezmo-members-put
- name: PermissionTemplate
  property_count: 40
  slug: mezmo-permission-template
- name: Permission list to be specified in requests body
  property_count: 40
  slug: mezmo-permissions-request
- name: Permission list to be specified in responses body
  property_count: 41
  slug: mezmo-permissions
- name: PipelineInput
  property_count: 3
  slug: mezmo-pipeline-input
- name: PipelineMetricHealth
  property_count: 7
  slug: mezmo-pipeline-metric-health
- name: PipelineMetricUsage
  property_count: 12
  slug: mezmo-pipeline-metric-usage
- name: PipelineNodeInput
  property_count: 4
  slug: mezmo-pipeline-node-input
- name: Mezmo Pipeline
  property_count: 10
  slug: mezmo-pipeline
- name: PresetAlertInput
  property_count: 6
  slug: mezmo-preset-alert-input
- name: PresetAlert
  property_count: 7
  slug: mezmo-preset-alert
- name: presetRequest
  property_count: 2
  slug: mezmo-preset-request
- name: Profile
  property_count: 1
  slug: mezmo-profile
- name: SampleRequest
  property_count: 2
  slug: mezmo-sample-request
- name: screenListResource
  property_count: 3
  slug: mezmo-screen-list-resource
- name: screenResource
  property_count: 8
  slug: mezmo-screen-resource
- name: Service Account
  property_count: 13
  slug: mezmo-service-account
- name: templateOperators
  property_count: 0
  slug: mezmo-template-operators
- name: User
  property_count: 12
  slug: mezmo-user
- name: uuid4
  property_count: 0
  slug: mezmo-uuid4
jsonld:
- class_count: 30
  name: Mezmo Context
  property_count: 2
  slug: mezmo-context
layout: provider
mcp_servers:
- description: ''
  name: Mezmo MCP Server
  slug: mezmo-mcp-server
- description: Remote MCP server at mcp.mezmo.com over HTTP.
  name: Mezmo MCP Server
  slug: mezmo
modified: '2026-09-15'
name: Mezmo
nav: Providers
network: true
overview: 'Mezmo publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Classification API, Deployments API, Destinations API, and 48 more. Tagged areas include Observability, Logs, Telemetry, Telemetry Pipeline, and Log Management.


  The Mezmo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Mezmo''s developer surface includes support, getting-started guide, authentication, developer portal, documentation, changelog, engineering blog, and 51 more developer resources.'
plans:
- name: Mezmo Plans Pricing
  plan_count: 0
  slug: mezmo-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Mezmo Rate Limits
  slug: mezmo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mezmo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mezmo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Mezmo API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: mezmo-rules
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 64.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.44
  coverage:
    artifact_dirs: 42
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 73.8
    developer_ergonomics: 77.3
    discoverability: 83.3
    operational_transparency: 57.1
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mezmo/mezmo-2026-06-20T185318.png
security:
- kind: authentication
  name: Mezmo Authentication
  slug: mezmo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Mezmo Domain Security
  slug: mezmo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mezmo Trust Center
  slug: mezmo-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR, CSA STAR
skill_count: 3
skills:
- name: mezmo-alerting-manage-pipeline-alerts
  slug: mezmo-alerting-manage-pipeline-alerts
  url: https://artifacts.apis.io/mezmo/skills/mezmo-alerting-manage-pipeline-alerts.md
- name: mezmo-create-and-list-destinations
  slug: mezmo-create-and-list-destinations
  url: https://artifacts.apis.io/mezmo/skills/mezmo-create-and-list-destinations.md
- name: mezmo-manage-sources
  slug: mezmo-manage-sources
  url: https://artifacts.apis.io/mezmo/skills/mezmo-manage-sources.md
slug: mezmo
tags:
- Observability
- Logs
- Telemetry
- Telemetry Pipeline
- Log Management
- Artificial Intelligence
- SRE
- OpenTelemetry
- DevOps
website: https://www.mezmo.com/
---
