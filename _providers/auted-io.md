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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, OAuth 2.1 with PKCE, scope auted.leer) that lets ChatGPT and Claude read an Auted company's issued invoices, expenses, receivables, income without invoices, VAT led
  name: Auted MCP Server
  slug: auted-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/auted-io/plans/auted-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auted-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/auted-io/security/auted-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auted-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/auted-io/authentication/auted-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/auted-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/auted-io/scopes/auted-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/auted-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/auted-io/llms/auted-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auted-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/auted-io/mcp/auted-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/auted-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/auted-io/well-known/auted-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auted-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/auted-io/hosts/auted-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/auted-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/auted-io/integrations/auted-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/auted-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/auted-io/vendors/auted-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/auted-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/auted-io/security/auted-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auted-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auted.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.auted.io/chatgpt-y-claude/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.auted.io/
- group: start
  title: ''
  type: SignUp
  url: https://panel.auted.io/alta
- group: start
  title: ''
  type: Login
  url: https://panel.auted.io/
- group: company
  title: ''
  type: Blog
  url: https://www.auted.io/noticias/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://panel.auted.io/legal/condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auted.io/privacidad/
- group: auth
  title: ''
  type: Security
  url: https://www.auted.io/seguridad/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.auted.io/privacidad/
- group: other
  title: ''
  type: DataResidency
  url: https://www.auted.io/seguridad/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.auted.io/privacidad/
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.auted.io/seguridad/
- group: other
  title: ''
  type: X
  url: https://x.com/Auted_io
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/auted.io/
created: '2026-12-24'
description: Auted is an AI service for freelancers (autónomos) and small businesses in Spain that does their administrative work through four agents (Sales, Expenses, Bank and Taxes) - issuing invoices and quotes, chasing payments, reading supplier invoices, reconciling bank statements and preparing VAT and other tax-form drafts for the accountant, with VERI*FACTU support. It exposes a remote MCP server (OAuth 2.1 with PKCE) at panel.auted.io/mcp that lets Claude and ChatGPT read a company's invoices, expenses, receivables, VAT ledgers and modelo 303/210 calculations, and optionally leave draft invoices. Auted is developed and sold by Amveris Management L.L.C-FZ (Meydan, Dubai, UAE).
image: https://panel.auted.io/iconos/auted-180.png
layout: provider
mcp_servers:
- description: Invoices, expenses, receivables and VAT of businesses in Spain, from Auted. Optional draft invoices.
  name: Auted MCP server
  slug: io-auted-auted
modified: '2026-12-24'
name: Auted
nav: Providers
network: true
overview: 'Auted is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Invoicing, Tax, and Spain.


  Auted''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 21 more developer resources.'
plans:
- name: Auted Plans Pricing
  plan_count: 4
  slug: auted-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Auted Rate Limits
  slug: auted-io-rate-limits
scopes:
- name: Auted Scopes
  scope_count: 1
  slug: auted-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.77
      facet: regulatory
      mean: 15.1
      score: 46.9
      weight: 0.15
    base: 25.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Auted Authentication
  slug: auted-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Auted Domain Security
  slug: auted-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Auted Vulnerability Disclosure
  slug: auted-io-vulnerability-disclosure
  summary_line: contact published
slug: auted-io
tags:
- Company
- Accounting
- Invoicing
- Tax
- Spain
- MCP
- Artificial Intelligence
- Small Business
website: https://www.auted.io/
---
