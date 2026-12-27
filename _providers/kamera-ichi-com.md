---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Kamera-ichi 器材市集 Agentic Access
  operation_count: 3
  slug: kamera-ichi-com-agentic-access
  summary_line: 3 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://kamera-ichi.com/api
  baseurl_source: declared
  description: Bearer token 帳密驗證流程
  name: Kamera-ichi 器材市集 Auth API
  slug: kamera-ichi-com-auth-api
- baseURL: https://kamera-ichi.com/api
  baseurl_source: declared
  description: 系統健康與中繼資料
  name: Kamera-ichi 器材市集 System API
  slug: kamera-ichi-com-system-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/kamera-ichi-com/data-model/kamera-ichi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kamera-ichi-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kamera-ichi-com/agentic-access/kamera-ichi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kamera-ichi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kamera-ichi-com/plans/kamera-ichi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kamera-ichi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kamera-ichi-com/rules/kamera-ichi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kamera-ichi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kamera-ichi-com/vocabulary/kamera-ichi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kamera-ichi-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/kamera-ichi-com/changelog/kamera-ichi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kamera-ichi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/kamera-ichi-com/authentication/kamera-ichi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kamera-ichi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kamera-ichi-com/errors/kamera-ichi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kamera-ichi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kamera-ichi-com/conformance/kamera-ichi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kamera-ichi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kamera-ichi-com/llms/kamera-ichi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kamera-ichi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kamera-ichi-com/a2a/kamera-ichi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kamera-ichi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/kamera-ichi-com/mcp/kamera-ichi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kamera-ichi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kamera-ichi-com/mcp/kamera-ichi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kamera-ichi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kamera-ichi-com/well-known/kamera-ichi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kamera-ichi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kamera-ichi-com/hosts/kamera-ichi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kamera-ichi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kamera-ichi-com/vendors/kamera-ichi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kamera-ichi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kamera-ichi.com/terms
- group: operate
  title: ''
  type: Support
  url: https://kamera-ichi.com/help
- group: auth
  title: ''
  type: Security
  url: https://kamera-ichi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kamera-ichi.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://kamera-ichi.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://kamera-ichi.com/api/auth/register
- group: auth
  href: https://artifacts.apis.io/kamera-ichi-com/security/kamera-ichi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kamera-ichi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kamera-ichi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kamera-ichi.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://kamera-ichi.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://kamera-ichi.com/pricing.md
- group: auth
  title: ''
  type: Authentication
  url: https://kamera-ichi.com/auth.md
- group: agent
  title: ''
  type: LLMs
  url: https://kamera-ichi.com/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kamera-ichi.com/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Kamera-ichi 器材市集是一個台灣二手相機、鏡頭與攝影器材的交易平台，提供買賣雙方的資訊交流與價格行情。平台支援全台面交與寄送，提供即時價格統計、驗機指南與信用評價，並開放公開的 REST API 與 OpenAPI 3.1 規範，供開發者與 AI 代理人整合搜尋、刊登與查詢二手器材資料。
image: https://kamera-ichi.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at kamera-ichi.com.
  name: Kamera-ichi 器材市集 MCP Server
  slug: kamera-ichi-com-mcp-yml
modified: '2026-11-13'
name: Kamera-ichi 器材市集
nav: Providers
network: true
overview: 'Kamera-ichi 器材市集 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Auth API and System API. Tagged areas include Marketplace, Photography, Secondhand, and Taiwan.


  The Kamera-ichi 器材市集 catalog on APIs.io includes 1 Spectral governance ruleset.


  Kamera-ichi 器材市集''s developer surface includes changelog, authentication, support, signup flow, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: Kamera-ichi 器材市集 Plans Pricing
  plan_count: 4
  slug: kamera-ichi-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Kamera-ichi 器材市集 API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: kamera-ichi-com-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.37
  coverage:
    artifact_dirs: 22
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.4
    contract_governance: 22.0
    contract_quality: 55.7
    developer_ergonomics: 38.8
    discoverability: 68.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kamera-ichi-com/kamera-ichi-com-2026-12-08T222358.png
security:
- kind: authentication
  name: Kamera-ichi 器材市集 Authentication
  slug: kamera-ichi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kamera-ichi 器材市集 Domain Security
  slug: kamera-ichi-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kamera-ichi-com
tags:
- Marketplace
- Photography
- Secondhand
- Taiwan
website: https://kamera-ichi.com/
---
