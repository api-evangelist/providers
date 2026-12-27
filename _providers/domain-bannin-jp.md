---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: partial
    agentic_access: false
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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides domain management services including email authentication, SSL certificates, and DNS operations.
  name: Domain Bannin API
  slug: domain-bannin-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/domain-bannin-jp/plans/domain-bannin-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domain-bannin-jp-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/domain-bannin-jp/llms/domain-bannin-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domain-bannin-jp-llms.txt
- group: agent
  href: https://artifacts.apis.io/domain-bannin-jp/mcp/domain-bannin-jp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/domain-bannin-jp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/domain-bannin-jp/well-known/domain-bannin-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domain-bannin-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/domain-bannin-jp/hosts/domain-bannin-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/domain-bannin-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/domain-bannin-jp/vendors/domain-bannin-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/domain-bannin-jp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://domain-bannin.jp/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://domain-bannin.jp/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://domain-bannin.jp/pricing
- group: company
  title: ''
  type: Blog
  url: https://domain-bannin.jp/blog
- group: auth
  href: https://artifacts.apis.io/domain-bannin-jp/security/domain-bannin-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domain-bannin-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://domain-bannin.jp/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://domain-bannin.jp/.well-known/agent-skills/index.json
coverage:
  detail: The provider's API reference page https://domain-bannin.jp/api returns a 404 HTML page with no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 404
    url: https://domain-bannin.jp/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: ドメイン番人は、メール認証（SPF / DKIM / DMARC）から SSL 証明書、DNS の安定運用まで、20 年のインフラ運用経験を持つ代表が中小企業のドメイン全体を守るサービスです。顧客のメールが届かない、ドメインが期限切れになる、SSL が未設定といったリスクを一つの窓口で診断・対策し、PDF レポートで結果を提供します。自動チェックツールで設定状況を測定し、専門家が目視で確認することで、ビジネスへの影響を最小化します。
image: https://domain-bannin.jp/opengraph-image?4d33698a42fb5cec
layout: provider
mcp_servers:
- description: Remote MCP server at domain-bannin.jp.
  name: ドメイン番人 MCP Server
  slug: domain-bannin-jp-mcp-yml
modified: '2026-11-05'
name: ドメイン番人
nav: Providers
network: true
overview: 'ドメイン番人 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Domain, Security, DNS, Email, and SSL.


  ドメイン番人''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: ドメイン番人 Plans Pricing
  plan_count: 9
  slug: domain-bannin-jp-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 19.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ドメイン番人 Domain Security
  slug: domain-bannin-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: domain-bannin-jp
tags:
- Domain
- Security
- DNS
- Email
- SSL
website: https://domain-bannin.jp/
---
