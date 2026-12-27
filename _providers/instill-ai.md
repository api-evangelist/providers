---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Instill AI Agentic Access
  operation_count: 102
  slug: instill-ai-agentic-access
  summary_line: 102 operations · 49 acting
api_count: 1
apis:
- baseURL: https://api.instill-ai.com
  baseurl_source: declared
  description: Data orchestration for unified unstructured data representation.
  name: Instill AI Artifact API
  slug: instill-ai-artifact-api
- baseURL: https://api.instill-ai.com
  baseurl_source: declared
  description: Connections to 3rd party apps for use in pipelines.
  name: Instill AI Connection API
  slug: instill-ai-connection-api
- baseURL: https://api.instill-ai.com
  baseurl_source: declared
  description: Integration definitions for creating connections.
  name: Instill AI Integration API
  slug: instill-ai-integration-api
- baseURL: https://api.instill-ai.com
  baseurl_source: declared
  description: Resource usage metrics.
  name: Instill AI Metrics API
  slug: instill-ai-metrics-api
- baseURL: https://api.instill-ai.com
  baseurl_source: declared
  description: AI Model orchestration
  name: Instill AI Model API
  slug: instill-ai-model-api
- baseURL: https://api.instill-ai.com
  baseurl_source: declared
  description: Namespaces (e.g. User, Organization) that structure the resource hierarchy.
  name: Instill AI Namespace API
  slug: instill-ai-namespace-api
- baseURL: https://api.instill-ai.com
  baseurl_source: declared
  description: Pipeline orchestration.
  name: Instill AI Pipeline API
  slug: instill-ai-pipeline-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/instill-ai/capabilities/instill-ai-capability-edges.yml
  title: Instill AI Business Capability Map
  type: CapabilityMap
  url: capabilities/instill-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instill-ai/agentic-access/instill-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instill-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/rules/instill-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/instill-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/rules/instill-ai-protobufs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/instill-ai-protobufs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/vocabulary/instill-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instill-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/instill-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/data-model/instill-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instill-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/instill-ai/cli/instill-ai-cli.yml
  title: ''
  type: CLI
  url: cli/instill-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/conventions/instill-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instill-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/lifecycle/instill-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/instill-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/errors/instill-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instill-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instill-ai/conformance/instill-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instill-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-usage-v1beta-usage.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-usage-v1beta-usage.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-pipeline-v1beta-secret.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-pipeline-v1beta-secret.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-pipeline-v1beta-pipeline_private_service.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-pipeline-v1beta-pipeline_private_service.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-pipeline-v1beta-pipeline.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-pipeline-v1beta-pipeline.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-pipeline-v1beta-integration.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-pipeline-v1beta-integration.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-pipeline-v1beta-component_definition.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-pipeline-v1beta-component_definition.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-pipeline-v1beta-common.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-pipeline-v1beta-common.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-model-v1alpha-model_private_service.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-model-v1alpha-model_private_service.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-model-v1alpha-model_definition.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-model-v1alpha-model_definition.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-model-v1alpha-model.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-model-v1alpha-model.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-model-v1alpha-common.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-model-v1alpha-common.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-model-ray-v1alpha-user_defined.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-model-ray-v1alpha-user_defined.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-model-ray-serve.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-model-ray-serve.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-mgmt-v1beta-mgmt_private_service.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-mgmt-v1beta-mgmt_private_service.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-mgmt-v1beta-mgmt.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-mgmt-v1beta-mgmt.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-mgmt-v1beta-metric.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-mgmt-v1beta-metric.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-mgmt-v1beta-integration.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-mgmt-v1beta-integration.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-mgmt-v1beta-auth.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-mgmt-v1beta-auth.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-common-healthcheck-v1beta-healthcheck.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-common-healthcheck-v1beta-healthcheck.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-update.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-update.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-system.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-system.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-object.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-object.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-knowledge_base.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-knowledge_base.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-file.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-file.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-chunk.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-chunk.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-artifact_private_service.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-artifact_private_service.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/grpc/instill-ai-artifact-v1alpha-artifact.proto
  title: ''
  type: Protobuf
  url: grpc/instill-ai-artifact-v1alpha-artifact.proto
- group: other
  href: https://artifacts.apis.io/instill-ai/overlays/instill-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/instill-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/instill-ai/llms/instill-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instill-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/instill-ai/mcp/instill-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/instill-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/instill-ai/mcp/instill-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/instill-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/instill-ai/well-known/instill-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instill-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/instill-ai/hosts/instill-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instill-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/instill-ai/vendors/instill-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instill-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/instill-ai/packages/instill-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/instill-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/instill-ai/packages/instill-ai-packages.yml
  title: ''
  type: Packages
  url: packages/instill-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/instill-ai/authentication/instill-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instill-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instill-ai/security/instill-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instill-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.instill-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.instill-ai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.instill-ai.com/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instill-ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.instill-ai.com
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/sevxWsqpGh
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/instill-ai/protobufs/blob/196f236ed9af8f57c672ad730a445de5daef5299/.spectral.yaml
created: '2026-10-09'
description: 'Instill AI (INSTILL AI LTD.) builds Instill Core, an open-source, full-stack AI infrastructure platform for data, pipeline and model orchestration: ETL processing of unstructured data, AI-readiness, open-source LLM hosting and RAG in one platform. It publishes a ReadMe-hosted developer reference at docs.instill-ai.com documenting a REST API at api.instill-ai.com (v1beta), plus Python and TypeScript SDKs, an Instill CLI, a Helm chart and its protobuf API definitions on GitHub. As of 2026-10-09 www.instill-ai.com answers HTTP 503 DEPLOYMENT_PAUSED and the docs guide pages return 404, while the API reference, GitHub org and trust center remain live.'
image: https://avatars.githubusercontent.com/u/66143470?s=280&v=4
layout: provider
mcp_servers:
- description: ReadMe-hosted MCP server attached to the Instill Core developer docs (docs.instill-ai.com). It exposes the published API reference (list/search/get endpoint) plus a generic execute-request tool that s
  name: Instill Core Developer Platform (docs MCP server)
  slug: instill-core-developer-platform-docs-mcp-server
modified: '2026-10-09'
name: Instill AI
nav: Providers
network: true
overview: 'Instill AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Artifact API, Connection API, Integration API, and 4 more. Tagged areas include Company, Artificial Intelligence, Unstructured Data, Data Pipeline, and RAG.


  The Instill AI catalog on APIs.io includes 2 Spectral governance rulesets.


  Instill AI''s developer surface includes CLI, authentication, documentation, API reference, and 53 more developer resources.'
random_paper: 14
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Instill AI — protobufs rules
  rule_count: 0
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 0
  slug: instill-ai-protobufs-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Instill AI API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: instill-ai-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 40.3
    catalog_earned_first_party: 0.0
    catalog_gap: 74.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 14.4
    contract_quality: 52.0
    developer_ergonomics: 42.4
    discoverability: 85.0
    operational_transparency: 4.8
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instill-ai/instill-ai-2026-10-11T105750.png
security:
- kind: authentication
  name: Instill AI Authentication
  slug: instill-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Instill AI Domain Security
  slug: instill-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: instill-ai-knowledge-base-rag
  slug: instill-ai-knowledge-base-rag
  url: https://artifacts.apis.io/instill-ai/skills/instill-ai-knowledge-base-rag.md
- name: instill-ai-manage-api-tokens
  slug: instill-ai-manage-api-tokens
  url: https://artifacts.apis.io/instill-ai/skills/instill-ai-manage-api-tokens.md
- name: instill-ai-run-pipeline
  slug: instill-ai-run-pipeline
  url: https://artifacts.apis.io/instill-ai/skills/instill-ai-run-pipeline.md
slug: instill-ai
tags:
- Company
- Artificial Intelligence
- Unstructured Data
- Data Pipeline
- RAG
- Open Source
- LLM
website: https://www.instill-ai.com/
---
