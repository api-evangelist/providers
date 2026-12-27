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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    mcp_server: false
    mcp_tool_quality: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 0
  name: DP Technology (Bohrium) Agentic Access
  operation_count: 166
  slug: dp-agentic-access
  summary_line: 166 operations · 99 acting
api_count: 1
apis:
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 基于深度推理的科学问答（sigma-search，SSE 编排）。收费：创建会话 2 元/次。注意内部版本混用（sessions v4 / SSE v3 / history v4）。
  name: DP Technology (Bohrium) AI 科学小导师 (bohrium-mentor) API
  slug: dp-ai-bohrium-mentor-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 数据集管理 — 创建、上传、下载、版本控制。免费。
  name: DP Technology (Bohrium) 数据集 (bohrium-dataset) API
  slug: dp-bohrium-dataset-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: personal/share 盘文件管理 — 列出、上传、下载、移动、复制、删除。v1 用于 personal/share，v2 file 仅用于 appJob。免费。
  name: DP Technology (Bohrium) 文件盘 (bohrium-file) API
  slug: dp-bohrium-file-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 容器镜像管理 — 查询、拉取、创建、删除镜像。免费。镜像地址位于 registry.dp.tech / registry.bohrium.dp.tech。
  name: DP Technology (Bohrium) 容器镜像 (bohrium-image) API
  slug: dp-bohrium-image-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 计算任务管理 — 提交、查询、终止、删除任务（提交主要经 bohr CLI）。任务运行按机时收费，价格见 Job 定价页。
  name: DP Technology (Bohrium) 计算任务 (bohrium-job) API
  slug: dp-bohrium-job-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 知识库管理 — 知识库/文件夹/文献/标签/笔记/召回/权限。网关转发至 literature-sage。免费（仅容量配额）。
  name: DP Technology (Bohrium) 知识库 (bohrium-knowledge-base) API
  slug: dp-bohrium-knowledge-base-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: LKM — 知识节点检索、推理链检索、论文知识图谱、追溯 claim 依据、批量节点水合、提交反馈。收费（定价中，待补充）。
  name: DP Technology (Bohrium) 大知识模型 (bohrium-lkm) API
  slug: dp-bohrium-lkm-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 开发节点管理 — 创建、启停、删除容器/虚拟机。运行按机时收费，价格见 Node 定价页。
  name: DP Technology (Bohrium) 开发节点 (bohrium-node) API
  slug: dp-bohrium-node-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: RAG 引擎关键词+语义检索。收费。响应可能为多行 JSON（流式，解析第一行）。
  name: DP Technology (Bohrium) 论文与专利搜索 (bohrium-paper-search) API
  slug: dp-bohrium-paper-search-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 项目管理 — 创建项目、管理成员、设置额度。免费（管理成本额度，非按调用计费）。
  name: DP Technology (Bohrium) 项目管理 (bohrium-project) API
  slug: dp-bohrium-project-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 学者搜索与画像 — 按姓名/机构检索，查看发文/引用/h-index/研究方向。免费。
  name: DP Technology (Bohrium) 学者搜索 (bohrium-scholar-search) API
  slug: dp-bohrium-scholar-search-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 科学百科 — 搜词条/关键词、浏览领域课程、看章节知识点、查主题知识图谱。免费（限时）。阅读链接指向 www.bohrium.com。
  name: DP Technology (Bohrium) 科学百科 (bohrium-sciencepedia) API
  slug: dp-bohrium-sciencepedia-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 科学工具库 — 按领域/子领域浏览、混合检索工具、查看详情与分类。免费。语言经 Content-Language 头或 body language 指定。
  name: DP Technology (Bohrium) 科学工具库 (bohrium-tools) API
  slug: dp-bohrium-tools-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: 网页搜索 — 代理 searchapi.io 做开放互联网检索。免费。
  name: DP Technology (Bohrium) 网页搜索 (bohrium-web-search) API
  slug: dp-bohrium-web-search-api
- baseURL: https://open.bohrium.com
  baseurl_source: declared
  description: Uni-Parser — 提取文本、表格、图表、公式。收费：0.05 元/页（触发时扣）。figure 模块无权限时可能 403。
  name: DP Technology (Bohrium) PDF 解析 (bohrium-pdf-parser) API
  slug: dp-pdf-bohrium-pdf-parser-api
artifact_total: 55
collections:
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) API
  slug: open-dp-ai-bohrium-mentor-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 数据集 (bohrium-dataset) API
  slug: open-dp-bohrium-dataset-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 文件盘 (bohrium-file) API
  slug: open-dp-bohrium-file-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 容器镜像 (bohrium-image) API
  slug: open-dp-bohrium-image-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 计算任务 (bohrium-job) API
  slug: open-dp-bohrium-job-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 知识库 (bohrium-knowledge-base) API
  slug: open-dp-bohrium-knowledge-base-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 大知识模型 (bohrium-lkm) API
  slug: open-dp-bohrium-lkm-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 开发节点 (bohrium-node) API
  slug: open-dp-bohrium-node-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 论文与专利搜索 (bohrium-paper-search) API
  slug: open-dp-bohrium-paper-search-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 项目管理 (bohrium-project) API
  slug: open-dp-bohrium-project-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 学者搜索 (bohrium-scholar-search) API
  slug: open-dp-bohrium-scholar-search-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 科学百科 (bohrium-sciencepedia) API
  slug: open-dp-bohrium-sciencepedia-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 科学工具库 (bohrium-tools) API
  slug: open-dp-bohrium-tools-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) 网页搜索 (bohrium-web-search) API
  slug: open-dp-bohrium-web-search-api
- collection_type: open
  name: Bohrium Open AI 科学小导师 (bohrium-mentor) AI 科学小导师 (bohrium-mentor) PDF 解析 (bohrium-pdf-parser) API
  slug: open-dp-pdf-bohrium-pdf-parser-api
common:
- group: other
  href: https://artifacts.apis.io/dp/vendors/dp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dp-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/dp/finops/dp-finops.yml
  title: ''
  type: FinOps
  url: finops/dp-finops.yml
- group: design
  href: https://artifacts.apis.io/dp/rules/dp-rules.yml
  title: ''
  type: Spectral
  url: rules/dp-rules.yml
- group: design
  href: https://artifacts.apis.io/dp/json-ld/dp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dp-context.jsonld
- group: design
  href: https://artifacts.apis.io/dp/vocabulary/dp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dp/data-model/dp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dp-data-model.yml
- group: other
  href: https://artifacts.apis.io/dp/hosts/dp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dp-hosts.yml
- group: build
  href: https://artifacts.apis.io/dp/integrations/dp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dp-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://bohrium-doc.dp.tech/en/docs/quickstart/FirstRun
- group: commercial
  title: ''
  type: Pricing
  url: https://bohrium-doc.dp.tech/en/docs/bohrctl/pricing/
- group: commercial
  href: https://artifacts.apis.io/dp/plans/dp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dp-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dp/capabilities/dp-capability-edges.yml
  title: DP Technology (Bohrium) Business Capability Map
  type: CapabilityMap
  url: capabilities/dp-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/dp/openapi/_original/dp-bohrium-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/dp-bohrium-openapi.json
- group: auth
  href: https://artifacts.apis.io/dp/authentication/dp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dp-authentication.yml
- group: design
  href: https://artifacts.apis.io/dp/conventions/dp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dp-conventions.yml
- group: design
  href: https://artifacts.apis.io/dp/errors/dp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dp/lifecycle/dp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dp/conformance/dp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dp-conformance.yml
- group: build
  href: https://artifacts.apis.io/dp/cli/dp-cli.yml
  title: ''
  type: CLI
  url: cli/dp-cli.yml
- group: agent
  href: https://artifacts.apis.io/dp/mcp/dp-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/dp/overlays/dp-bohrium-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dp-bohrium-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dp/well-known/dp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dp-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dp/agentic-access/dp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dp/security/dp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dp-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bohrium.dp.tech/developer
- group: docs
  title: ''
  type: Documentation
  url: https://bohrium-doc.dp.tech/en/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://bohrium-doc.dp.tech/en/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dptech-corp
- group: start
  title: ''
  type: SignUp
  url: https://www.bohrium.com/
- group: operate
  title: ''
  type: Support
  url: https://www.dp.tech/contact
- group: company
  title: ''
  type: Website
  url: https://dp.tech
coverage:
  checked: '2026-12-14'
  detail: Front page returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://dp.tech
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: DP Technology (Deep Potential Technology, 深势科技) is a global pioneer of the "AI for Science" research paradigm, founded in 2018 with offices in Beijing, Shanghai, Shenzhen, and Yibin. Its Bohrium platform is a research cloud for microscale scientific computing and industrial design — compute jobs, development nodes, datasets, container images, projects, knowledge bases, large knowledge models, paper/patent/scholar search, PDF parsing, a scientific-tools library, and web search — all reachable through the Bohrium OpenAPI (Bearer AccessKey auth, base URL https://open.bohrium.com). DP Technology also founds and maintains the open-source DeepModeling molecular-simulation toolchain (DeePMD-kit, DP-GEN, dpdispatcher, dpdata) and ships a first-party Python SDK, agent SDK, CLI, and 17 official Agent Skills.
finops:
- has_sources: true
  method: derived
  name: DP Technology (Bohrium) Finops
  primary_unit: call
  service_category: ''
  slug: dp-finops
  template: false
image: https://dp.tech/dp-favicon.png
json_schemas:
- name: ApiResponse
  property_count: 3
  slug: dp-api-response
jsonld:
- class_count: 1
  name: Dp Context
  property_count: 3
  slug: dp-context
layout: provider
modified: '2026-07-18'
name: DP Technology (Bohrium)
nav: Providers
network: true
overview: 'DP Technology (Bohrium) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including AI 科学小导师 (bohrium-mentor) API, 数据集 (bohrium-dataset) API, 文件盘 (bohrium-file) API, and 12 more. Tagged areas include Company, AI for Science, Scientific Computing, Molecular Simulation, and Drug Discovery.


  The DP Technology (Bohrium) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DP Technology (Bohrium)''s developer surface includes getting-started guide, pricing, authentication, CLI, documentation, API reference, signup flow, and 25 more developer resources.'
plans:
- name: DP Technology (Bohrium) Plans Pricing
  plan_count: 11
  slug: dp-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: DP Technology (Bohrium) API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: dp-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.86
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 53.4
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dp/dp-2026-07-25T212347.png
security:
- kind: authentication
  name: DP Technology (Bohrium) Authentication
  slug: dp-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DP Technology (Bohrium) Domain Security
  slug: dp-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 17
skills:
- name: bohrium-database
  slug: dp-bohrium-database
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-database.md
- name: bohrium-dataset
  slug: dp-bohrium-dataset
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-dataset.md
- name: bohrium-file
  slug: dp-bohrium-file
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-file.md
- name: bohrium-image
  slug: dp-bohrium-image
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-image.md
- name: bohrium-job
  slug: dp-bohrium-job
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-job.md
- name: bohrium-knowledge-base
  slug: dp-bohrium-knowledge-base
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-knowledge-base.md
- name: bohrium-lkm
  slug: dp-bohrium-lkm
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-lkm.md
- name: bohrium-mentor
  slug: dp-bohrium-mentor
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-mentor.md
- name: bohrium-node
  slug: dp-bohrium-node
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-node.md
- name: bohrium-paper-search
  slug: dp-bohrium-paper-search
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-paper-search.md
- name: bohrium-pdf-parser
  slug: dp-bohrium-pdf-parser
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-pdf-parser.md
- name: bohrium-project
  slug: dp-bohrium-project
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-project.md
- name: bohrium-sandbox
  slug: dp-bohrium-sandbox
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-sandbox.md
- name: bohrium-scholar-search
  slug: dp-bohrium-scholar-search
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-scholar-search.md
- name: bohrium-sciencepedia
  slug: dp-bohrium-sciencepedia
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-sciencepedia.md
- name: bohrium-tools
  slug: dp-bohrium-tools
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-tools.md
- name: bohrium-web-search
  slug: dp-bohrium-web-search
  url: https://artifacts.apis.io/dp/skills/dp-bohrium-web-search.md
slug: dp
tags:
- Company
- AI for Science
- Scientific Computing
- Molecular Simulation
- Drug Discovery
- Materials Science
- Research Cloud
- Machine Learning
- HPC
website: https://dp.tech
---
