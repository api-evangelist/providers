---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/duediligencemcp-com/plans/duediligencemcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/duediligencemcp-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/security/duediligencemcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/duediligencemcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/authentication/duediligencemcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duediligencemcp-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/llms/duediligencemcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duediligencemcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/mcp/duediligencemcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duediligencemcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/well-known/duediligencemcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duediligencemcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/well-known/duediligencemcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/duediligencemcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/duediligencemcp-com/well-known/duediligencemcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/duediligencemcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/duediligencemcp-com/hosts/duediligencemcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duediligencemcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/duediligencemcp-com/vendors/duediligencemcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duediligencemcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://duediligencemcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://duediligencemcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duediligencemcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://duediligencemcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://duediligencemcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://duediligencemcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://duediligencemcp.com/connect
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/security/duediligencemcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/duediligencemcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/duediligencemcp-com/security/duediligencemcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duediligencemcp-com-domain-security.yml
- group: company
  href: https://duediligencemcp.com/
  title: ''
  type: Website
  url: https://duediligencemcp.com/?ref=apisio
- group: docs
  title: ''
  type: Documentation
  url: https://duediligencemcp.com/docs
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://duediligencemcp.com/openapi.json
  - status: 401
    url: https://duediligencemcp.com/api/graphql
  - status: 401
    url: https://duediligencemcp.com/mcp
  - status: 401
    url: https://dev.duediligencemcp.com/api/graphql
  - status: 401
    url: https://dev.duediligencemcp.com/mcp
  - status: 200
    url: https://duediligencemcp.com/?ref=apisio
  reason: partner-login
  state: gated
created: '2026-12-16'
description: Due Diligence MCP provides a due diligence API and MCP server for AI agents, offering company register records, officer and owner data, sanctions screening against US and UK lists, major shareholder information, SEC filings with full text, company profiles, and US federal contracts. It enables compliance, KYC, procurement, investigative, and journalistic workflows via a single REST or MCP interface, with free tier credits and detailed documentation.
image: https://duediligencemcp.com/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at duediligencemcp.com requiring OAuth.
  name: Due Diligence MCP MCP Server
  slug: duediligencemcp-com-mcp-yml
modified: '2026-12-16'
name: Due Diligence MCP
nav: Providers
network: true
overview: 'Due Diligence MCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Due Diligence, Compliance, KYC, and AI Agents.


  Due Diligence MCP''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Due Diligence MCP Plans Pricing
  plan_count: 5
  slug: duediligencemcp-com-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    base: 29.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Due Diligence MCP Authentication
  slug: duediligencemcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Due Diligence MCP Domain Security
  slug: duediligencemcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Due Diligence MCP Vulnerability Disclosure
  slug: duediligencemcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: duediligencemcp-com
tags:
- Company
- Due Diligence
- Compliance
- KYC
- AI Agents
website: https://duediligencemcp.com/
---
