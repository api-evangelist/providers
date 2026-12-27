---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: partial
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Didi Agentic Access
  operation_count: 64
  slug: didi-agentic-access
  summary_line: 64 operations · 43 acting
api_count: 1
apis:
- description: DiDi Enterprise Services (DDES) Open API for corporate employee travel management — approval, bills, budget/cost centers, city info, company entities, single sign-on, users, orders, ranks, regulations
  name: DiDi Enterprise (DDES) Open API
  slug: didi-enterprise-ddes-open-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 审批(行前申请单、行后授权)
  name: Didi Approval API
  slug: didi-approval-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 接口认证
  name: Didi Auth API
  slug: didi-auth-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: The Auth2 API from Didi, for auth2.
  name: Didi Auth2 API
  slug: didi-auth2-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 财税信息(账单管理、账单查询)
  name: Didi Bill API
  slug: didi-bill-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 部门或项目
  name: Didi Budget Center API
  slug: didi-budgetcenter-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 城市
  name: Didi City API
  slug: didi-city-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 拓展信息
  name: Didi Extend API
  slug: didi-extend-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 用户
  name: Didi Member API
  slug: didi-member-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 订单
  name: Didi Order API
  slug: didi-order-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 职级
  name: Didi Rank API
  slug: didi-rank-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 制度
  name: Didi Regulation API
  slug: didi-regulation-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 角色
  name: Didi Role API
  slug: didi-role-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 外部出行人
  name: Didi Traveler API
  slug: didi-traveler-api
- baseURL: https://api.es.xiaojukeji.com/pre-release-20
  baseurl_source: declared
  description: 公司主体
  name: Didi Legal Entity API
  slug: didi-legal-entity-api
artifact_total: 87
common:
- group: agent
  href: https://artifacts.apis.io/didi/agentic-access/didi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/didi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/didi/rules/didi-rules.yml
  title: ''
  type: Spectral
  url: rules/didi-rules.yml
- group: design
  href: https://artifacts.apis.io/didi/json-ld/didi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/didi-context.jsonld
- group: design
  href: https://artifacts.apis.io/didi/vocabulary/didi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/didi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/didi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/didi/data-model/didi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/didi-data-model.yml
- group: other
  href: https://artifacts.apis.io/didi/hosts/didi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/didi-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.didiglobal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opendocs.xiaojukeji.com/version2024
- group: docs
  title: ''
  type: Documentation
  url: https://opendocs.xiaojukeji.com/version2024
- group: start
  title: ''
  type: GettingStarted
  url: https://opendocs.xiaojukeji.com/version2024/10957
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/didi
- group: auth
  href: https://artifacts.apis.io/didi/authentication/didi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/didi-authentication.yml
- group: design
  href: https://artifacts.apis.io/didi/conventions/didi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/didi-conventions.yml
- group: design
  href: https://artifacts.apis.io/didi/conformance/didi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/didi-conformance.yml
- group: build
  href: https://artifacts.apis.io/didi/packages/didi-packages.yml
  title: ''
  type: Packages
  url: packages/didi-packages.yml
- group: build
  href: https://artifacts.apis.io/didi/packages/didi-packages.yml
  title: ''
  type: SDKs
  url: packages/didi-packages.yml
- group: auth
  href: https://artifacts.apis.io/didi/security/didi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/didi-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.didiglobal.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/didi/didi-ride-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/didi/helixharness
coverage:
  checked: '2026-12-08'
  detail: OpenAPI spec URLs on www.didiglobal.com returned 302 redirects and the documentation pages are rendered via JavaScript, yielding no parsable spec.
  evidence:
  - status: 302
    url: https://www.didiglobal.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: DiDi Global is a mobility technology platform best known for ride-hailing, taxi-hailing, and enterprise employee travel across China and international markets. DiDi exposes a public developer surface through DiDi Enterprise Services (DDES) — an Open API for corporate travel management covering approval workflows, bills, budget/cost centers, orders, single sign-on, users, roles, and company entities. The DDES API (base URL https://api.es.xiaojukeji.com) is documented at opendocs.xiaojukeji.com/version2024, secured with OAuth 2.0 client_credentials plus per-request signing, and shipped with official Java and Go SDKs under the github.com/didi organization. DiDi is backed by Hillhouse and the SoftBank Vision Fund.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/didi.png
json_schemas:
- name: api.approval.v1.ApprovalPassRequest
  property_count: 11
  slug: didi-api-approval-v1-approval-pass-request
- name: api.approval.v1.CreateApprovalRequest
  property_count: 39
  slug: didi-api-approval-v1-create-approval-request
- name: api.approval.v1.CreatePersonalReceiptRequest
  property_count: 9
  slug: didi-api-approval-v1-create-personal-receipt-request
- name: api.approval.v1.DeleteApprovalRequest
  property_count: 8
  slug: didi-api-approval-v1-delete-approval-request
- name: api.approval.v1.ListApprovalOrderApiReply
  property_count: 1
  slug: didi-api-approval-v1-list-approval-order-api-reply
- name: api.approval.v1.UpdateApprovalRequest
  property_count: 28
  slug: didi-api-approval-v1-update-approval-request
- name: api.auth.v1.AuthorizeApiReply
  property_count: 4
  slug: didi-api-auth-v1-authorize-api-reply
- name: api.auth.v1.AuthorizeRequest
  property_count: 5
  slug: didi-api-auth-v1-authorize-request
- name: api.auth.v2.CreateAuth2Reply
  property_count: 0
  slug: didi-api-auth-v2-create-auth2-reply
- name: api.auth.v2.CreateAuth2Request
  property_count: 0
  slug: didi-api-auth-v2-create-auth2-request
- name: api.bill.v1.BillAdjustRequest
  property_count: 10
  slug: didi-api-bill-v1-bill-adjust-request
- name: api.bill.v1.BillConfirmRequest
  property_count: 13
  slug: didi-api-bill-v1-bill-confirm-request
- name: api.bill.v1.BillDetailApiReply
  property_count: 1
  slug: didi-api-bill-v1-bill-detail-api-reply
- name: api.bill.v1.BillStructureApiReply
  property_count: 1
  slug: didi-api-bill-v1-bill-structure-api-reply
- name: api.bill.v1.NotGenBillDetailApiReply
  property_count: 1
  slug: didi-api-bill-v1-not-gen-bill-detail-api-reply
- name: api.bill.v1.TransactionBillDetailApiReply
  property_count: 1
  slug: didi-api-bill-v1-transaction-bill-detail-api-reply
- name: api.budgetcenter.v1.CreateBudgetCenterApiReply
  property_count: 1
  slug: didi-api-budgetcenter-v1-create-budget-center-api-reply
- name: api.budgetcenter.v1.CreateBudgetCenterRequest
  property_count: 20
  slug: didi-api-budgetcenter-v1-create-budget-center-request
- name: api.budgetcenter.v1.DeleteBudgetCenterRequest
  property_count: 9
  slug: didi-api-budgetcenter-v1-delete-budget-center-request
- name: api.budgetcenter.v1.GetBudgetCenterApiReply
  property_count: 1
  slug: didi-api-budgetcenter-v1-get-budget-center-api-reply
- name: api.budgetcenter.v1.GetBudgetCenterApiRequest
  property_count: 12
  slug: didi-api-budgetcenter-v1-get-budget-center-api-request
- name: api.budgetcenter.v1.UpdateBudgetCenterRequest
  property_count: 21
  slug: didi-api-budgetcenter-v1-update-budget-center-request
- name: api.city.v1.CreateWorkplaceRequest
  property_count: 7
  slug: didi-api-city-v1-create-workplace-request
- name: api.city.v1.DeleteWorkplaceRequest
  property_count: 7
  slug: didi-api-city-v1-delete-workplace-request
- name: api.city.v1.ListAirportCityApiReply
  property_count: 1
  slug: didi-api-city-v1-list-airport-city-api-reply
- name: api.city.v1.ListCityApiReply
  property_count: 1
  slug: didi-api-city-v1-list-city-api-reply
- name: api.city.v1.ListHotelCityApiReply
  property_count: 1
  slug: didi-api-city-v1-list-hotel-city-api-reply
- name: api.city.v1.ListTrainCityApiReply
  property_count: 1
  slug: didi-api-city-v1-list-train-city-api-reply
- name: api.extend.v1.ExtendBatchSyncApiReply
  property_count: 1
  slug: didi-api-extend-v1-extend-batch-sync-api-reply
- name: api.extend.v1.ExtendBatchSyncRequest
  property_count: 9
  slug: didi-api-extend-v1-extend-batch-sync-request
- name: api.extend.v1.ListExtendApiReply
  property_count: 1
  slug: didi-api-extend-v1-list-extend-api-reply
- name: api.extend.v1.ListExtendApiRequest
  property_count: 6
  slug: didi-api-extend-v1-list-extend-api-request
- name: api.extend.v1.UpdateExtendStatusApiReply
  property_count: 1
  slug: didi-api-extend-v1-update-extend-status-api-reply
- name: api.extend.v1.UpdateExtendStatusRequest
  property_count: 9
  slug: didi-api-extend-v1-update-extend-status-request
- name: api.legalentity.v1.LegalEntityCreateApiReply
  property_count: 1
  slug: didi-api-legalentity-v1-legal-entity-create-api-reply
- name: api.legalentity.v1.LegalEntityCreateRequest
  property_count: 15
  slug: didi-api-legalentity-v1-legal-entity-create-request
- name: api.legalentity.v1.LegalEntityDelRequest
  property_count: 7
  slug: didi-api-legalentity-v1-legal-entity-del-request
- name: api.legalentity.v1.LegalEntityFilterApiReply
  property_count: 1
  slug: didi-api-legalentity-v1-legal-entity-filter-api-reply
- name: api.legalentity.v1.LegalEntityFilterApiRequest
  property_count: 9
  slug: didi-api-legalentity-v1-legal-entity-filter-api-request
- name: api.legalentity.v1.LegalEntityUpdateRequest
  property_count: 16
  slug: didi-api-legalentity-v1-legal-entity-update-request
- name: api.member.v1.CreateMemberRequest
  property_count: 8
  slug: didi-api-member-v1-create-member-request
- name: api.member.v1.DeleteMemberRequest
  property_count: 7
  slug: didi-api-member-v1-delete-member-request
- name: api.member.v1.ListMemberApiReply
  property_count: 1
  slug: didi-api-member-v1-list-member-api-reply
- name: api.member.v1.ListMemberApiRequest
  property_count: 13
  slug: didi-api-member-v1-list-member-api-request
- name: api.member.v1.MemberDetailApiReply
  property_count: 1
  slug: didi-api-member-v1-member-detail-api-reply
- name: api.member.v1.UpdateMemberRequest
  property_count: 9
  slug: didi-api-member-v1-update-member-request
- name: api.order.v1.FlightEstimatePriceApiReply
  property_count: 1
  slug: didi-api-order-v1-flight-estimate-price-api-reply
- name: api.order.v1.FlightOrderDetailApiReply
  property_count: 1
  slug: didi-api-order-v1-flight-order-detail-api-reply
- name: api.order.v1.GetOrderApiReply
  property_count: 1
  slug: didi-api-order-v1-get-order-api-reply
- name: api.order.v1.HotelOrderDetailApiReply
  property_count: 1
  slug: didi-api-order-v1-hotel-order-detail-api-reply
- name: api.order.v1.TrainOrderDetailApiReply
  property_count: 1
  slug: didi-api-order-v1-train-order-detail-api-reply
- name: api.order.v1.TransferTrainTicketFilterApiReply
  property_count: 1
  slug: didi-api-order-v1-transfer-train-ticket-filter-api-reply
- name: api.rank.v1.CreateRankApiReply
  property_count: 1
  slug: didi-api-rank-v1-create-rank-api-reply
- name: api.rank.v1.CreateRankRequest
  property_count: 6
  slug: didi-api-rank-v1-create-rank-request
- name: api.rank.v1.DeleteRankRequest
  property_count: 7
  slug: didi-api-rank-v1-delete-rank-request
- name: api.rank.v1.ListRankApiReply
  property_count: 1
  slug: didi-api-rank-v1-list-rank-api-reply
- name: api.rank.v1.ListRankApiRequest
  property_count: 7
  slug: didi-api-rank-v1-list-rank-api-request
- name: api.rank.v1.UpdateRankRequest
  property_count: 7
  slug: didi-api-rank-v1-update-rank-request
- name: api.regulation.v1.GetRegulationApiReply
  property_count: 1
  slug: didi-api-regulation-v1-get-regulation-api-reply
- name: api.regulation.v1.GetRegulationApiRequest
  property_count: 6
  slug: didi-api-regulation-v1-get-regulation-api-request
- name: api.regulation.v1.ListRegulationApiReply
  property_count: 1
  slug: didi-api-regulation-v1-list-regulation-api-reply
- name: api.regulation.v1.ListRegulationApiRequest
  property_count: 5
  slug: didi-api-regulation-v1-list-regulation-api-request
- name: api.role.v1.ListRoleApiReply
  property_count: 1
  slug: didi-api-role-v1-list-role-api-reply
- name: api.role.v1.ListRoleApiRequest
  property_count: 5
  slug: didi-api-role-v1-list-role-api-request
- name: api.traveler.v1.CreateTravelerRequest
  property_count: 6
  slug: didi-api-traveler-v1-create-traveler-request
- name: api.traveler.v1.DeleteTravelerRequest
  property_count: 6
  slug: didi-api-traveler-v1-delete-traveler-request
jsonld:
- class_count: 120
  name: Didi Context
  property_count: 574
  slug: didi-context
layout: provider
modified: '2026-07-18'
name: Didi
nav: Providers
network: true
overview: 'Didi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Approval API, Auth API, Auth2 API, and 12 more. Tagged areas include Company, Mobility, Ride Hailing, Transportation, and Enterprise Travel.


  The Didi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Didi''s developer surface includes documentation, getting-started guide, authentication, and 18 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Didi API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 5
  slug: didi-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.89
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/didi/didi-2026-07-25T211941.png
security:
- kind: authentication
  name: Didi Authentication
  slug: didi-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Didi Domain Security
  slug: didi-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: didi-legal-entity-create-and-query
  slug: didi-legal-entity-create-and-query
  url: https://artifacts.apis.io/didi/skills/didi-legal-entity-create-and-query.md
slug: didi
tags:
- Company
- Mobility
- Ride Hailing
- Transportation
- Enterprise Travel
- Expense Management
- OAuth
- Authentication
- Autonomous Driving
- Robotaxi
- Self-Driving
website: https://www.didiglobal.com
---
