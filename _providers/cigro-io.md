---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) exposing a Cigro v2 workspace to AI agents: workspace overview, sales, ad, profit, SKU-margin and cancellation reports, non-PII order lines, missing-COGS audits, pr'
  name: Cigro MCP Server
  slug: cigro-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/cigro-io/plans/cigro-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cigro-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cigro-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cigro-io/conventions/cigro-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cigro-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cigro-io/authentication/cigro-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cigro-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cigro-io/scopes/cigro-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cigro-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cigro-io/conformance/cigro-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cigro-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cigro-io/llms/cigro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cigro-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cigro-io/mcp/cigro-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cigro-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cigro-io/well-known/cigro-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cigro-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cigro-io/hosts/cigro-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cigro-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cigro-io/integrations/cigro-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cigro-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cigro-io/vendors/cigro-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cigro-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cigro-io/security/cigro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cigro-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cigro.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cigro.io/en/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cigro.io/en/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cigro.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.cigro.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.cigro.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cigro.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cigro.io/en/%EB%B3%B5%EC%A0%9C-%EC%84%9C%EB%B9%84%EC%8A%A4%EC%9D%B4%EC%9A%A9%EC%95%BD%EA%B4%80
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cigro-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cigro
- group: other
  title: ''
  type: DataResidency
  url: https://www.cigro.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.cigro.io/privacy-policy
created: '2026-12-24'
description: Cigro (씨그로, operated by 씨그로 주식회사 / Seegro Co., Ltd., Seoul) is a Korean B2B e-commerce analytics SaaS that collects sales, order, cancellation and ad-spend data from Korean marketplaces, D2C storefronts, OMS tools and ad platforms (Coupang, Naver SmartStore, Cafe24, Musinsa, Olive Young, Sabangnet, Meta, Google, Naver and Kakao ads), normalizes options into SKUs, and computes COGS, contribution margin and net profit. Its developer surface is a remote MCP server at https://v2.cigro.io/mcp (Streamable HTTP, OAuth 2.1 with PKCE, DCR and CIMD) that lets Claude, ChatGPT, Claude Code and other agents query that data, run preview-then-confirm cost and SKU changes, and build BI dashboards.
image: https://static.wixstatic.com/media/9cdbbf_47b5e7fcaa224b669a7cd1e49f668f26~mv2.jpg/v1/fill/w_1200,h_630,al_c/9cdbbf_47b5e7fcaa224b669a7cd1e49f668f26~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at v2.cigro.io over streamable HTTP requiring OAuth; 28 tools listed.
  name: Cigro MCP Server
  slug: io-cigro-cigro-mcp
- description: ''
  name: Cigro MCP Server
  slug: server-json
modified: '2026-12-24'
name: Cigro
nav: Providers
network: true
overview: 'Cigro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Analytics, MCP, and South Korea.


  Cigro''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Cigro Plans Pricing
  plan_count: 5
  slug: cigro-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Cigro Rate Limits
  slug: cigro-io-rate-limits
scopes:
- name: Cigro Scopes
  scope_count: 10
  slug: cigro-io-scopes
  summary_line: 10 scopes
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 32.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.24
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cigro Authentication
  slug: cigro-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cigro Domain Security
  slug: cigro-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: cigro-ecommerce-mcp
  slug: cigro-io-cigro-ecommerce-mcp
  url: https://artifacts.apis.io/cigro-io/skills/cigro-io-cigro-ecommerce-mcp.md
slug: cigro-io
tags:
- Company
- E-Commerce
- Analytics
- MCP
- South Korea
- Advertising
- Profitability
- Business Intelligence
website: https://www.cigro.io/
---
