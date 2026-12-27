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
  - sandbox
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol (MCP) server published by Anotaê at dados.anotae.app.br/mcp. The server is listed in the Official MCP Registry under the namespace br.app.anotae.dados/mcp and exposes a t
  name: Anotaê Receita Federal MCP
  slug: anota-receita-federal-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/app-br/rate-limits/app-br-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/app-br-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/app-br/plans/app-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/app-br-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/app-br/conventions/app-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/app-br-conventions.yml
- group: start
  href: https://artifacts.apis.io/app-br/sandbox/app-br-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/app-br-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/app-br/authentication/app-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/app-br-authentication.yml
- group: auth
  href: https://artifacts.apis.io/app-br/scopes/app-br-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/app-br-scopes.yml
- group: design
  href: https://artifacts.apis.io/app-br/conformance/app-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/app-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/app-br/llms/app-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/app-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/app-br/well-known/app-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/app-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/app-br/hosts/app-br-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/app-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/app-br/vendors/app-br-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/app-br-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.app.br/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.app.br/
- group: start
  title: ''
  type: Login
  url: https://dados.anotae.app.br/login
- group: docs
  title: ''
  type: Documentation
  url: https://doc.app.br/
- group: auth
  href: https://artifacts.apis.io/app-br/security/app-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/app-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dados.anotae.app.br/
- group: commercial
  title: ''
  type: Pricing
  url: https://dados.anotae.app.br/planos
created: '2026-12-24'
description: Anotaê (listed in the MCP Registry as "Receita Federal do Brasil (Anotaê Dados Abertos)") is a Brazilian B2B sales intelligence and prospecting platform that turns the Dados Abertos (open data) of the Receita Federal do Brasil into a searchable registry of active companies. Users filter companies by CNAE (economic activity), state, municipality, neighbourhood, tax regime (MEI / Simples Nacional), capital social and corporate age; reveal CNPJ-level contacts such as WhatsApp, business e-mail and the Quadro de Sócios e Administradores (QSA); and export CSV lists for CRM workflows. A remote Model Context Protocol server published at dados.anotae.app.br/mcp exposes the same registry to AI agents.
image: https://dados.anotae.app.br/static/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Streamable HTTP endpoint
  slug: mcp-streamable-http-endpoint
modified: '2026-12-25'
name: Anotaê
nav: Providers
network: true
overview: 'Anotaê is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B Data, Sales Intelligence, Lead Generation, and Company Registry.


  Anotaê''s developer surface includes sandbox, authentication, support, documentation, pricing, and 13 more developer resources.'
plans:
- name: Anotaê Plans Pricing
  plan_count: 4
  slug: app-br-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: Anotaê Rate Limits
  slug: app-br-rate-limits
scopes:
- name: Anotaê Scopes
  scope_count: 1
  slug: app-br-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 13.3
      score: 21.7
      weight: 0.15
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Anotaê Authentication
  slug: app-br-authentication
  summary_line: oauth2/apiKey/http · 3 schemes
- kind: domain-security
  name: Anotaê Domain Security
  slug: app-br-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: app-br
tags:
- Company
- B2B Data
- Sales Intelligence
- Lead Generation
- Company Registry
- Brazil
- Open Data
- CNPJ
- MCP
website: https://dados.anotae.app.br/
---
