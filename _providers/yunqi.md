---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 8
  name: Yunqi (ClickZetta / Singdata Lakehouse) Agentic Access
  operation_count: 87
  slug: yunqi-agentic-access
  summary_line: 87 operations · 60 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.clickzetta.com/clickzetta-campaign-data
  baseurl_source: declared
  description: Embeds Analytics Agent natural-language analysis into third-party applications. An administrator-issued appSecretKey is exchanged for a loginToken; queries are asynchronous and polled until finished.
  name: Yunqi Analytics Agent Open API
  slug: yunqi-analytics-agent-api
- baseURL: https://cn-shanghai-alicloud-aimesh.api.clickzetta.com/gateway
  baseurl_source: declared
  description: Unified LLM gateway exposing OpenAI Chat Completions, Anthropic Messages and Volcengine multimodal embedding compatible endpoints, with authentication, routing, usage metering and billing.
  name: Yunqi AI Gateway API
  slug: yunqi-ai-gateway-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 数据质量规则管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Dqc API
  slug: yunqi-dqc-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 实例管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Instance API
  slug: yunqi-instance-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 库表同步任务管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Multi Realtime Di Task API
  slug: yunqi-multirealtimeditask-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 实时任务管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Realtime Task API
  slug: yunqi-realtimetask-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 调度任务与组合任务管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Schedule Task API
  slug: yunqi-scheduletask-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 用户管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) User Management API
  slug: yunqi-user-management-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 虚拟集群管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Virtual Cluster API
  slug: yunqi-virtualcluster-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 工作空间管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Workspace API
  slug: yunqi-workspace-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 数据源连接管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Data Source API
  slug: yunqi-data-source-api
- baseURL: https://api.clickzetta.com
  baseurl_source: declared
  description: 数据源连接管理
  name: Yunqi (ClickZetta / Singdata Lakehouse) Data Source API
  slug: yunqi-datasource-api
artifact_total: 66
common:
- group: other
  href: https://artifacts.apis.io/yunqi/capabilities/yunqi-capability-edges.yml
  title: Yunqi (ClickZetta / Singdata Lakehouse) Business Capability Map
  type: CapabilityMap
  url: capabilities/yunqi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yunqi/agentic-access/yunqi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yunqi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yunqi/rules/yunqi-rules.yml
  title: ''
  type: Spectral
  url: rules/yunqi-rules.yml
- group: design
  href: https://artifacts.apis.io/yunqi/json-ld/yunqi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yunqi-context.jsonld
- group: design
  href: https://artifacts.apis.io/yunqi/vocabulary/yunqi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yunqi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yunqi/data-model/yunqi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yunqi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/yunqi/lifecycle/yunqi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yunqi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yunqi/errors/yunqi-error-catalog.yml
  title: ''
  type: ErrorCatalog
  url: errors/yunqi-error-catalog.yml
- group: other
  href: https://artifacts.apis.io/yunqi/hosts/yunqi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yunqi-hosts.yml
- group: build
  href: https://artifacts.apis.io/yunqi/integrations/yunqi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/yunqi-integration-edges.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.yunqi.tech/introduction/management
- group: commercial
  href: https://artifacts.apis.io/yunqi/plans/yunqi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yunqi-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.yunqi.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.yunqi.tech/documents
- group: docs
  title: ''
  type: Documentation
  url: https://www.singdata.com/documents
- group: docs
  title: ''
  type: APIReference
  url: https://www.yunqi.tech/documents/python_reference/connector
- group: start
  title: ''
  type: GettingStarted
  url: https://www.singdata.com/documents/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yunqi.tech/documents/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.yunqi.tech/resource/blogs
- group: start
  title: ''
  type: SignUp
  url: https://accounts.clickzetta.com/register
- group: start
  title: ''
  type: Login
  url: https://accounts.clickzetta.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yunqi.tech/documents/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yunqi.tech/documents/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clickzetta
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.yunqi.tech/documents/releasenotes
- group: build
  href: https://artifacts.apis.io/yunqi/packages/yunqi-packages.yml
  title: ''
  type: Packages
  url: packages/yunqi-packages.yml
- group: build
  href: https://artifacts.apis.io/yunqi/packages/yunqi-packages.yml
  title: ''
  type: SDKs
  url: packages/yunqi-packages.yml
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.yunqi.tech/.well-known/security.txt
- group: build
  href: https://artifacts.apis.io/yunqi/cli/yunqi-cli.yml
  title: ''
  type: CLI
  url: cli/yunqi-cli.yml
- group: docs
  title: ''
  type: X-CLIDocumentation
  url: https://www.yunqi.tech/documents/cz-cli
- group: agent
  href: https://artifacts.apis.io/yunqi/mcp/yunqi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yunqi-mcp.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.yunqi.tech/llms.txt
- group: agent
  title: ''
  type: X-LLMsFullTxt
  url: https://www.yunqi.tech/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/yunqi/authentication/yunqi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yunqi-authentication.yml
- group: design
  href: https://artifacts.apis.io/yunqi/lifecycle/yunqi-lifecycle.yml
  title: Release notes (artifact)
  type: Lifecycle
  url: lifecycle/yunqi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yunqi/conformance/yunqi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yunqi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/yunqi/security/yunqi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yunqi-domain-security.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://cn-shanghai-alicloud-mcp.api.clickzetta.com/mcp
- group: agent
  href: https://artifacts.apis.io/yunqi/mcp/yunqi-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/yunqi-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/yunqi/overlays/yunqi-openapi-overlay.yml
  title: ''
  type: Overlay
  url: overlays/yunqi-openapi-overlay.yml
- group: agent
  href: https://artifacts.apis.io/yunqi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: ''
  type: X-AgentSkillRepository
  url: https://github.com/clickzetta/clickzetta-skills
- group: agent
  title: ''
  type: X-AgentSkillRepository
  url: https://github.com/clickzetta/incremental-skills
- group: operate
  href: https://artifacts.apis.io/yunqi/rate-limits/yunqi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yunqi-rate-limits.yml
- group: auth
  title: ''
  type: Security
  url: https://www.yunqi.tech/documents/data_security
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.yunqi.tech/.well-known/security.txt
- group: other
  title: ''
  type: X-AccessControl
  url: https://www.yunqi.tech/documents/access-control-general
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.yunqi.tech/documents/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.yunqi.tech/documents/privacy-policy
- group: other
  title: ''
  type: AgeAssurance
  url: https://www.yunqi.tech/documents/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.yunqi.tech/documents/privacy-policy
- group: start
  title: ''
  type: X-TrialAgreement
  url: https://www.yunqi.tech/documents/product-trial-agreement
- group: operate
  title: Lakehouse Platform release notes
  type: X-ChangeLog
  url: https://www.yunqi.tech/documents/lakehouse-platform-release-note
- group: operate
  title: Lakehouse Studio release notes
  type: X-ChangeLog
  url: https://www.yunqi.tech/documents/lakehouse-studio-release-note
- group: docs
  title: Java (JDBC driver)
  type: X-SDKDocumentation
  url: https://www.yunqi.tech/documents/java_reference/jdbc
- group: docs
  title: Python (clickzetta-connector, PEP 249)
  type: X-SDKDocumentation
  url: https://www.yunqi.tech/documents/python_reference/connector
- group: build
  title: ''
  type: X-CLIRepository
  url: https://github.com/clickzetta/cz-cli
- group: build
  title: dbt adapter
  type: X-Integration
  url: https://github.com/clickzetta/dbt-clickzetta
- group: build
  title: Python and Java external function examples
  type: X-Examples
  url: https://github.com/clickzetta/clickzetta_external_function
- group: other
  href: https://artifacts.apis.io/yunqi/privacy/yunqi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yunqi-privacy-policy.yml
created: '2026-07-17'
description: Yunqi (云器科技, English brands ClickZetta and Singdata) is a cloud-native AI Lakehouse company that unifies structured, semi-structured, and unstructured data on Apache Iceberg behind a single vectorized SQL engine. Its proprietary Generic Incremental Computation (GIC) model powers Dynamic Table pipelines, compute-storage separation, and native AI capabilities such as vector search, LLM functions, and Semantic Views. The platform is consumed programmatically through JDBC, an official Python connector (PEP 249), a Java SDK, the ZettaPark DataFrame API, a dbt adapter, a SQLAlchemy dialect, a Go client, and an AI-agent-friendly CLI, delivered as a fully managed SaaS on Alibaba Cloud, Tencent Cloud, and AWS. Backed by Qiming Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Yunqi (ClickZetta / Singdata Lakehouse) Finops
  primary_unit: ''
  service_category: ''
  slug: yunqi-finops
  template: true
image: https://www.yunqi.tech/_next/static/media/cn.796c1045.png
json_schemas:
- name: AddRuleResponse
  property_count: 5
  slug: yunqi-add-rule-response
- name: BooleanDataResponse
  property_count: 5
  slug: yunqi-boolean-data-response
- name: DataSourceCreateRequest
  property_count: 6
  slug: yunqi-data-source-create-request
- name: DataSourceListRequest
  property_count: 8
  slug: yunqi-data-source-list-request
- name: DataSourceListResponse
  property_count: 5
  slug: yunqi-data-source-list-response
- name: DataSourceTestRequest
  property_count: 5
  slug: yunqi-data-source-test-request
- name: DataSourceUpdateRequest
  property_count: 8
  slug: yunqi-data-source-update-request
- name: DqcRuleRequest
  property_count: 21
  slug: yunqi-dqc-rule-request
- name: FlowNodeCreateRequest
  property_count: 12
  slug: yunqi-flow-node-create-request
- name: InstanceCreateRequest
  property_count: 3
  slug: yunqi-instance-create-request
- name: InstanceCreateResponse
  property_count: 5
  slug: yunqi-instance-create-response
- name: MultiRtDiExecuteRequest
  property_count: 6
  slug: yunqi-multi-rt-di-execute-request
- name: MultiRtDiListRequest
  property_count: 14
  slug: yunqi-multi-rt-di-list-request
- name: MultiRtDiListResponse
  property_count: 5
  slug: yunqi-multi-rt-di-list-response
- name: MultiRtDiTableInstanceListResponse
  property_count: 5
  slug: yunqi-multi-rt-di-table-instance-list-response
- name: MultiRtDiTableListRequest
  property_count: 8
  slug: yunqi-multi-rt-di-table-list-request
- name: MultiRtDiTableListResponse
  property_count: 5
  slug: yunqi-multi-rt-di-table-list-response
- name: ObservedAuthenticationError
  property_count: 4
  slug: yunqi-observed-authentication-error
- name: QueryEntityRuleResponse
  property_count: 5
  slug: yunqi-query-entity-rule-response
- name: QueryRuleTaskResponse
  property_count: 5
  slug: yunqi-query-rule-task-response
- name: RealtimeTaskGetDetailResponse
  property_count: 5
  slug: yunqi-realtime-task-get-detail-response
- name: RealtimeTaskIdRequest
  property_count: 3
  slug: yunqi-realtime-task-id-request
- name: RealtimeTaskListRequest
  property_count: 8
  slug: yunqi-realtime-task-list-request
- name: RealtimeTaskListResponse
  property_count: 5
  slug: yunqi-realtime-task-list-response
- name: RealtimeTaskStartRequest
  property_count: 6
  slug: yunqi-realtime-task-start-request
- name: RuleQueryRequest
  property_count: 15
  slug: yunqi-rule-query-request
- name: RuleTaskQueryRequest
  property_count: 17
  slug: yunqi-rule-task-query-request
- name: SingleResponseBoolean
  property_count: 5
  slug: yunqi-single-response-boolean
- name: SingleResponseLong
  property_count: 5
  slug: yunqi-single-response-long
- name: TaskAdhocExecuteRequest
  property_count: 36
  slug: yunqi-task-adhoc-execute-request
- name: TaskConfigSaveRequest
  property_count: 25
  slug: yunqi-task-config-save-request
- name: TaskCreateRequest
  property_count: 10
  slug: yunqi-task-create-request
- name: TaskDataFileInfoListRequest
  property_count: 18
  slug: yunqi-task-data-file-info-list-request
- name: TaskInstanceListRequest
  property_count: 24
  slug: yunqi-task-instance-list-request
- name: UserCreateRequest
  property_count: 11
  slug: yunqi-user-create-request
- name: UserIdRequest
  property_count: 1
  slug: yunqi-user-id-request
- name: UserUpdateRequest
  property_count: 10
  slug: yunqi-user-update-request
- name: VirtualClusterCreateRequest
  property_count: 11
  slug: yunqi-virtual-cluster-create-request
- name: VirtualClusterGetResponse
  property_count: 5
  slug: yunqi-virtual-cluster-get-response
- name: VirtualClusterListRequest
  property_count: 5
  slug: yunqi-virtual-cluster-list-request
- name: VirtualClusterListResponse
  property_count: 5
  slug: yunqi-virtual-cluster-list-response
- name: VirtualClusterUpdateRequest
  property_count: 10
  slug: yunqi-virtual-cluster-update-request
- name: WorkspaceCreateRequest
  property_count: 3
  slug: yunqi-workspace-create-request
- name: WorkspaceCreateResponse
  property_count: 5
  slug: yunqi-workspace-create-response
jsonld:
- class_count: 120
  name: Yunqi Context
  property_count: 394
  slug: yunqi-context
layout: provider
mcp_servers:
- description: Model Context Protocol server for ClickZetta Lakehouse. Lets AI assistants (Claude Desktop, Trae) run SQL queries against a ClickZetta Lakehouse and manage a memo of data insights exposed as an MCP re
  name: Yunqi (ClickZetta / Singdata Lakehouse) MCP Server
  slug: mcp-clickzetta-server
- description: 'Official Studio-managed MCP server (Streamable HTTP; X-Lakehouse-Token PAT). Setup: https://yunqi.tech/documents/studio-mcp-setup-guide'
  name: Yunqi (ClickZetta / Singdata Lakehouse) MCP Server
  slug: mcp
modified: '2026-11-10'
name: Yunqi (ClickZetta / Singdata Lakehouse)
nav: Providers
network: true
overview: 'Yunqi (ClickZetta / Singdata Lakehouse) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Yunqi Analytics Agent Open API, Yunqi AI Gateway API, Dqc API, and 9 more. Tagged areas include Company, Data, Lakehouse, Analytics, and SQL.


  The Yunqi (ClickZetta / Singdata Lakehouse) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yunqi (ClickZetta / Singdata Lakehouse)''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, changelog, and 53 more developer resources.'
plans:
- name: Yunqi (ClickZetta / Singdata Lakehouse) Plans Pricing
  plan_count: 4
  slug: yunqi-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Yunqi (ClickZetta / Singdata Lakehouse) Rate Limits
  slug: yunqi-rate-limits
rules:
- authorship: provider
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Yunqi (ClickZetta / Singdata Lakehouse) API Rules
  rule_count: 26
  severity_counts:
    error: 9
    hint: 0
    info: 4
    warn: 13
  slug: yunqi-rules
score:
  band: exemplar
  composite: 71.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.7
      facet: regulatory
      mean: 15.1
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.43
  coverage:
    artifact_dirs: 43
    catalog_earned: 92.0
    catalog_earned_first_party: 35.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 87.9
    contract_quality: 69.4
    developer_ergonomics: 74.4
    discoverability: 86.7
    operational_transparency: 35.7
  previous_composite: 71.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/yunqi/yunqi-2026-09-02T171409.png
security:
- kind: authentication
  name: Yunqi (ClickZetta / Singdata Lakehouse) Authentication
  slug: yunqi-authentication
  summary_line: username-password/key-pair/oauth2 · 3 schemes
- kind: domain-security
  name: Yunqi (ClickZetta / Singdata Lakehouse) Domain Security
  slug: yunqi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yunqi
tags:
- Company
- Data
- Lakehouse
- Analytics
- SQL
- Cloud
- Data Engineering
- Artificial Intelligence
- Apache Iceberg
- Database
website: https://www.yunqi.tech
---
