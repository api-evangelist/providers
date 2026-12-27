---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Coralogix AI Guardrails is the post-acquisition continuation of Aporia's guardrails product, intercepting prompts and responses between applications and LLMs to enforce policies covering hallucination
  name: Coralogix AI Guardrails
  slug: coralogix-ai-guardrails
- description: Coralogix AI Observability combines Aporia's monitoring capabilities with Coralogix's logging and tracing backend to provide end-to-end visibility into LLM and agent applications, including agent disc
  name: Coralogix AI Observability
  slug: coralogix-ai-observability
- description: The original Aporia Guardrails product offered millisecond-latency policy enforcement on LLM prompts and responses with a library of pre-built detectors (hallucination, prompt injection, PII, toxicity
  name: Aporia Guardrails (Legacy)
  slug: aporia-guardrails-legacy
- description: Aporia ML Observability provided monitoring for classical ML models including drift detection, data quality checks, performance tracking, and custom monitors. Now consolidated into the Coralogix obser
  name: Aporia ML Observability (Legacy)
  slug: aporia-ml-observability-legacy
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: Aporia api reference API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Aporia api reference API
  slug: api-reference-api
- baseURL: https://api.eu2.coralogix.com
  baseurl_source: declared
  description: Aporia dataprime API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Aporia dataprime API
  slug: dataprime-api
artifact_total: 45
common:
- group: agent
  href: https://artifacts.apis.io/aporia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aporia/rules/aporia-rules.yml
  title: ''
  type: Spectral
  url: rules/aporia-rules.yml
- group: design
  href: https://artifacts.apis.io/aporia/json-ld/aporia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aporia-context.jsonld
- group: design
  href: https://artifacts.apis.io/aporia/vocabulary/aporia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aporia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aporia/data-model/aporia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aporia-data-model.yml
- group: operate
  href: https://artifacts.apis.io/aporia/changelog/aporia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aporia-changelog.yml
- group: design
  href: https://artifacts.apis.io/aporia/conformance/aporia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aporia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aporia/llms/aporia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aporia-llms.txt
- group: other
  href: https://artifacts.apis.io/aporia/a2a/aporia-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aporia-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aporia/well-known/aporia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aporia-well-known.yml
- group: other
  href: https://artifacts.apis.io/aporia/hosts/aporia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aporia-hosts.yml
- group: build
  href: https://artifacts.apis.io/aporia/integrations/aporia-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aporia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aporia/vendors/aporia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aporia-vendors.yml
- group: build
  href: https://artifacts.apis.io/aporia/packages/aporia-packages.yml
  title: ''
  type: SDKs
  url: packages/aporia-packages.yml
- group: build
  href: https://artifacts.apis.io/aporia/packages/aporia-packages.yml
  title: ''
  type: Packages
  url: packages/aporia-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://gr-docs.aporia.com/get-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://coralogix.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/aporia/plans/aporia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aporia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aporia/rate-limits/aporia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aporia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aporia/finops/aporia-finops.yml
  title: ''
  type: FinOps
  url: finops/aporia-finops.yml
- group: auth
  href: https://artifacts.apis.io/aporia/security/aporia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aporia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aporia.com/
- group: other
  title: ''
  type: AcquiredBy
  url: https://coralogix.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aporia.com/learn/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aporia/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aporia-ai
- group: docs
  title: ''
  type: Documentation
  url: https://gr-docs.aporia.com/
- group: other
  title: ''
  type: AcquisitionNotice
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://gr-docs.aporia.com/llms.txt
coverage:
  checked: '2026-12-07'
  detail: Aporia's documentation site (https://docs.aporia.com) serves markdown pages and does not provide any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL files; all spec URL probes returned 404.
  evidence:
  - status: 200
    url: https://docs.aporia.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: Aporia was an AI guardrails and observability platform for production LLM and ML applications, known for low-latency guardrails covering hallucination, prompt injection, PII, toxicity, off-topic responses, and custom policies, alongside full ML monitoring for drift and data quality. Coralogix acquired Aporia in late 2024 and the Aporia guardrails technology is now offered as part of the Coralogix AI Observability and AI Guardrails product line, with the standalone Aporia.com experience consolidated into Coralogix's portfolio.
features:
- description: Low-latency policy enforcement on LLM prompts and responses with a library of pre-built detectors.
  name: LLM Guardrails
- description: Detect ungrounded or fabricated responses in RAG and general LLM applications.
  name: Hallucination Detection
- description: Identify direct and indirect prompt injection attempts.
  name: Prompt Injection Detection
- description: Screen prompts and responses for personally identifiable information.
  name: PII Detection
- description: Build organization-specific policies for restricted topics, competitor mentions, and brand-safe responses.
  name: Custom Policies
- description: Drift, data quality, performance, and custom monitor support for classical ML.
  name: ML Monitoring
- description: Native integration with Coralogix observability backend post-acquisition.
  name: Coralogix Integration
finops:
- has_sources: false
  method: generated
  name: Aporia Finops
  primary_unit: ''
  service_category: API
  slug: aporia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aporia.png
integrations:
- description: Guardrails for OpenAI Chat Completions and Assistants.
  name: OpenAI
- description: Guardrails for Anthropic Claude models.
  name: Anthropic
- description: Guardrails for Azure-hosted OpenAI deployments.
  name: Azure OpenAI
- description: Guardrails for models accessed through AWS Bedrock.
  name: AWS Bedrock
- description: Native integration for LangChain chains and agents.
  name: LangChain
- description: Integration for LlamaIndex RAG applications.
  name: LlamaIndex
- description: Native integration with Coralogix logging, tracing, and observability backend.
  name: Coralogix
json_schemas:
- name: DeleteMgmtOpenapi5ActionsActionsV2IdResponse
  property_count: 4
  slug: aporia-delete-mgmt-openapi5-actions-actions-v2-id-response
- name: GetMgmtOpenapi5DashboardsDashboardsV1DashboardidResponse
  property_count: 15
  slug: aporia-get-mgmt-openapi5-dashboards-dashboards-v1-dashboardid-response
- name: PostApiV1DataprimeBackgroundQueryCancelRequest
  property_count: 1
  slug: aporia-post-api-v1-dataprime-background-query-cancel-request
- name: PostApiV1DataprimeBackgroundQueryDataRequest
  property_count: 1
  slug: aporia-post-api-v1-dataprime-background-query-data-request
- name: PostApiV1DataprimeBackgroundQueryRequest
  property_count: 5
  slug: aporia-post-api-v1-dataprime-background-query-request
- name: PostApiV1DataprimeBackgroundQueryStatusRequest
  property_count: 1
  slug: aporia-post-api-v1-dataprime-background-query-status-request
- name: PostApiV1DataprimeQueryRequest
  property_count: 1
  slug: aporia-post-api-v1-dataprime-query-request
- name: PostMgmtOpenapi5AaaApiKeysV3Request
  property_count: 5
  slug: aporia-post-mgmt-openapi5-aaa-api-keys-v3-request
- name: PostMgmtOpenapi5ActionsActionsV2Request
  property_count: 9
  slug: aporia-post-mgmt-openapi5-actions-actions-v2-request
- name: PutMgmtOpenapi5AaaApiKeysV3KeyidRequest
  property_count: 5
  slug: aporia-put-mgmt-openapi5-aaa-api-keys-v3-keyid-request
- name: PutMgmtOpenapi5AaaApiKeysV3KeyidResponse
  property_count: 4
  slug: aporia-put-mgmt-openapi5-aaa-api-keys-v3-keyid-response
jsonld:
- class_count: 24
  name: Aporia Context
  property_count: 48
  slug: aporia-context
layout: provider
modified: '2026-05-23'
name: Aporia
nav: Providers
network: true
overview: 'Aporia is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including api reference API, dataprime API, and 4 more. Tagged areas include AI Guardrails, ML Observability, LLM Monitoring, Coralogix, and Acquired.


  The Aporia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aporia''s developer surface includes changelog, getting-started guide, API reference, engineering blog, documentation, and 23 more developer resources.'
plans:
- name: Aporia Plans Pricing
  plan_count: 1
  slug: aporia-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Aporia Rate Limits
  slug: aporia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Aporia API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 2
  slug: aporia-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 39.0
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 29.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aporia/aporia-2026-06-20T172312.png
security:
- kind: domain-security
  name: Aporia Domain Security
  slug: aporia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: aporia-create-dashboard
  slug: aporia-create-dashboard
  url: https://artifacts.apis.io/aporia/skills/aporia-create-dashboard.md
- name: aporia-manage-team-members
  slug: aporia-manage-team-members
  url: https://artifacts.apis.io/aporia/skills/aporia-manage-team-members.md
- name: aporia-mgmt-create-api-key
  slug: aporia-mgmt-create-api-key
  url: https://artifacts.apis.io/aporia/skills/aporia-mgmt-create-api-key.md
- name: aporia-run-dataprime-query
  slug: aporia-run-dataprime-query
  url: https://artifacts.apis.io/aporia/skills/aporia-run-dataprime-query.md
slug: aporia
tags:
- AI Guardrails
- ML Observability
- LLM Monitoring
- Coralogix
- Acquired
- Hallucination Detection
- Policy Enforcement
use_cases:
- description: Enforce policies on prompts and responses in production GenAI applications.
  name: LLM Application Guardrails
- description: Block ungrounded responses from retrieval-augmented generation pipelines.
  name: RAG Hallucination Prevention
- description: Prevent off-topic, competitor, or off-brand responses from customer-facing LLM apps.
  name: Brand Safety
- description: Detect distribution drift in classical ML models in production.
  name: ML Drift Monitoring
website: https://www.aporia.com/
---
