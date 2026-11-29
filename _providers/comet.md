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
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Agent configuration management
  name: Comet Agent Configs API
  slug: comet-agent-configs-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Agent Insights report results
  name: Comet Agent Insights API
  slug: comet-agent-insights-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Per-(workspace, project) Agent Insights report configuration
  name: Comet Agent Insights Jobs API
  slug: comet-agent-insights-jobs-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Alert resources
  name: Comet Alerts API
  slug: comet-alerts-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Private annotation queue operations
  name: Comet Annotation Queues API
  slug: comet-annotation-queues-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Assertion result related resources
  name: Comet Assertion Results API
  slug: comet-assertion-results-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Attachments related resources
  name: Comet Attachments API
  slug: comet-attachments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Automation rule evaluators resource
  name: Comet Automation rule evaluators API
  slug: comet-automation-rule-evaluators-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Chat Completions related resources
  name: Comet Chat Completions API
  slug: comet-chat-completions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Access check resources
  name: Comet Check API
  slug: comet-check-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace Dashboard resources
  name: Comet Dashboards API
  slug: comet-dashboards-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Dataset resources
  name: Comet Datasets API
  slug: comet-datasets-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Environment related resources
  name: Comet Environments API
  slug: comet-environments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Experiment resources
  name: Comet Experiments API
  slug: comet-experiments-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Feedback definitions related resources
  name: Comet Feedback-definitions API
  slug: comet-feedback-definitions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Guardrails related resources
  name: Comet Guardrails API
  slug: comet-guardrails-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Insights View resources
  name: Comet Insights Views API
  slug: comet-insights-views-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Is Alive API from Comet — 2 operation(s) for is alive.
  name: Comet Is Alive API
  slug: comet-is-alive-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: LLM model registry resources
  name: Comet LLM Models API
  slug: comet-llm-models-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: LLM Provider Key
  name: Comet LlmProviderKey API
  slug: comet-llmproviderkey-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Manual evaluation resources for traces, threads, and spans
  name: Comet Manual Evaluation API
  slug: comet-manual-evaluation-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: MCP OAuth 2.1 Authorization Server resources
  name: Comet MCP OAuth API
  slug: comet-mcp-oauth-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollama provider configuration endpoints with OpenAI-compatible API support.
  name: Comet Ollama API
  slug: comet-ollama-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollie pod state persistence
  name: Comet Ollie State API
  slug: comet-ollie-state-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Resource to ingest Traces and Spans via OpenTelemetry
  name: Comet OpenTelemetry Ingestion API
  slug: comet-opentelemetry-ingestion-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Optimization resources
  name: Comet Optimizations API
  slug: comet-optimizations-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Pairing sessions for the `opik connect` and `opik endpoint` CLI commands
  name: Comet Pairing API
  slug: comet-pairing-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Project related resources
  name: Comet Projects API
  slug: comet-projects-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Prompt resources
  name: Comet Prompts API
  slug: comet-prompts-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Redirects for SDK generated links
  name: Comet Redirect API
  slug: comet-redirect-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Generic failure log for reports/jobs
  name: Comet Report Failures API
  slug: comet-report-failures-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Ollie daily report management
  name: Comet Reports API
  slug: comet-reports-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Data retention rule management
  name: Comet Retention Rules API
  slug: comet-retention-rules-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Local runner management endpoints
  name: Comet Runners API
  slug: comet-runners-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Service Toggles resources
  name: Comet Service Toggles API
  slug: comet-service-toggles-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Span related resources
  name: Comet Spans API
  slug: comet-spans-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Internal endpoint to run Agent Insights free-form SQL
  name: Comet System analytics queries API
  slug: comet-system-analytics-queries-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: System usage related resource
  name: Comet System usage API
  slug: comet-system-usage-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Trace related resources
  name: Comet Traces API
  slug: comet-traces-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Welcome wizard tracking resources
  name: Comet Welcome Wizard API
  slug: comet-welcome-wizard-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace permissions related resources
  name: Comet Workspace permissions API
  slug: comet-workspace-permissions-api
- baseURL: https://www.comet.com/opik/api/v1
  baseurl_source: declared
  description: Workspace related resources
  name: Comet Workspaces API
  slug: comet-workspaces-api
- description: 'The Comet REST API exposes read endpoints (workspace, project, experiment data), write endpoints (data submission), and Model Production Monitoring (MPM) endpoints. Authentication uses an API key via '
  name: Comet REST API
  slug: comet-rest-api
- description: Opik is Comet's open-source GenAI observability product. It provides spans-based tracing, evaluations, prompt management, and dataset features over an HTTP API and Python SDK. Self-hostable.
  name: Opik (GenAI Observability)
  slug: opik
artifact_total: 97
collections:
- collection_type: open
  name: Opik REST Agent Configs API
  slug: open-comet-agent-configs-api
- collection_type: open
  name: Opik REST Agent Insights API
  slug: open-comet-agent-insights-api
- collection_type: open
  name: Opik REST Agent Insights Jobs API
  slug: open-comet-agent-insights-jobs-api
- collection_type: open
  name: Opik REST Alerts API
  slug: open-comet-alerts-api
- collection_type: open
  name: Opik REST Annotation Queues API
  slug: open-comet-annotation-queues-api
- collection_type: open
  name: Opik REST Assertion Results API
  slug: open-comet-assertion-results-api
- collection_type: open
  name: Opik REST Attachments API
  slug: open-comet-attachments-api
- collection_type: open
  name: Opik REST Automation rule evaluators API
  slug: open-comet-automation-rule-evaluators-api
- collection_type: open
  name: Opik REST Chat Completions API
  slug: open-comet-chat-completions-api
- collection_type: open
  name: Opik REST Check API
  slug: open-comet-check-api
- collection_type: open
  name: Opik REST Dashboards API
  slug: open-comet-dashboards-api
- collection_type: open
  name: Opik REST Datasets API
  slug: open-comet-datasets-api
- collection_type: open
  name: Opik REST Environments API
  slug: open-comet-environments-api
- collection_type: open
  name: Opik REST Experiments API
  slug: open-comet-experiments-api
- collection_type: open
  name: Opik REST Feedback-definitions API
  slug: open-comet-feedback-definitions-api
- collection_type: open
  name: Opik REST Guardrails API
  slug: open-comet-guardrails-api
- collection_type: open
  name: Opik REST Insights Views API
  slug: open-comet-insights-views-api
- collection_type: open
  name: Opik REST Is Alive API
  slug: open-comet-is-alive-api
- collection_type: open
  name: Opik REST LLM Models API
  slug: open-comet-llm-models-api
- collection_type: open
  name: Opik REST LlmProviderKey API
  slug: open-comet-llmproviderkey-api
- collection_type: open
  name: Opik REST Manual Evaluation API
  slug: open-comet-manual-evaluation-api
- collection_type: open
  name: Opik REST MCP OAuth API
  slug: open-comet-mcp-oauth-api
- collection_type: open
  name: Opik REST Ollama API
  slug: open-comet-ollama-api
- collection_type: open
  name: Opik REST Ollie State API
  slug: open-comet-ollie-state-api
- collection_type: open
  name: Opik REST OpenTelemetry Ingestion API
  slug: open-comet-opentelemetry-ingestion-api
- collection_type: open
  name: Opik REST Optimizations API
  slug: open-comet-optimizations-api
- collection_type: open
  name: Opik REST Pairing API
  slug: open-comet-pairing-api
- collection_type: open
  name: Opik REST Projects API
  slug: open-comet-projects-api
- collection_type: open
  name: Opik REST Prompts API
  slug: open-comet-prompts-api
- collection_type: open
  name: Opik REST Redirect API
  slug: open-comet-redirect-api
- collection_type: open
  name: Opik REST Report Failures API
  slug: open-comet-report-failures-api
- collection_type: open
  name: Opik REST Reports API
  slug: open-comet-reports-api
- collection_type: open
  name: Opik REST Retention Rules API
  slug: open-comet-retention-rules-api
- collection_type: open
  name: Opik REST Runners API
  slug: open-comet-runners-api
- collection_type: open
  name: Opik REST Service Toggles API
  slug: open-comet-service-toggles-api
- collection_type: open
  name: Opik REST Spans API
  slug: open-comet-spans-api
- collection_type: open
  name: Opik REST System analytics queries API
  slug: open-comet-system-analytics-queries-api
- collection_type: open
  name: Opik REST System usage API
  slug: open-comet-system-usage-api
- collection_type: open
  name: Opik REST Traces API
  slug: open-comet-traces-api
- collection_type: open
  name: Opik REST Welcome Wizard API
  slug: open-comet-welcome-wizard-api
- collection_type: open
  name: Opik REST Workspace permissions API
  slug: open-comet-workspace-permissions-api
- collection_type: open
  name: Opik REST Workspaces API
  slug: open-comet-workspaces-api
common:
- group: operate
  href: https://artifacts.apis.io/comet/rate-limits/comet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comet/plans/comet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comet-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.comet.com/
- group: other
  href: https://artifacts.apis.io/comet/capabilities/comet-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/comet-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/comet/overlays/comet-opik-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/comet-opik-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/comet/security/comet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/comet-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.comet.com/
- group: auth
  href: https://artifacts.apis.io/comet/security/comet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comet-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.comet.com/docs/opik/
- group: docs
  title: ''
  type: Documentation
  url: https://www.comet.com/docs/opik/
- group: docs
  title: ''
  type: APIReference
  url: https://www.comet.com/docs/opik/reference/rest-api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.comet.com/docs/opik/quickstart
- group: operate
  title: ''
  type: Support
  url: https://github.com/comet-ml/opik/issues
- group: company
  title: ''
  type: Blog
  url: https://www.comet.com/site/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/comet-ml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.comet.com/site/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.comet.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.comet.com/site/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comet.com/site/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.comet.com/
- group: agent
  href: https://artifacts.apis.io/comet/llms/comet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comet-llms.txt
- group: build
  href: https://artifacts.apis.io/comet/packages/comet-packages.yml
  title: ''
  type: Packages
  url: packages/comet-packages.yml
- group: build
  href: https://artifacts.apis.io/comet/packages/comet-packages.yml
  title: ''
  type: SDKs
  url: packages/comet-packages.yml
- group: build
  href: https://artifacts.apis.io/comet/cli/comet-cli.yml
  title: ''
  type: CLI
  url: cli/comet-cli.yml
- group: agent
  href: https://artifacts.apis.io/comet/mcp/comet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/comet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/comet/changelog/comet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comet-changelog.yml
- group: start
  title: ''
  type: Portal
  url: https://www.comet.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.comet.com/site/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/comet/terms/comet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comet/privacy/comet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comet/eligibility/comet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comet/ai-preferences/comet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comet/data-license/comet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comet-data-license.yml
created: '2026-07-17'
description: 'Comet is an enterprise AI/ML developer platform used by over 150,000 developers and organizations including Netflix, Uber, and Autodesk. Its flagship open-source product, Opik, is an LLM observability, evaluation, and optimization suite for building, testing, and monitoring generative AI applications, RAG systems, and agentic workflows — with tracing, automated LLM-as-a-judge and heuristic evaluations, prompt management and optimization, and production dashboards. Comet also provides classic MLOps tooling for experiment management, model registry, artifacts, and production monitoring. Opik exposes a full REST API, Python and TypeScript SDKs, a CLI, and an official Model Context Protocol (MCP) server, and runs on Comet Cloud, self-hosted (Docker/Kubernetes), or enterprise deployments. Sector: ai-enterprise-software.'
finops:
- has_sources: true
  method: derived
  name: Comet Finops
  primary_unit: user
  service_category: ''
  slug: comet-finops
  template: false
image: https://cdn.comet.com/img/facebook-1200x630.png
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for Opik. Connects MCP hosts (Claude Code, Cursor, VS Code Copilot) directly to an Opik workspace to read traces/spans/experiments/prompts, score outputs, save p
  name: Comet MCP Server
  slug: opik-mcp
modified: '2026-07-18'
name: Comet
nav: Providers
network: true
overview: 'Comet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Agent Configs API, Agent Insights API, Agent Insights Jobs API, and 41 more. Tagged areas include Company, Ai Enterprise Software, LLM Observability, LLMOps, and MLOps.


  The Comet catalog on APIs.io includes 1 Spectral governance ruleset.


  Comet''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Comet Plans Pricing
  plan_count: 7
  slug: comet-plans-pricing
- name: Comet Price Estimates
  plan_count: 0
  slug: comet-price-estimates
random_paper: 16
rate_limits:
- limit_count: 15
  name: Comet Rate Limits
  slug: comet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Comet API Rules
  rule_count: 57
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 16
  slug: comet-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 17.9
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.1
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 73.2
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 65.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/comet/comet-2026-07-25T210115.png
security:
- kind: authentication
  name: Comet Authentication
  slug: comet-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Comet Domain Security
  slug: comet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Comet Trust Center
  slug: comet-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: Log and score LLM traces in Opik
  slug: comet-log-and-evaluate-traces
- name: Run a dataset-backed evaluation experiment in Opik
  slug: comet-run-dataset-experiment
slug: comet
tags:
- Company
- Ai Enterprise Software
- LLM Observability
- LLMOps
- MLOps
- Evaluation
- Experiment Tracking
- Model Monitoring
- Prompt Management
- Agents
- Open Source
- Machine Learning
- Generative AI
website: https://www.comet.com/
---
