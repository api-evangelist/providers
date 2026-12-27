---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP API allows AI agents to access Baozugong data such as recommendations, portfolio, etc.
  name: MCP
  slug: mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/baozugong-app/plans/baozugong-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baozugong-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/baozugong-app/changelog/baozugong-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/baozugong-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/baozugong-app/llms/baozugong-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baozugong-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/baozugong-app/mcp/baozugong-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baozugong-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/baozugong-app/well-known/baozugong-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baozugong-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/baozugong-app/hosts/baozugong-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baozugong-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/baozugong-app/vendors/baozugong-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baozugong-app-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://baozugong.app/changelog
- group: auth
  href: https://artifacts.apis.io/baozugong-app/security/baozugong-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baozugong-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baozugong.app/
- group: docs
  title: ''
  type: Documentation
  url: https://baozugong.app/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://baozugong.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://baozugong.app/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baozugong.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baozugong.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genki3ng
- group: commercial
  href: https://artifacts.apis.io/baozugong-app/terms/baozugong-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baozugong-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baozugong-app/privacy/baozugong-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baozugong-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baozugong-app/eligibility/baozugong-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baozugong-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baozugong-app/ai-preferences/baozugong-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baozugong-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/baozugong-app/data-license/baozugong-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baozugong-app-data-license.yml
created: '2026-11-02'
description: 包租公（Baozugong / YieldLord）是美股投资者的免费 AI 期权收租管家：把你长期看好的股票「租」出去——卖 Covered Call / Cash Secured Put / Wheel，每周收租金，好公司拿得住、拿得久。开仓前用 RENT 14 因子帮你挑合约，开仓后每个交易日帮你盯仓提醒。券商只读、不碰钱、不代下单。 包租公两档：免费档一直免费，完整覆盖挑合约、盯持仓与复盘，每月 30 次计算和生成额度；Gold 创始会员价 ¥100/月（海外 $14.99），券商自动同步、持仓主动提醒、不限次、可接 AI agent。免费领取 14 天 Gold 试用，不绑卡、不自动续费。
examples:
- key_count: 3
  name: 包租公 Mcp Tools
  slug: baozugong-app-mcp-tools
image: https://baozugong.app/icons/og-1200x630-v5.png
layout: provider
mcp_servers:
- description: Remote MCP server at baozugong.app requiring OAuth.
  name: 包租公 MCP Server
  slug: baozugong-app-mcp-yml
modified: '2026-11-02'
name: 包租公
nav: Providers
network: true
overview: '包租公 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investing, Artificial Intelligence, Options, and US Stocks.


  包租公''s developer surface includes changelog, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: 包租公 Plans Pricing
  plan_count: 2
  slug: baozugong-app-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 包租公 Domain Security
  slug: baozugong-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baozugong-app
tags:
- Finance
- Investing
- Artificial Intelligence
- Options
- US Stocks
website: https://baozugong.app/
---
