---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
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
  score: 45.0
  scored_at: '2026-11-28'
api_count: 1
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
artifact_total: 92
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
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/opik/overview
- group: other
  href: https://artifacts.apis.io/opik/capabilities/opik-capability-edges.yml
  title: ''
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
  title: ''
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
- name: Experiment
  property_count: 20
  slug: opik-experiment
- name: Span
  property_count: 24
  slug: opik-span
- name: Trace
  property_count: 21
  slug: opik-trace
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
overview: 'Opik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Agent Configs API, AI Spend API, Alerts API, and 36 more. Tagged areas include LLM, Evaluation, Observability, Tracing, and Open Source.


  The Opik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opik''s developer surface includes documentation, engineering blog, pricing, changelog, and 24 more developer resources.'
plans:
- name: Opik Plans Pricing
  plan_count: 7
  slug: opik-plans-pricing
- name: Opik Price Estimates
  plan_count: 0
  slug: opik-price-estimates
random_paper: 19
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
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: base
      contribution: 0.49
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 45.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 79.8
    catalog_earned_first_party: 24.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 23.5
    contract_quality: 55.8
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 61.9
  open_source:
    applies: true
    score: 50.0
  previous_composite: 47.3
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/opik/opik-2026-06-20T191101.png
security:
- kind: domain-security
  name: Opik Domain Security
  slug: opik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Opik Trust Center
  slug: opik-trust-center
  summary_line: SOC 2, ISO 27001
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
