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
    mcp_registry_listing: na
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP connector behind Tributi''s ''Hazlo conversando'' experience: users add https://mcp.tributi.com/mcp as a custom connector in ChatGPT or Claude and prepare their Colombian income tax return by '
  name: Tributi MCP Server
  slug: tributi-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/tributi/mcp/tributi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tributi-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/tributi/plans/tributi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tributi-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tributi/authentication/tributi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tributi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tributi/scopes/tributi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tributi-scopes.yml
- group: agent
  href: https://artifacts.apis.io/tributi/llms/tributi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tributi-llms.txt
- group: agent
  href: https://artifacts.apis.io/tributi/well-known/tributi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tributi-well-known.yml
- group: other
  href: https://artifacts.apis.io/tributi/hosts/tributi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tributi-hosts.yml
- group: build
  href: https://artifacts.apis.io/tributi/integrations/tributi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tributi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tributi/vendors/tributi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tributi-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.tributi.com
- group: auth
  href: https://artifacts.apis.io/tributi/security/tributi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tributi-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tributi.com/planes
- group: company
  title: ''
  type: Blog
  url: https://www.tributi.com/blog/impuestos
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.tributi.com/blog/ayuda
- group: operate
  title: ''
  type: Support
  url: https://www.tributi.com/blog/preguntas-frecuentes
- group: start
  title: ''
  type: Login
  url: https://app.tributi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tributi.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/5c4ba48132b5c622a3e9c186/68914971db718cf17b6ea4f1_TyC%20Ptd%20Tributi%2001%20Agos%202025.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tributi/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Tributicolombia
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cdn.prod.website-files.com/5c4ba48132b5c622a3e9c186/68914971db718cf17b6ea4f1_TyC%20Ptd%20Tributi%2001%20Agos%202025.pdf
created: '2026-12-24'
description: Tributi is a Colombian income tax filing platform for individuals (declaración de renta para persona natural), operated by IC TECNOLOGÍA S.A.S. and backed by Y Combinator. Users file through a guided web app that connects directly to the DIAN, through a certified Tributi expert, or by conversing with Clara, Tributi's AI agent, from ChatGPT or Claude via a remote, OAuth-protected MCP connector. Tributi also publishes tax guides, deadline calendars and personal finance tools, and sells the service to employers as an employee benefit.
image: https://cdn.prod.website-files.com/5c4ba48132b5c622a3e9c186/686c352ed7cb5ccc868c3e21_Declaracion%20de%20renta%20natural.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tributi.com over streamable HTTP requiring OAuth.
  name: Tributi (Clara)
  slug: tributi-clara
modified: '2026-12-24'
name: Tributi
nav: Providers
network: true
overview: 'Tributi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Tax Filing, Personal Finance, and Colombia.


  Tributi''s developer surface includes authentication, pricing, engineering blog, support, YouTube channel, and 16 more developer resources.'
plans:
- name: Tributi Plans Pricing
  plan_count: 5
  slug: tributi-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Tributi Rate Limits
  slug: tributi-rate-limits
scopes:
- name: Tributi Scopes
  scope_count: 4
  slug: tributi-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.55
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
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tributi Authentication
  slug: tributi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tributi Domain Security
  slug: tributi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tributi
tags:
- Company
- Tax
- Tax Filing
- Personal Finance
- Colombia
- Fintech
- MCP
- AI Agents
website: https://www.tributi.com
---
