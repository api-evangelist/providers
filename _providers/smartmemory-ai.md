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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 291
  human_in_the_loop: 6
  name: SmartMemory Agentic Access
  operation_count: 598
  slug: smartmemory-ai-agentic-access
  summary_line: 598 operations · 291 acting · 6 human-in-the-loop
api_count: 3
apis:
- description: 'Remote (streamable HTTP) MCP server for SmartMemory, documented at docs.smartmemory.ai as exposing 25 tools and signing in with OAuth; anonymous tools/list returns 401 with a Bearer resource_metadata '
  name: SmartMemory Hosted MCP Server
  slug: smartmemory-hosted-mcp
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Adapters API from SmartMemory, for adapters.
  name: SmartMemory Adapters API
  slug: smartmemory-ai-adapters-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Admin API from SmartMemory, for admin.
  name: SmartMemory Admin API
  slug: smartmemory-ai-admin-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Admin Logs API from SmartMemory, for admin logs.
  name: SmartMemory Admin Logs API
  slug: smartmemory-ai-admin-logs-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Agents API from SmartMemory, for agents.
  name: SmartMemory Agents API
  slug: smartmemory-ai-agents-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Anchors API from SmartMemory, for anchors.
  name: SmartMemory Anchors API
  slug: smartmemory-ai-anchors-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Api_keys API from SmartMemory, for api_keys.
  name: SmartMemory API Keys API
  slug: smartmemory-ai-api-keys-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Approval_rules API from SmartMemory, for approval_rules.
  name: SmartMemory Approval Rules API
  slug: smartmemory-ai-approval-rules-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Archive API from SmartMemory, for archive.
  name: SmartMemory Archive API
  slug: smartmemory-ai-archive-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Ask API from SmartMemory, for ask.
  name: SmartMemory Ask API
  slug: smartmemory-ai-ask-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Audit API from SmartMemory, for audit.
  name: SmartMemory Audit API
  slug: smartmemory-ai-audit-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Authentication API from SmartMemory, for authentication.
  name: SmartMemory Authentication API
  slug: smartmemory-ai-authentication-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Chat Import API from SmartMemory, for chat import.
  name: SmartMemory Chat Import API
  slug: smartmemory-ai-chat-import-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Checkpoints API from SmartMemory, for checkpoints.
  name: SmartMemory Checkpoints API
  slug: smartmemory-ai-checkpoints-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Claude Sign-In API from SmartMemory, for claude sign-in.
  name: SmartMemory Claude Sign-In API
  slug: smartmemory-ai-claude-sign-in-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Clustering API from SmartMemory, for clustering.
  name: SmartMemory Clustering API
  slug: smartmemory-ai-clustering-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Code API from SmartMemory, for code.
  name: SmartMemory Code API
  slug: smartmemory-ai-code-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Consultant_agreements API from SmartMemory, for consultant_agreements.
  name: SmartMemory Consultant Agreements API
  slug: smartmemory-ai-consultant-agreements-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Decisions API from SmartMemory, for decisions.
  name: SmartMemory Decisions API
  slug: smartmemory-ai-decisions-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Event Subscriptions API from SmartMemory, for event subscriptions.
  name: SmartMemory Event Subscriptions API
  slug: smartmemory-ai-event-subscriptions-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Evidence API from SmartMemory, for evidence.
  name: SmartMemory Evidence API
  slug: smartmemory-ai-evidence-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Evolve API from SmartMemory, for evolve.
  name: SmartMemory Evolve API
  slug: smartmemory-ai-evolve-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Explain API from SmartMemory, for explain.
  name: SmartMemory Explain API
  slug: smartmemory-ai-explain-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Failure Journal API from SmartMemory, for failure journal.
  name: SmartMemory Failure Journal API
  slug: smartmemory-ai-failure-journal-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Feedback API from SmartMemory, for feedback.
  name: SmartMemory Feedback API
  slug: smartmemory-ai-feedback-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Governance API from SmartMemory, for governance.
  name: SmartMemory Governance API
  slug: smartmemory-ai-governance-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Graph API from SmartMemory, for graph.
  name: SmartMemory Graph API
  slug: smartmemory-ai-graph-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Graph_maintenance API from SmartMemory, for graph_maintenance.
  name: SmartMemory Graph Maintenance API
  slug: smartmemory-ai-graph-maintenance-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Health API from SmartMemory, for health.
  name: SmartMemory Health API
  slug: smartmemory-ai-health-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Idp_drift API from SmartMemory, for idp_drift.
  name: SmartMemory Idp Drift API
  slug: smartmemory-ai-idp-drift-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Ingestion API from SmartMemory, for ingestion.
  name: SmartMemory Ingestion API
  slug: smartmemory-ai-ingestion-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Insights API from SmartMemory, for insights.
  name: SmartMemory Insights API
  slug: smartmemory-ai-insights-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Integrations API from SmartMemory, for integrations.
  name: SmartMemory Integrations API
  slug: smartmemory-ai-integrations-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The LaunchMetrics API from SmartMemory, for launchmetrics.
  name: SmartMemory Launch Metrics API
  slug: smartmemory-ai-launchmetrics-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Licensing API from SmartMemory, for licensing.
  name: SmartMemory Licensing API
  slug: smartmemory-ai-licensing-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Links API from SmartMemory, for links.
  name: SmartMemory Links API
  slug: smartmemory-ai-links-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Locks API from SmartMemory, for locks.
  name: SmartMemory Locks API
  slug: smartmemory-ai-locks-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Memory Analytics API from SmartMemory, for memory analytics.
  name: SmartMemory Memory Analytics API
  slug: smartmemory-ai-memory-analytics-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Memory Context API from SmartMemory, for memory context.
  name: SmartMemory Memory Context API
  slug: smartmemory-ai-memory-context-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Memory CRUD API from SmartMemory, for memory crud.
  name: SmartMemory Memory CRUD API
  slug: smartmemory-ai-memory-crud-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Memory Read-Around API from SmartMemory, for memory read-around.
  name: SmartMemory Memory Read-Around API
  slug: smartmemory-ai-memory-read-around-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The OKF Portability API from SmartMemory, for okf portability.
  name: SmartMemory OKF Portability API
  slug: smartmemory-ai-okf-portability-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Ontology API from SmartMemory, for ontology.
  name: SmartMemory Ontology API
  slug: smartmemory-ai-ontology-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Ontology CRUD API from SmartMemory, for ontology crud.
  name: SmartMemory Ontology CRUD API
  slug: smartmemory-ai-ontology-crud-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Ontology Curation API from SmartMemory, for ontology curation.
  name: SmartMemory Ontology Curation API
  slug: smartmemory-ai-ontology-curation-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Ontology Layers API from SmartMemory, for ontology layers.
  name: SmartMemory Ontology Layers API
  slug: smartmemory-ai-ontology-layers-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Ontology Update API from SmartMemory, for ontology update.
  name: SmartMemory Ontology Update API
  slug: smartmemory-ai-ontology-update-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Opinions API from SmartMemory, for opinions.
  name: SmartMemory Opinions API
  slug: smartmemory-ai-opinions-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The OTLP Receiver API from SmartMemory, for otlp receiver.
  name: SmartMemory OTLP Receiver API
  slug: smartmemory-ai-otlp-receiver-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Patterns API from SmartMemory, for patterns.
  name: SmartMemory Patterns API
  slug: smartmemory-ai-patterns-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Pipeline API from SmartMemory, for pipeline.
  name: SmartMemory Pipeline API
  slug: smartmemory-ai-pipeline-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Pipeline Logs API from SmartMemory, for pipeline logs.
  name: SmartMemory Pipeline Logs API
  slug: smartmemory-ai-pipeline-logs-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Plans API from SmartMemory, for plans.
  name: SmartMemory Plans API
  slug: smartmemory-ai-plans-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Plugins API from SmartMemory, for plugins.
  name: SmartMemory Plugins API
  slug: smartmemory-ai-plugins-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Policy API from SmartMemory, for policy.
  name: SmartMemory Policy API
  slug: smartmemory-ai-policy-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Procedure_candidates API from SmartMemory, for procedure_candidates.
  name: SmartMemory Procedure Candidates API
  slug: smartmemory-ai-procedure-candidates-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Procedure Drift API from SmartMemory, for procedure drift.
  name: SmartMemory Procedure Drift API
  slug: smartmemory-ai-procedure-drift-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Procedure_evolution API from SmartMemory, for procedure_evolution.
  name: SmartMemory Procedure Evolution API
  slug: smartmemory-ai-procedure-evolution-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Procedure Matches API from SmartMemory, for procedure matches.
  name: SmartMemory Procedure Matches API
  slug: smartmemory-ai-procedure-matches-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Procedures API from SmartMemory, for procedures.
  name: SmartMemory Procedures API
  slug: smartmemory-ai-procedures-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Profiles API from SmartMemory, for profiles.
  name: SmartMemory Profiles API
  slug: smartmemory-ai-profiles-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Progress API from SmartMemory, for progress.
  name: SmartMemory Progress API
  slug: smartmemory-ai-progress-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Prompts API from SmartMemory, for prompts.
  name: SmartMemory Prompts API
  slug: smartmemory-ai-prompts-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Reasoning API from SmartMemory, for reasoning.
  name: SmartMemory Reasoning API
  slug: smartmemory-ai-reasoning-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Reasoning Traces API from SmartMemory, for reasoning traces.
  name: SmartMemory Reasoning Traces API
  slug: smartmemory-ai-reasoning-traces-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Recall API from SmartMemory, for recall.
  name: SmartMemory Recall API
  slug: smartmemory-ai-recall-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Result Feedback API from SmartMemory, for result feedback.
  name: SmartMemory Result Feedback API
  slug: smartmemory-ai-result-feedback-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Retrieval_policy API from SmartMemory, for retrieval_policy.
  name: SmartMemory Retrieval Policy API
  slug: smartmemory-ai-retrieval-policy-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Routing API from SmartMemory, for routing.
  name: SmartMemory Routing API
  slug: smartmemory-ai-routing-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Sequences API from SmartMemory, for sequences.
  name: SmartMemory Sequences API
  slug: smartmemory-ai-sequences-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Sleep API from SmartMemory, for sleep.
  name: SmartMemory Sleep API
  slug: smartmemory-ai-sleep-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Structured Ingestion API from SmartMemory, for structured ingestion.
  name: SmartMemory Structured Ingestion API
  slug: smartmemory-ai-structured-ingestion-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Subscription API from SmartMemory, for subscription.
  name: SmartMemory Subscription API
  slug: smartmemory-ai-subscription-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Summary API from SmartMemory, for summary.
  name: SmartMemory Summary API
  slug: smartmemory-ai-summary-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Superadmin API from SmartMemory, for superadmin.
  name: SmartMemory Superadmin API
  slug: smartmemory-ai-superadmin-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Support API from SmartMemory, for support.
  name: SmartMemory Support API
  slug: smartmemory-ai-support-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Sync API from SmartMemory, for sync.
  name: SmartMemory Sync API
  slug: smartmemory-ai-sync-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Teams API from SmartMemory, for teams.
  name: SmartMemory Teams API
  slug: smartmemory-ai-teams-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Telemetry API from SmartMemory, for telemetry.
  name: SmartMemory Telemetry API
  slug: smartmemory-ai-telemetry-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Temporal API from SmartMemory, for temporal.
  name: SmartMemory Temporal API
  slug: smartmemory-ai-temporal-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Token Usage API from SmartMemory, for token usage.
  name: SmartMemory Token Usage API
  slug: smartmemory-ai-token-usage-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Upgrade Nudges API from SmartMemory, for upgrade nudges.
  name: SmartMemory Upgrade Nudges API
  slug: smartmemory-ai-upgrade-nudges-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Usage & Quotas API from SmartMemory, for usage & quotas.
  name: SmartMemory Usage & Quotas API
  slug: smartmemory-ai-usage-quotas-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Validation API from SmartMemory, for validation.
  name: SmartMemory Validation API
  slug: smartmemory-ai-validation-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Vector API from SmartMemory, for vector.
  name: SmartMemory Vector API
  slug: smartmemory-ai-vector-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Webhooks API from SmartMemory, for webhooks.
  name: SmartMemory Webhooks API
  slug: smartmemory-ai-webhooks-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Worker Queues API from SmartMemory, for worker queues.
  name: SmartMemory Worker Queues API
  slug: smartmemory-ai-worker-queues-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Workflows API from SmartMemory, for workflows.
  name: SmartMemory Workflows API
  slug: smartmemory-ai-workflows-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Workspace Settings API from SmartMemory, for workspace settings.
  name: SmartMemory Workspace Settings API
  slug: smartmemory-ai-workspace-settings-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Workspaces API from SmartMemory, for workspaces.
  name: SmartMemory Workspaces API
  slug: smartmemory-ai-workspaces-api
- baseURL: https://api.smartmemory.ai
  baseurl_source: declared
  description: The Zettelkasten API from SmartMemory, for zettelkasten.
  name: SmartMemory Zettelkasten API
  slug: smartmemory-ai-zettelkasten-api
artifact_total: 111
common:
- group: agent
  href: https://artifacts.apis.io/smartmemory-ai/agentic-access/smartmemory-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartmemory-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/smartmemory-ai/rate-limits/smartmemory-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartmemory-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartmemory-ai/plans/smartmemory-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartmemory-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/rules/smartmemory-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/smartmemory-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/json-ld/smartmemory-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartmemory-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/vocabulary/smartmemory-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartmemory-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smartmemory-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/data-model/smartmemory-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartmemory-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/smartmemory-ai/cli/smartmemory-ai-cli.yml
  title: ''
  type: CLI
  url: cli/smartmemory-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/smartmemory-ai/changelog/smartmemory-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smartmemory-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/conventions/smartmemory-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/smartmemory-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/conventions/smartmemory-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartmemory-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/smartmemory-ai/sandbox/smartmemory-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smartmemory-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/smartmemory-ai/scopes/smartmemory-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smartmemory-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/smartmemory-ai/lifecycle/smartmemory-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/smartmemory-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/lifecycle/smartmemory-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smartmemory-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/errors/smartmemory-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartmemory-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartmemory-ai/conformance/smartmemory-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartmemory-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/smartmemory-ai/overlays/smartmemory-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smartmemory-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/smartmemory-ai/llms/smartmemory-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartmemory-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/smartmemory-ai/mcp/smartmemory-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/smartmemory-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/smartmemory-ai/mcp/smartmemory-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smartmemory-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/smartmemory-ai/well-known/smartmemory-ai-smartmemory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smartmemory-ai-smartmemory-security.txt
- group: auth
  href: https://artifacts.apis.io/smartmemory-ai/well-known/smartmemory-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smartmemory-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/smartmemory-ai/well-known/smartmemory-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartmemory-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartmemory-ai/hosts/smartmemory-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartmemory-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/smartmemory-ai/integrations/smartmemory-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smartmemory-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/smartmemory-ai/packages/smartmemory-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/smartmemory-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/smartmemory-ai/packages/smartmemory-ai-packages.yml
  title: ''
  type: Packages
  url: packages/smartmemory-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/smartmemory-ai/authentication/smartmemory-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartmemory-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smartmemory-ai/security/smartmemory-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smartmemory-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smartmemory-ai/security/smartmemory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartmemory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartmemory.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.smartmemory.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.smartmemory.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.smartmemory.ai/smartmemory/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.smartmemory.ai/smartmemory/getting-started/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.smartmemory.ai/smartmemory/changelog/
- group: company
  title: ''
  type: Blog
  url: https://docs.smartmemory.ai/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartmemory.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.smartmemory.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartmemory.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartmemory.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.smartmemory.ai/security
- group: agent
  title: ''
  type: LlmsTxt
  url: https://smartmemory.ai/llms.txt
created: '2026-12-24'
description: 'SmartMemory provides long-term decision memory for AI agents and coding assistants: agents save decisions, constraints, lessons and conventions as typed, audited records, recall what was believed as of any date through bitemporal history, and reason over a knowledge graph built from what they store. It runs as a hosted service with a remote MCP server (mcp.smartmemory.ai) and a REST API (api.smartmemory.ai), or locally for free via the smartmemory Python package and its local MCP server. The record was harvested from the MCP registry under the listing name Compose MCP.'
image: https://www.smartmemory.ai/og-image.png?v=5
json_schemas:
- name: AskResponse
  property_count: 13
  slug: smartmemory-ai-ask-response
- name: ChatImportResponse
  property_count: 21
  slug: smartmemory-ai-chat-import-response
- name: CreateDecisionRequest
  property_count: 21
  slug: smartmemory-ai-create-decision-request
- name: MemoryItemResponse
  property_count: 31
  slug: smartmemory-ai-memory-item-response
- name: SearchRequest
  property_count: 31
  slug: smartmemory-ai-search-request
- name: SupersedeRequest
  property_count: 17
  slug: smartmemory-ai-supersede-request
jsonld:
- class_count: 120
  name: Smartmemory Ai Context
  property_count: 388
  slug: smartmemory-ai-context
layout: provider
mcp_servers:
- description: SmartMemory ships two MCP surfaces. (1) A hosted, OAuth-protected streamable-HTTP server at https://mcp.smartmemory.ai/mcp that exposes a fixed allowlist of tools, executed against the managed SmartMe
  name: SmartMemory MCP Server
  slug: smartmemory-mcp-server
modified: '2026-12-24'
name: SmartMemory
nav: Providers
network: true
overview: 'SmartMemory publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 91 APIs, including Adapters API, Admin API, Admin Logs API, and 88 more. Tagged areas include Company, AI Agents, Agent Memory, MCP, and Knowledge Graph.


  The SmartMemory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SmartMemory''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: SmartMemory Plans Pricing
  plan_count: 4
  slug: smartmemory-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 4
  name: SmartMemory Rate Limits
  slug: smartmemory-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: SmartMemory API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 13
  slug: smartmemory-ai-rules
scopes:
- name: SmartMemory Scopes
  scope_count: 6
  slug: smartmemory-ai-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 70.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.74
  coverage:
    artifact_dirs: 30
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 76.2
    discoverability: 80.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 90
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: SmartMemory Authentication
  slug: smartmemory-ai-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: SmartMemory Domain Security
  slug: smartmemory-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SmartMemory Vulnerability Disclosure
  slug: smartmemory-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: record-and-supersede-a-decision
  slug: smartmemory-ai-record-and-supersede-a-decision
  url: https://artifacts.apis.io/smartmemory-ai/skills/smartmemory-ai-record-and-supersede-a-decision.md
- name: save-and-recall-memory
  slug: smartmemory-ai-save-and-recall-memory
  url: https://artifacts.apis.io/smartmemory-ai/skills/smartmemory-ai-save-and-recall-memory.md
- name: search-indexed-code
  slug: smartmemory-ai-search-indexed-code
  url: https://artifacts.apis.io/smartmemory-ai/skills/smartmemory-ai-search-indexed-code.md
- name: tune-agent-recall
  slug: smartmemory-ai-tune-agent-recall
  url: https://artifacts.apis.io/smartmemory-ai/skills/smartmemory-ai-tune-agent-recall.md
slug: smartmemory-ai
tags:
- Company
- AI Agents
- Agent Memory
- MCP
- Knowledge Graph
- Developer Tools
- LLM
website: https://smartmemory.ai/
---
