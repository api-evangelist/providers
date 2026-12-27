---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) for managing Bastrio workspaces: servers and connection tests, SSH terminal sessions and commands, SFTP/FTP file operations, read-only and approved database '
  name: Bastrio MCP Server
  slug: bastrio-mcp
artifact_total: 7
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bastr.io/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bastr.io/en/privacy/
- group: operate
  href: https://artifacts.apis.io/bastr-io/rate-limits/bastr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bastr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bastr-io/plans/bastr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bastr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bastr-io/conventions/bastr-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bastr-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bastr-io/conventions/bastr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bastr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bastr-io/authentication/bastr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bastr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bastr-io/scopes/bastr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bastr-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bastr-io/conformance/bastr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bastr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bastr-io/llms/bastr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bastr-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/bastr-io/well-known/bastr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bastr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bastr-io/hosts/bastr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bastr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bastr-io/vendors/bastr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bastr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bastr-io/security/bastr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bastr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bastr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bastr.io/en/articles/
- group: commercial
  title: ''
  type: Pricing
  url: https://bastr.io/en/#price
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://bastr.io/api/mcp
  - status: 200
    url: https://bastr.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Bastrio (Bastr.io) is a browser-native remote infrastructure workspace offering online SSH, Telnet and WinRM terminals, SFTP/FTP/FTPS file transfer, browser RDP and VNC remote desktop, and database consoles for MySQL/MariaDB, PostgreSQL, SQL Server, Redis and MongoDB, with shared team workspaces, proxy routing and domain hosting. It runs a hosted Streamable HTTP MCP server, listed in the official MCP Registry as io.bastr/bastrio, that lets AI agents manage servers, terminals, files, databases and proxies under scoped API keys or OAuth, with browser approval required for high-impact actions.
image: https://bastr.io/brand/bastrio-combo-badge-square-transparent.png
layout: provider
mcp_servers:
- description: Remote infrastructure management MCP. Access is scoped by your personal Bastrio MCP API key; high-impact changes require browser approval.
  name: Bastrio MCP server
  slug: bastrio-mcp
modified: '2026-12-24'
name: Bastrio
nav: Providers
network: true
overview: 'Bastrio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Remote Access, SSH, SFTP, and Remote Desktop.


  Bastrio''s developer surface includes authentication, documentation, pricing, and 14 more developer resources.'
plans:
- name: Bastrio Plans Pricing
  plan_count: 4
  slug: bastr-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Bastrio Rate Limits
  slug: bastr-io-rate-limits
scopes:
- name: Bastrio Scopes
  scope_count: 10
  slug: bastr-io-scopes
  summary_line: 10 scopes
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 26.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.37
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bastrio Authentication
  slug: bastr-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bastrio Domain Security
  slug: bastr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bastr-io
tags:
- Company
- Remote Access
- SSH
- SFTP
- Remote Desktop
- Database
- MCP
- Infrastructure Management
- DevOps
website: https://bastr.io/
---
