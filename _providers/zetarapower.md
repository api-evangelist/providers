---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 168
  human_in_the_loop: 10
  name: Zetara Power Agentic Access
  operation_count: 174
  slug: zetarapower-agentic-access
  summary_line: 174 operations · 168 acting · 10 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.zetarapower.com
  baseurl_source: declared
  description: APP控制器
  name: Zetara Power App API
  slug: zetarapower-app-api
- baseURL: https://api.zetarapower.com
  baseurl_source: declared
  description: APP控制器
  name: Zetara Power App Client API
  slug: zetarapower-appclient-api
- baseURL: https://api.zetarapower.com
  baseurl_source: declared
  description: 日志控制器
  name: Zetara Power Log API
  slug: zetarapower-log-api
- baseURL: https://api.zetarapower.com
  baseurl_source: declared
  description: 对外api控制器
  name: Zetara Power Pub API
  slug: zetarapower-pub-api
- baseURL: https://api.zetarapower.com
  baseurl_source: declared
  description: Swagger 自定义功能
  name: Zetara Power Swagger API
  slug: zetarapower-swagger-api
- baseURL: https://api.zetarapower.com
  baseurl_source: declared
  description: APP控制器
  name: Zetara Power Systems API
  slug: zetarapower-systems-api
- baseURL: https://api.zetarapower.com
  baseurl_source: declared
  description: APP控制器
  name: Zetara Power Users API
  slug: zetarapower-users-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/zetarapower/agentic-access/zetarapower-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zetarapower-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zetarapower/rules/zetarapower-rules.yml
  title: ''
  type: Spectral
  url: rules/zetarapower-rules.yml
- group: design
  href: https://artifacts.apis.io/zetarapower/json-ld/zetarapower-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zetarapower-context.jsonld
- group: design
  href: https://artifacts.apis.io/zetarapower/vocabulary/zetarapower-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zetarapower-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zetarapower/data-model/zetarapower-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zetarapower-data-model.yml
- group: design
  href: https://artifacts.apis.io/zetarapower/conventions/zetarapower-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zetarapower-conventions.yml
- group: design
  href: https://artifacts.apis.io/zetarapower/lifecycle/zetarapower-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zetarapower-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zetarapower/conformance/zetarapower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zetarapower-conformance.yml
- group: other
  href: https://artifacts.apis.io/zetarapower/overlays/zetarapower-app-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zetarapower-app-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zetarapower/hosts/zetarapower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zetarapower-hosts.yml
- group: auth
  href: https://artifacts.apis.io/zetarapower/security/zetarapower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zetarapower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zetarapower.com/en/
- group: company
  title: ''
  type: About
  url: https://www.zetarapower.com/en/lists/156.html
- group: company
  title: ''
  type: Blog
  url: https://www.zetarapower.com/en/lists/114.html
- group: operate
  title: ''
  type: Support
  url: https://www.zetarapower.com/en/lists/8.html
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ZetaraPower
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/zetarapower
created: '2026-12-02'
description: Shenzhen Zetara Power Technology Co., Ltd. (深圳市泽塔电源技术股份有限公司, Zetara Power / zetarapower) is a Shenzhen-based ODM supplier of new energy solutions, with R&D and production of lithium-ion (LiFePO4) battery cells, BMS and EMS. It supplies residential, commercial and industrial energy storage systems (C&I BESS, container ESS, residential all-in-one), RV, e-golf, telecom, UPS and multipurpose batteries, with a factory in Jiangmen, Guangdong. No public developer API, documentation or developer portal was found on its website. Originally surfaced via the API Evangelist harvest backlog (secondary-market listing on EquityZen).
image: https://www.zetarapower.com/uploads/images/20230803/fa74985d82360fedd44352997898d0fa.png
json_schemas:
- name: GetInvSpecBySnOuput
  property_count: 13
  slug: zetarapower-get-inv-spec-by-sn-ouput
- name: GetSystemDetailOutput
  property_count: 262
  slug: zetarapower-get-system-detail-output
- name: SaveInsSystemConfigInput
  property_count: 35
  slug: zetarapower-save-ins-system-config-input
- name: sys_operationloginput
  property_count: 17
  slug: zetarapower-sys-operationloginput
- name: sys_safety_data
  property_count: 44
  slug: zetarapower-sys-safety-data
- name: UpdateConfigBySnForPubInput
  property_count: 47
  slug: zetarapower-update-config-by-sn-for-pub-input
jsonld:
- class_count: 120
  name: Zetarapower Context
  property_count: 256
  slug: zetarapower-context
layout: provider
modified: '2026-12-02'
name: Zetara Power
nav: Providers
network: true
overview: 'Zetara Power publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including App API, App Client API, Log API, and 4 more. Tagged areas include Company, Energy Storage, Lithium Batteries, Battery Manufacturing, and Renewable Energy.


  The Zetara Power catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zetara Power''s developer surface includes engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: Zetara Power Plans Pricing
  plan_count: 0
  slug: zetarapower-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Zetara Power Rate Limits
  slug: zetarapower-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Zetara Power API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: zetarapower-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 13.2
      score: 5.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.41
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Zetara Power Domain Security
  slug: zetarapower-domain-security
  summary_line: TLSv1.3
slug: zetarapower
tags:
- Company
- Energy Storage
- Lithium Batteries
- Battery Manufacturing
- Renewable Energy
- Hardware
- China
website: https://www.zetarapower.com/en/
---
