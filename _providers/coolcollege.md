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
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: 酷学院 (Cool College) Agentic Access
  operation_count: 25
  slug: coolcollege-agentic-access
  summary_line: 25 operations · 8 acting
api_count: 1
apis:
- baseURL: https://openapi.coolcollege.cn/api/v2
  baseurl_source: declared
  description: '* 访问学习相关的操作以及数据 * ```{enterprise-id}```可在系统内获取 * 学习的```{plan-id}```可以通过获取学习任务列表的API得到'
  name: 酷学院 (Cool College) 学习 API
  slug: coolcollege-default-api
- baseURL: https://openapi.coolcollege.cn/api/v2
  baseurl_source: declared
  description: Everything about your Pets
  name: 酷学院 (Cool College) pet API
  slug: coolcollege-pet-api
- baseURL: https://openapi.coolcollege.cn/api/v2
  baseurl_source: declared
  description: '* OA系统 人员/部门变动事件推送API * 访问该目录下接口时header中需要携带参数 `access-token` 和 `enterprise-id` * access-token 参数来自鉴权接口返回的token值'
  name: 酷学院 (Cool College) thirdoa API
  slug: coolcollege-thirdoa-api
artifact_total: 12
collections:
- collection_type: open
  name: 酷学院 REST 学习 API
  slug: open-coolcollege-default-api
- collection_type: open
  name: 酷学院 REST 学习 pet API
  slug: open-coolcollege-pet-api
- collection_type: open
  name: 酷学院 REST 学习 thirdoa API
  slug: open-coolcollege-thirdoa-api
common:
- group: other
  title: Beisen
  type: ParentCompany
  url: https://apis.io/providers/beisen/
- group: other
  href: https://artifacts.apis.io/coolcollege/overlays/coolcollege-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coolcollege-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.coolcollege.cn/
- group: docs
  title: ''
  type: APIReference
  url: https://open.coolcollege.cn/
- group: docs
  title: ''
  type: Documentation
  url: https://help.coolcollege.cn/
- group: operate
  title: ''
  type: Support
  url: https://help.coolcollege.cn/
- group: company
  title: ''
  type: Blog
  url: https://www.coolcollege.com/originalnews
- group: start
  title: ''
  type: SignUp
  url: https://www.coolcollege.com/freeTrial.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coolcollege.com/service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coolcollege.com/wp-content/uploads/2025/04/酷学院平台隐私政策-2025.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coolcollege.cn/
- group: auth
  href: https://artifacts.apis.io/coolcollege/authentication/coolcollege-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coolcollege-authentication.yml
- group: design
  href: https://artifacts.apis.io/coolcollege/conventions/coolcollege-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coolcollege-conventions.yml
- group: design
  href: https://artifacts.apis.io/coolcollege/errors/coolcollege-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coolcollege-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coolcollege/data-model/coolcollege-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coolcollege-data-model.yml
- group: design
  href: https://artifacts.apis.io/coolcollege/conformance/coolcollege-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coolcollege-conformance.yml
- group: design
  href: https://artifacts.apis.io/coolcollege/lifecycle/coolcollege-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coolcollege-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/coolcollege/mcp/coolcollege-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coolcollege-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coolcollege/llms/coolcollege-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coolcollege-llms.txt
- group: agent
  href: https://artifacts.apis.io/coolcollege/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coolcollege/agentic-access/coolcollege-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coolcollege-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coolcollege/security/coolcollege-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coolcollege-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coolcollege.com
- group: commercial
  href: https://artifacts.apis.io/coolcollege/terms/coolcollege-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coolcollege-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coolcollege/eligibility/coolcollege-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coolcollege-eligibility.yml
created: '2026-07-17'
description: 酷学院 (Cool College) is an enterprise training and talent-development SaaS platform operated by 酷渲（北京）科技发展有限公司 (Cool Render (Beijing) Technology Co., Ltd.), founded in 2017 and acquired by Beisen in 2025. It provides AI-assisted corporate e-learning — course libraries, learning tasks, learning projects, exams, certificates, credits, and instructor management — with deep integration into DingTalk, Feishu, and WeChat Work. Its Open API (v2) lets integrators sync organization data (users, departments, positions) and read learning, exam, certificate, credit, and archive data for an enterprise tenant, authenticated via an HMAC-SHA256 signature exchange that issues an access_token.
image: https://oss.coolcollege.cn/1553567081676c%402x.png
layout: provider
modified: '2026-07-18'
name: 酷学院 (Cool College)
nav: Providers
network: true
overview: '酷学院 (Cool College) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: 学习 API, pet API, and thirdoa API. Tagged areas include Company, Corporate Training, E-Learning, Talent Development, and Human Resources.


  The 酷学院 (Cool College) catalog on APIs.io includes 1 Spectral governance ruleset.


  酷学院 (Cool College)''s developer surface includes API reference, documentation, support, engineering blog, signup flow, authentication, and 19 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: 酷学院 (Cool College) API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 8
  slug: coolcollege-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 18.4
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 47.9
    developer_ergonomics: 37.8
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coolcollege/coolcollege-2026-07-25T210405.png
security:
- kind: authentication
  name: 酷学院 (Cool College) Authentication
  slug: coolcollege-authentication
  summary_line: signature/token · 1 scheme
- kind: domain-security
  name: 酷学院 (Cool College) Domain Security
  slug: coolcollege-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: Authenticate and read learning data (Cool College)
  slug: coolcollege-authenticate-and-read-learning
  url: https://artifacts.apis.io/coolcollege/skills/coolcollege-authenticate-and-read-learning.md
- name: Sync organization data into Cool College
  slug: coolcollege-sync-org-data
  url: https://artifacts.apis.io/coolcollege/skills/coolcollege-sync-org-data.md
slug: coolcollege
tags:
- Company
- Corporate Training
- E-Learning
- Talent Development
- Human Resources
- Software-as-a-Service
- LMS
- China
website: https://www.coolcollege.com
---
