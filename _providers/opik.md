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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 364
  human_in_the_loop: 4
  name: Opik Agentic Access
  operation_count: 652
  slug: opik-agentic-access
  summary_line: 652 operations · 364 acting · 4 human-in-the-loop
api_count: 3
apis:
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Agent configuration management
  name: Opik Agent Configs API
  slug: opik-agent-configs-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Coding-agent spend analytics
  name: Opik AI Spend API
  slug: opik-ai-spend-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Alert resources
  name: Opik Alerts API
  slug: opik-alerts-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Private annotation queue operations
  name: Opik Annotation Queues API
  slug: opik-annotation-queues-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Assertion result related resources
  name: Opik Assertion Results API
  slug: opik-assertion-results-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Attachments related resources
  name: Opik Attachments API
  slug: opik-attachments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Automation rule evaluators resource
  name: Opik Automation rule evaluators API
  slug: opik-automation-rule-evaluators-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Chat Completions related resources
  name: Opik Chat Completions API
  slug: opik-chat-completions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Access check resources
  name: Opik Check API
  slug: opik-check-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace Dashboard resources
  name: Opik Dashboards API
  slug: opik-dashboards-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Dataset resources
  name: Opik Datasets API
  slug: opik-datasets-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Environment related resources
  name: Opik Environments API
  slug: opik-environments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Experiment resources
  name: Opik Experiments API
  slug: opik-experiments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Feedback definitions related resources
  name: Opik Feedback-definitions API
  slug: opik-feedback-definitions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Guardrails related resources
  name: Opik Guardrails API
  slug: opik-guardrails-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Insights View resources
  name: Opik Insights Views API
  slug: opik-insights-views-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Is Alive API from Opik — 2 operation(s) for is alive.
  name: Opik Is Alive API
  slug: opik-is-alive-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: LLM model registry resources
  name: Opik LLM Models API
  slug: opik-llm-models-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: LLM Provider Key
  name: Opik LlmProviderKey API
  slug: opik-llmproviderkey-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Manual evaluation resources for traces, threads, and spans
  name: Opik Manual Evaluation API
  slug: opik-manual-evaluation-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: MCP OAuth 2.1 Authorization Server resources
  name: Opik MCP OAuth API
  slug: opik-mcp-oauth-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollama provider configuration endpoints with OpenAI-compatible API support.
  name: Opik Ollama API
  slug: opik-ollama-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollie pod state persistence
  name: Opik Ollie State API
  slug: opik-ollie-state-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Resource to ingest Traces and Spans via OpenTelemetry
  name: Opik OpenTelemetry Ingestion API
  slug: opik-opentelemetry-ingestion-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Optimization resources
  name: Opik Optimizations API
  slug: opik-optimizations-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Pairing sessions for the `opik connect` and `opik endpoint` CLI commands
  name: Opik Pairing API
  slug: opik-pairing-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Project related resources
  name: Opik Projects API
  slug: opik-projects-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Prompt resources
  name: Opik Prompts API
  slug: opik-prompts-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Redirects for SDK generated links
  name: Opik Redirect API
  slug: opik-redirect-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollie daily report management
  name: Opik Reports API
  slug: opik-reports-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Data retention rule management
  name: Opik Retention Rules API
  slug: opik-retention-rules-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Local runner management endpoints
  name: Opik Runners API
  slug: opik-runners-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Service Toggles resources
  name: Opik Service Toggles API
  slug: opik-service-toggles-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Span related resources
  name: Opik Spans API
  slug: opik-spans-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: System usage related resource
  name: Opik System usage API
  slug: opik-system-usage-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Trace related resources
  name: Opik Traces API
  slug: opik-traces-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Welcome wizard tracking resources
  name: Opik Welcome Wizard API
  slug: opik-welcome-wizard-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace permissions related resources
  name: Opik Workspace permissions API
  slug: opik-workspace-permissions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace related resources
  name: Opik Workspaces API
  slug: opik-workspaces-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Agent configuration management
  name: Opik Agent Configs API
  slug: opik-agentconfigs-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Agent Insights report results
  name: Opik Agent Insights API
  slug: opik-agentinsights-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal auto-first-run rollout enrollment
  name: Opik Agent Insights Enrollment API
  slug: opik-agentinsightsenrollment-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Per-(workspace, project) Agent Insights report configuration
  name: Opik Agent Insights Jobs API
  slug: opik-agentinsightsjobs-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Free-form analytics SQL for Custom Charts
  name: Opik Analytics Queries API
  slug: opik-analyticsqueries-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Private annotation queue operations
  name: Opik Annotation Queues API
  slug: opik-annotationqueues-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Assertion result related resources
  name: Opik Assertion Results API
  slug: opik-assertionresults-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Automation rule evaluators resource
  name: Opik Automation Rule Evaluators API
  slug: opik-automationruleevaluators-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Chat Completions related resources
  name: Opik Chat Completions API
  slug: opik-chatcompletions-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal endpoints for the queries Ollie chart widgets run
  name: Opik Dashboard Saved Queries API
  slug: opik-dashboardsavedqueries-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Feedback definitions related resources
  name: Opik Feedback Definitions API
  slug: opik-feedbackdefinitions-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Guardrail models a workspace trains on its own labelled data
  name: Opik Guardrail Models API
  slug: opik-guardrailmodels-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Workspace guardrail policy resources
  name: Opik Guardrail Policies API
  slug: opik-guardrailpolicies-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Insights View resources
  name: Opik Insights Views API
  slug: opik-insightsviews-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: LLM model registry resources
  name: Opik Llm Models API
  slug: opik-llmmodels-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Manual evaluation resources for traces, threads, and spans
  name: Opik Manual Evaluation API
  slug: opik-manualevaluation-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: MCP OAuth 2.1 Authorization Server resources
  name: Opik MCP O Auth API
  slug: opik-mcpoauth-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Custom model prices of the workspace's organization
  name: Opik Model Prices API
  slug: opik-modelprices-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Ollie pod state persistence
  name: Opik Ollie State API
  slug: opik-olliestate-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Resource to ingest Traces and Spans via OpenTelemetry
  name: Opik Open Telemetry Ingestion API
  slug: opik-opentelemetryingestion-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Generic failure log for reports/jobs
  name: Opik Report Failures API
  slug: opik-reportfailures-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Service Toggles resources
  name: Opik Service Toggles API
  slug: opik-servicetoggles-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal endpoints to run free-form analytics SQL
  name: Opik System Analytics Queries API
  slug: opik-systemanalyticsqueries-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: System usage related resource
  name: Opik System Usage API
  slug: opik-systemusage-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal topics operations
  name: Opik Topics API
  slug: opik-topics-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Generated view resources
  name: Opik Views API
  slug: opik-views-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Welcome wizard tracking resources
  name: Opik Welcome Wizard API
  slug: opik-welcomewizard-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Workspace permissions related resources
  name: Opik Workspace Permissions API
  slug: opik-workspacepermissions-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Agent Insights report results
  name: Opik Agent Insights API
  slug: opik-agent-insights-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal auto-first-run rollout enrollment
  name: Opik Agent Insights enrollment API
  slug: opik-agent-insights-enrollment-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Per-(workspace, project) Agent Insights report configuration
  name: Opik Agent Insights Jobs API
  slug: opik-agent-insights-jobs-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Free-form analytics SQL for Custom Charts
  name: Opik Analytics queries API
  slug: opik-analytics-queries-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal endpoints for the queries Ollie chart widgets run
  name: Opik Dashboard saved queries API
  slug: opik-dashboard-saved-queries-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Guardrail models a workspace trains on its own labelled data
  name: Opik Guardrail models API
  slug: opik-guardrail-models-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Workspace guardrail policy resources
  name: Opik Guardrail policies API
  slug: opik-guardrail-policies-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Custom model prices of the workspace's organization
  name: Opik Model Prices API
  slug: opik-model-prices-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Generic failure log for reports/jobs
  name: Opik Report Failures API
  slug: opik-report-failures-api
- baseURL: https://www.comet.com/opik/api
  baseurl_source: declared
  description: Internal endpoints to run free-form analytics SQL
  name: Opik System analytics queries API
  slug: opik-system-analytics-queries-api
artifact_total: 321
collections:
- collection_type: open
  name: Opik REST Agent Configs API
  slug: open-opik-agent-configs-api
- collection_type: open
  name: Opik REST AI Spend API
  slug: open-opik-ai-spend-api
- collection_type: open
  name: Opik REST Alerts API
  slug: open-opik-alerts-api
- collection_type: open
  name: Opik REST Annotation Queues API
  slug: open-opik-annotation-queues-api
- collection_type: open
  name: Opik REST Assertion Results API
  slug: open-opik-assertion-results-api
- collection_type: open
  name: Opik REST Attachments API
  slug: open-opik-attachments-api
- collection_type: open
  name: Opik REST Automation rule evaluators API
  slug: open-opik-automation-rule-evaluators-api
- collection_type: open
  name: Opik REST Chat Completions API
  slug: open-opik-chat-completions-api
- collection_type: open
  name: Opik REST Check API
  slug: open-opik-check-api
- collection_type: open
  name: Opik REST Dashboards API
  slug: open-opik-dashboards-api
- collection_type: open
  name: Opik REST Datasets API
  slug: open-opik-datasets-api
- collection_type: open
  name: Opik REST Environments API
  slug: open-opik-environments-api
- collection_type: open
  name: Opik REST Experiments API
  slug: open-opik-experiments-api
- collection_type: open
  name: Opik REST Feedback-definitions API
  slug: open-opik-feedback-definitions-api
- collection_type: open
  name: Opik REST Guardrails API
  slug: open-opik-guardrails-api
- collection_type: open
  name: Opik REST Insights Views API
  slug: open-opik-insights-views-api
- collection_type: open
  name: Opik REST Is Alive API
  slug: open-opik-is-alive-api
- collection_type: open
  name: Opik REST LLM Models API
  slug: open-opik-llm-models-api
- collection_type: open
  name: Opik REST LlmProviderKey API
  slug: open-opik-llmproviderkey-api
- collection_type: open
  name: Opik REST Manual Evaluation API
  slug: open-opik-manual-evaluation-api
- collection_type: open
  name: Opik REST MCP OAuth API
  slug: open-opik-mcp-oauth-api
- collection_type: open
  name: Opik REST Ollama API
  slug: open-opik-ollama-api
- collection_type: open
  name: Opik REST Ollie State API
  slug: open-opik-ollie-state-api
- collection_type: open
  name: Opik REST OpenTelemetry Ingestion API
  slug: open-opik-opentelemetry-ingestion-api
- collection_type: open
  name: Opik REST Optimizations API
  slug: open-opik-optimizations-api
- collection_type: open
  name: Opik REST Pairing API
  slug: open-opik-pairing-api
- collection_type: open
  name: Opik REST Projects API
  slug: open-opik-projects-api
- collection_type: open
  name: Opik REST Prompts API
  slug: open-opik-prompts-api
- collection_type: open
  name: Opik REST Redirect API
  slug: open-opik-redirect-api
- collection_type: open
  name: Opik REST Reports API
  slug: open-opik-reports-api
- collection_type: open
  name: Opik REST Retention Rules API
  slug: open-opik-retention-rules-api
- collection_type: open
  name: Opik REST Runners API
  slug: open-opik-runners-api
- collection_type: open
  name: Opik REST Service Toggles API
  slug: open-opik-service-toggles-api
- collection_type: open
  name: Opik REST Spans API
  slug: open-opik-spans-api
- collection_type: open
  name: Opik REST System usage API
  slug: open-opik-system-usage-api
- collection_type: open
  name: Opik REST Traces API
  slug: open-opik-traces-api
- collection_type: open
  name: Opik REST Welcome Wizard API
  slug: open-opik-welcome-wizard-api
- collection_type: open
  name: Opik REST Workspace permissions API
  slug: open-opik-workspace-permissions-api
- collection_type: open
  name: Opik REST Workspaces API
  slug: open-opik-workspaces-api
common:
- group: agent
  href: https://artifacts.apis.io/opik/agentic-access/opik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opik-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opik/rules/opik-rules.yml
  title: ''
  type: Spectral
  url: rules/opik-rules.yml
- group: design
  href: https://artifacts.apis.io/opik/rules/opik-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/opik-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/opik/json-ld/opik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opik-context.jsonld
- group: agent
  href: https://artifacts.apis.io/opik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opik/data-model/opik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opik-data-model.yml
- group: build
  href: https://artifacts.apis.io/opik/cli/opik-cli.yml
  title: ''
  type: CLI
  url: cli/opik-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.comet.com/
- group: auth
  href: https://artifacts.apis.io/opik/authentication/opik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opik-authentication.yml
- group: design
  href: https://artifacts.apis.io/opik/errors/opik-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opik-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opik/conformance/opik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opik-conformance.yml
- group: other
  href: https://artifacts.apis.io/opik/overlays/opik-alerts-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opik-alerts-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opik/llms/opik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opik-llms.txt
- group: agent
  href: https://artifacts.apis.io/opik/well-known/opik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opik-well-known.yml
- group: other
  href: https://artifacts.apis.io/opik/hosts/opik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opik-hosts.yml
- group: build
  href: https://artifacts.apis.io/opik/integrations/opik-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/opik-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/opik/packages/opik-packages.yml
  title: ''
  type: SDKs
  url: packages/opik-packages.yml
- group: build
  href: https://artifacts.apis.io/opik/packages/opik-packages.yml
  title: ''
  type: Packages
  url: packages/opik-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.comet.com/site/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comet.com/site/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.comet.com/site/about-us/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.comet.com/site/about-us/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.comet.com/docs/opik/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.comet.com/docs/opik/llms.txt
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/opik/overview
- group: other
  href: https://artifacts.apis.io/opik/capabilities/opik-capability-edges.yml
  title: Opik Business Capability Map
  type: CapabilityMap
  url: capabilities/opik-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/comet-ml/opik/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/comet-ml/opik/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/comet-ml/opik/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/comet-ml/opik/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/opik/security/opik-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/opik-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/opik/security/opik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.comet.com/site/products/opik/
- group: docs
  title: ''
  type: Documentation
  url: https://www.comet.com/docs/opik/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/comet-ml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comet-ml
- group: company
  title: ''
  type: Blog
  url: https://www.comet.com/site/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.comet.com/site/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.comet.com/
- group: other
  title: ''
  type: X
  url: https://x.com/cometml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.comet.com/docs/opik/changelog
- group: docs
  title: ''
  type: SDKDocumentation
  url: https://www.comet.com/docs/opik/python-sdk-reference/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/comet-ml/opik
- group: operate
  title: ''
  type: Slack
  url: https://chat.comet.com
- group: commercial
  href: https://artifacts.apis.io/opik/plans/opik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opik/rate-limits/opik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opik/finops/opik-finops.yml
  title: ''
  type: FinOps
  url: finops/opik-finops.yml
- group: design
  href: https://artifacts.apis.io/opik/vocabulary/opik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opik-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opik/json-ld/opik-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/opik-context.jsonld
- group: docs
  href: https://artifacts.apis.io/opik/json-schema/opik-trace.json
  title: ''
  type: JSONSchema
  url: json-schema/opik-trace.json
- group: docs
  href: https://artifacts.apis.io/opik/json-schema/opik-span.json
  title: ''
  type: JSONSchema
  url: json-schema/opik-span.json
- group: docs
  href: https://artifacts.apis.io/opik/json-schema/opik-experiment.json
  title: ''
  type: JSONSchema
  url: json-schema/opik-experiment.json
created: '2026-06-13'
description: Opik is an open-source LLM evaluation, testing, and tracing platform developed by Comet ML that enables developers to debug, evaluate, and monitor LLM applications, RAG systems, and agentic workflows. The platform provides a REST API for logging traces and spans, running automated evaluations with LLM-as-a-judge metrics, managing datasets and experiments, and tracking production performance. Opik supports over 40 framework integrations including LangChain, LlamaIndex, and OpenAI, and is available as a self-hosted open-source deployment or as a managed cloud service on Comet's platform.
examples:
- key_count: 18
  name: Opik Experiment Example
  slug: opik-experiment-example
- key_count: 21
  name: Opik Span Example
  slug: opik-span-example
- key_count: 18
  name: Opik Trace Example
  slug: opik-trace-example
finops:
- has_sources: true
  method: derived
  name: Opik Finops
  primary_unit: user
  service_category: ''
  slug: opik-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opik.png
json_schemas:
- name: ActivateRequest
  property_count: 2
  slug: opik-activate-request
- name: AgentBlueprint_Public
  property_count: 10
  slug: opik-agent-blueprint-public
- name: AgentConfigCreate_Write
  property_count: 4
  slug: opik-agent-config-create-write
- name: AgentConfigEnvSetByName
  property_count: 1
  slug: opik-agent-config-env-set-by-name
- name: AgentConfigEnvUpdate
  property_count: 2
  slug: opik-agent-config-env-update
- name: AgentConfigRemoveValues
  property_count: 3
  slug: opik-agent-config-remove-values
- name: AgentInsightsGuidanceUpdate
  property_count: 1
  slug: opik-agent-insights-guidance-update
- name: AgentInsightsIssuePage
  property_count: 4
  slug: opik-agent-insights-issue-page
- name: AgentInsightsIssueUpdate
  property_count: 3
  slug: opik-agent-insights-issue-update
- name: AgentInsightsIssueWithDetails
  property_count: 16
  slug: opik-agent-insights-issue-with-details
- name: AgentInsightsJob
  property_count: 18
  slug: opik-agent-insights-job
- name: AgentInsightsJobUpdate
  property_count: 1
  slug: opik-agent-insights-job-update
- name: Agent Insights Jobs_triggerAgentInsightsJob_Response_202
  property_count: 0
  slug: opik-agent-insights-jobs-trigger-agent-insights-job-response-202
- name: AgentInsightsReport
  property_count: 3
  slug: opik-agent-insights-report
- name: AlertPage_Public
  property_count: 5
  slug: opik-alert-page-public
- name: Alert_Public
  property_count: 12
  slug: opik-alert-public
- name: Alert_Write
  property_count: 8
  slug: opik-alert-write
- name: AnalyticsQueryRequest
  property_count: 1
  slug: opik-analytics-query-request
- name: AnalyticsQueryResponse
  property_count: 1
  slug: opik-analytics-query-response
- name: AnnotationQueueBatch_Write
  property_count: 1
  slug: opik-annotation-queue-batch-write
- name: AnnotationQueuePage_Public
  property_count: 5
  slug: opik-annotation-queue-page-public
- name: AnnotationQueue_Public
  property_count: 18
  slug: opik-annotation-queue-public
- name: AnnotationQueueUpdate
  property_count: 7
  slug: opik-annotation-queue-update
- name: AnnotationQueue_Write
  property_count: 10
  slug: opik-annotation-queue-write
- name: AssertionResultBatch
  property_count: 2
  slug: opik-assertion-result-batch
- name: AttachmentPage
  property_count: 5
  slug: opik-attachment-page
- name: AuthDetailsHolder
  property_count: 0
  slug: opik-auth-details-holder
- name: AuthorizationServerMetadata
  property_count: 9
  slug: opik-authorization-server-metadata
- name: AuthorizeContext
  property_count: 4
  slug: opik-authorize-context
- name: AutomationRuleEvaluatorPage_Public
  property_count: 5
  slug: opik-automation-rule-evaluator-page-public
- name: AutomationRuleEvaluator_Public
  property_count: 13
  slug: opik-automation-rule-evaluator-public
- name: AutomationRuleEvaluatorUpdate
  property_count: 7
  slug: opik-automation-rule-evaluator-update
- name: AutomationRuleEvaluator_Write
  property_count: 7
  slug: opik-automation-rule-evaluator-write
- name: BatchDelete
  property_count: 1
  slug: opik-batch-delete
- name: BiInformationResponse
  property_count: 1
  slug: opik-bi-information-response
- name: BlueprintPage_History
  property_count: 4
  slug: opik-blueprint-page-history
- name: BridgeCommandResultRequest
  property_count: 4
  slug: opik-bridge-command-result-request
- name: BridgeCommand
  property_count: 12
  slug: opik-bridge-command
- name: ChatCompletionRequest
  property_count: 27
  slug: opik-chat-completion-request
- name: ChatCompletionResponse
  property_count: 7
  slug: opik-chat-completion-response
- name: ClientRegistrationRequest
  property_count: 6
  slug: opik-client-registration-request
- name: ClientRegistrationResponse
  property_count: 11
  slug: opik-client-registration-response
- name: CompleteMultipartUploadRequest
  property_count: 9
  slug: opik-complete-multipart-upload-request
- name: ConsentRequest
  property_count: 9
  slug: opik-consent-request
- name: ConsentResponse
  property_count: 1
  slug: opik-consent-response
- name: CreateLocalRunnerJobRequest
  property_count: 7
  slug: opik-create-local-runner-job-request
- name: CreatePromptVersion_Detail
  property_count: 5
  slug: opik-create-prompt-version-detail
- name: CreateSessionRequest
  property_count: 4
  slug: opik-create-session-request
- name: CreateSessionResponse
  property_count: 2
  slug: opik-create-session-response
- name: CustomModelPriceHistoryPage
  property_count: 4
  slug: opik-custom-model-price-history-page
- name: CustomModelPriceList
  property_count: 2
  slug: opik-custom-model-price-list
- name: CustomModelPriceReplaceResult
  property_count: 7
  slug: opik-custom-model-price-replace-result
- name: CustomModelPriceReplace
  property_count: 2
  slug: opik-custom-model-price-replace
- name: CustomModelPriceResolution
  property_count: 7
  slug: opik-custom-model-price-resolution
- name: CustomModelPriceResolveRequest
  property_count: 3
  slug: opik-custom-model-price-resolve-request
- name: DashboardPage_Public
  property_count: 5
  slug: opik-dashboard-page-public
- name: Dashboard_Public
  property_count: 13
  slug: opik-dashboard-public
- name: DashboardSavedQuery
  property_count: 5
  slug: opik-dashboard-saved-query
- name: DashboardUpdate_Public
  property_count: 4
  slug: opik-dashboard-update-public
- name: DashboardWidgetQueryRequest
  property_count: 4
  slug: opik-dashboard-widget-query-request
- name: Dashboard_Write
  property_count: 6
  slug: opik-dashboard-write
- name: DatasetItemBatch_Write
  property_count: 8
  slug: opik-dataset-item-batch-write
- name: DatasetItem_Public
  property_count: 17
  slug: opik-dataset-item-public
- name: DatasetItem
  property_count: 17
  slug: opik-dataset-item
- name: DatasetItemsDelete
  property_count: 4
  slug: opik-dataset-items-delete
- name: Dataset_Public
  property_count: 20
  slug: opik-dataset-public
- name: DatasetVersion_Public
  property_count: 18
  slug: opik-dataset-version-public
- name: DeleteIdsHolder
  property_count: 1
  slug: opik-delete-ids-holder
- name: EnvironmentPage_Public
  property_count: 5
  slug: opik-environment-page-public
- name: Environment_Public
  property_count: 9
  slug: opik-environment-public
- name: EnvironmentUpdate
  property_count: 4
  slug: opik-environment-update
- name: Environment_Write
  property_count: 5
  slug: opik-environment-write
- name: ErrorMessage
  property_count: 3
  slug: opik-error-message
- name: ExperimentItemBulkUpload_ExperimentItemBulkWriteView
  property_count: 5
  slug: opik-experiment-item-bulk-upload-experiment-item-bulk-write-view
- name: ExperimentItem_Public
  property_count: 10
  slug: opik-experiment-item-public
- name: ExperimentItem
  property_count: 23
  slug: opik-experiment-item
- name: Experiment_Public
  property_count: 33
  slug: opik-experiment-public
- name: ExperimentUpdate
  property_count: 8
  slug: opik-experiment-update
- name: Experiment_Write
  property_count: 15
  slug: opik-experiment-write
- name: Experiment
  property_count: 20
  slug: opik-experiment
- name: Feedback_Create
  property_count: 0
  slug: opik-feedback-create
- name: FeedbackDefinitionPage_Public
  property_count: 4
  slug: opik-feedback-definition-page-public
- name: Feedback-definitions_createFeedbackDefinition_Response_201
  property_count: 0
  slug: opik-feedback-definitions-create-feedback-definition-response-201
- name: Feedback_Public
  property_count: 8
  slug: opik-feedback-public
- name: FeedbackScore
  property_count: 10
  slug: opik-feedback-score
- name: Feedback_Update
  property_count: 0
  slug: opik-feedback-update
- name: GenerateReportResponse
  property_count: 1
  slug: opik-generate-report-response
- name: GuardrailBatch_Write
  property_count: 1
  slug: opik-guardrail-batch-write
- name: GuardrailModel
  property_count: 10
  slug: opik-guardrail-model
- name: Guardrail policies_createGuardrailPolicy_Response_201
  property_count: 0
  slug: opik-guardrail-policies-create-guardrail-policy-response-201
- name: GuardrailPolicyPage_Public
  property_count: 5
  slug: opik-guardrail-policy-page-public
- name: GuardrailPolicy_Public
  property_count: 9
  slug: opik-guardrail-policy-public
- name: GuardrailPolicy_Write
  property_count: 5
  slug: opik-guardrail-policy-write
- name: GuardrailTrainingRun
  property_count: 11
  slug: opik-guardrail-training-run
- name: JsonNode
  property_count: 0
  slug: opik-json-node
- name: LocalRunnerJobResultRequest
  property_count: 4
  slug: opik-local-runner-job-result-request
- name: LocalRunnerJob
  property_count: 17
  slug: opik-local-runner-job
- name: LocalRunner
  property_count: 9
  slug: opik-local-runner
- name: LockResponse
  property_count: 4
  slug: opik-lock-response
- name: LogPage
  property_count: 4
  slug: opik-log-page
- name: ManualEvaluationRequest
  property_count: 4
  slug: opik-manual-evaluation-request
- name: ManualEvaluationResponse
  property_count: 2
  slug: opik-manual-evaluation-response
- name: ModelParams
  property_count: 14
  slug: opik-model-params
- name: OllamaConnectionTestResponse
  property_count: 3
  slug: opik-ollama-connection-test-response
- name: OllamaInstanceBaseUrlRequest
  property_count: 2
  slug: opik-ollama-instance-base-url-request
- name: OllamaModel
  property_count: 4
  slug: opik-ollama-model
- name: OllieReportPage
  property_count: 4
  slug: opik-ollie-report-page
- name: OnlineScoringStatusList
  property_count: 1
  slug: opik-online-scoring-status-list
- name: OptimizationPage_Public
  property_count: 5
  slug: opik-optimization-page-public
- name: Optimization_Public
  property_count: 23
  slug: opik-optimization-public
- name: OptimizationStudioLog
  property_count: 3
  slug: opik-optimization-studio-log
- name: OptimizationUpdate
  property_count: 2
  slug: opik-optimization-update
- name: Optimization_Write
  property_count: 10
  slug: opik-optimization-write
- name: Project_Detailed
  property_count: 18
  slug: opik-project-detailed
- name: ProjectMetricRequest_Public
  property_count: 8
  slug: opik-project-metric-request-public
- name: ProjectMetricResponse_Public
  property_count: 4
  slug: opik-project-metric-response-public
- name: Project_Public
  property_count: 9
  slug: opik-project-public
- name: ProjectTopics
  property_count: 11
  slug: opik-project-topics
- name: Prompt_Detail
  property_count: 13
  slug: opik-prompt-detail
- name: PromptVersionBatchUpdate
  property_count: 3
  slug: opik-prompt-version-batch-update
- name: PromptVersion_Detail
  property_count: 16
  slug: opik-prompt-version-detail
- name: PromptVersionRetrieve_Detail
  property_count: 5
  slug: opik-prompt-version-retrieve-detail
- name: Prompt_Write
  property_count: 11
  slug: opik-prompt-write
- name: ProviderApiKeyPage_Public
  property_count: 4
  slug: opik-provider-api-key-page-public
- name: ProviderApiKey_Public
  property_count: 13
  slug: opik-provider-api-key-public
- name: ProviderApiKeyUpdate
  property_count: 6
  slug: opik-provider-api-key-update
- name: ProviderApiKey_Write
  property_count: 7
  slug: opik-provider-api-key-write
- name: ReportCompleteRequest
  property_count: 4
  slug: opik-report-complete-request
- name: ReportFailurePage
  property_count: 4
  slug: opik-report-failure-page
- name: ReportFailure
  property_count: 9
  slug: opik-report-failure
- name: Report Failures_createReportFailure_Response_201
  property_count: 0
  slug: opik-report-failures-create-report-failure-response-201
- name: ReportPreference
  property_count: 6
  slug: opik-report-preference
- name: Request
  property_count: 2
  slug: opik-request
- name: Response
  property_count: 5
  slug: opik-response
- name: Result
  property_count: 3
  slug: opik-result
- name: RetentionRulePage_Public
  property_count: 4
  slug: opik-retention-rule-page-public
- name: RetentionRule_Public
  property_count: 13
  slug: opik-retention-rule-public
- name: RetentionRule_Write
  property_count: 4
  slug: opik-retention-rule-write
- name: ScopedAnalyticsQueryRequest
  property_count: 2
  slug: opik-scoped-analytics-query-request
- name: ServiceTogglesConfig
  property_count: 31
  slug: opik-service-toggles-config
- name: SpanBatchUpdate
  property_count: 3
  slug: opik-span-batch-update
- name: Span_Public
  property_count: 29
  slug: opik-span-public
- name: SpanSearchStreamRequest_Public
  property_count: 11
  slug: opik-span-search-stream-request-public
- name: SpanUpdate
  property_count: 21
  slug: opik-span-update
- name: Span_Write
  property_count: 22
  slug: opik-span-write
- name: Span
  property_count: 24
  slug: opik-span
- name: SpansCountResponse
  property_count: 1
  slug: opik-spans-count-response
- name: SpendBreakdownResponse
  property_count: 12
  slug: opik-spend-breakdown-response
- name: SpendCompositionResponse
  property_count: 4
  slug: opik-spend-composition-response
- name: SpendMetricRequest
  property_count: 7
  slug: opik-spend-metric-request
- name: SpendRecommendationsResponse
  property_count: 2
  slug: opik-spend-recommendations-response
- name: SpendUserPage
  property_count: 5
  slug: opik-spend-user-page
- name: StartMultipartUploadRequest
  property_count: 8
  slug: opik-start-multipart-upload-request
- name: StartMultipartUploadResponse
  property_count: 2
  slug: opik-start-multipart-upload-response
- name: TokenResponse
  property_count: 6
  slug: opik-token-response
- name: Topics_resetWorkspaceTopics_Response_200
  property_count: 0
  slug: opik-topics-reset-workspace-topics-response-200
- name: Topics_runProjectTopicsNight_Response_202
  property_count: 0
  slug: opik-topics-run-project-topics-night-response-202
- name: Topics_runProjectTopics_Response_202
  property_count: 0
  slug: opik-topics-run-project-topics-response-202
- name: TraceCountResponse
  property_count: 1
  slug: opik-trace-count-response
- name: Trace_Public
  property_count: 31
  slug: opik-trace-public
- name: TraceSearchStreamRequest_Public
  property_count: 10
  slug: opik-trace-search-stream-request-public
- name: TraceThread
  property_count: 20
  slug: opik-trace-thread
- name: TraceThreadSearchStreamRequest
  property_count: 9
  slug: opik-trace-thread-search-stream-request
- name: TraceUpdate
  property_count: 15
  slug: opik-trace-update
- name: Trace_Write
  property_count: 15
  slug: opik-trace-write
- name: Trace
  property_count: 21
  slug: opik-trace
- name: UsageByWorkspaceProjectUserResponse
  property_count: 1
  slug: opik-usage-by-workspace-project-user-response
- name: UsageProjectsRequest
  property_count: 4
  slug: opik-usage-projects-request
- name: UsageProjectsResponse
  property_count: 1
  slug: opik-usage-projects-response
- name: ViewCreate
  property_count: 10
  slug: opik-view-create
- name: View
  property_count: 10
  slug: opik-view
- name: ViewUpdate
  property_count: 2
  slug: opik-view-update
- name: ViewVersionCreate
  property_count: 7
  slug: opik-view-version-create
- name: ViewVersionPage
  property_count: 4
  slug: opik-view-version-page
- name: ViewVersion
  property_count: 11
  slug: opik-view-version
- name: WebhookExamples
  property_count: 1
  slug: opik-webhook-examples
- name: WebhookTestResult
  property_count: 4
  slug: opik-webhook-test-result
- name: WelcomeWizardSubmission
  property_count: 4
  slug: opik-welcome-wizard-submission
- name: WelcomeWizardTracking
  property_count: 1
  slug: opik-welcome-wizard-tracking
- name: WorkspaceConfiguration
  property_count: 3
  slug: opik-workspace-configuration
- name: WorkspaceMetricsSummaryRequest
  property_count: 4
  slug: opik-workspace-metrics-summary-request
- name: WorkspaceMetricsSummaryResponse
  property_count: 1
  slug: opik-workspace-metrics-summary-response
- name: WorkspaceNameHolder
  property_count: 1
  slug: opik-workspace-name-holder
- name: WorkspaceSpanMetricRequest
  property_count: 8
  slug: opik-workspace-span-metric-request
- name: WorkspaceTokenUsageNamesRequest
  property_count: 1
  slug: opik-workspace-token-usage-names-request
- name: WorkspaceUserPermissions
  property_count: 3
  slug: opik-workspace-user-permissions
- name: WorkspaceVersion
  property_count: 1
  slug: opik-workspace-version
jsonld:
- class_count: 0
  name: Opik Context
  property_count: 56
  slug: opik-context
layout: provider
modified: '2026-06-13'
name: Opik
nav: Providers
network: true
overview: 'Opik publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 77 APIs, including Agent Configs API, AI Spend API, Alerts API, and 74 more. Tagged areas include LLM, Evaluation, Observability, Tracing, and Open Source.


  The Opik catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Opik''s developer surface includes CLI, authentication, getting-started guide, API reference, documentation, engineering blog, pricing, and 45 more developer resources.'
plans:
- name: Opik Plans Pricing
  plan_count: 7
  slug: opik-plans-pricing
- name: Opik Price Estimates
  plan_count: 0
  slug: opik-price-estimates
random_paper: 35
rate_limits:
- limit_count: 15
  name: Opik Rate Limits
  slug: opik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Opik — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: opik-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Opik API Rules
  rule_count: 53
  severity_counts:
    error: 32
    hint: 0
    info: 5
    warn: 16
  slug: opik-rules
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: base
      contribution: 0.28
      facet: open_source
      score: 65.7
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 62.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.11
  coverage:
    artifact_dirs: 39
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 62.6
    developer_ergonomics: 65.7
    discoverability: 82.1
    operational_transparency: 61.9
  open_source:
    applies: true
    score: 65.7
  previous_composite: 67.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 77
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/opik/opik-2026-06-20T191101.png
security:
- kind: authentication
  name: Opik Authentication
  slug: opik-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Opik Domain Security
  slug: opik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opik Trust Center
  slug: opik-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: opik-create-and-run-experiment
  slug: opik-create-and-run-experiment
  url: https://artifacts.apis.io/opik/skills/opik-create-and-run-experiment.md
- name: opik-create-dataset-with-items
  slug: opik-create-dataset-with-items
  url: https://artifacts.apis.io/opik/skills/opik-create-dataset-with-items.md
- name: opik-list-project-resources
  slug: opik-list-project-resources
  url: https://artifacts.apis.io/opik/skills/opik-list-project-resources.md
- name: opik-runner-job-execution
  slug: opik-runner-job-execution
  url: https://artifacts.apis.io/opik/skills/opik-runner-job-execution.md
slug: opik
tags:
- LLM
- Evaluation
- Observability
- Tracing
- Open Source
- LLMOps
- RAG
- Artificial Intelligence
- Machine Learning
- Monitoring
website: https://www.comet.com/site/products/opik/
---
