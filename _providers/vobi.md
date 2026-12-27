---
access_model:
  confidence: high
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
- description: MCP da Vobi connects the Vobi construction-management platform to ChatGPT, Claude and other MCP-capable assistants as a custom connector, letting the assistant query project data and create records su
  name: Vobi MCP Server
  slug: mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/vobi/authentication/vobi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vobi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vobi/scopes/vobi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vobi-scopes.yml
- group: agent
  href: https://artifacts.apis.io/vobi/mcp/vobi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vobi-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/vobi/plans/vobi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vobi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vobi/changelog/vobi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vobi-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vobi/llms/vobi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vobi-llms.txt
- group: agent
  href: https://artifacts.apis.io/vobi/well-known/vobi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vobi-well-known.yml
- group: other
  href: https://artifacts.apis.io/vobi/hosts/vobi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vobi-hosts.yml
- group: build
  href: https://artifacts.apis.io/vobi/integrations/vobi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vobi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vobi/vendors/vobi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vobi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vobi/security/vobi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vobi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vobi.com.br
- group: company
  title: ''
  type: Blog
  url: https://www.vobi.com.br/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.vobi.com.br/sign-up
- group: start
  title: ''
  type: Login
  url: https://plataforma.vobi.com.br/login
- group: operate
  title: ''
  type: HelpCenter
  url: https://ajuda.vobi.com.br/pt-BR
- group: docs
  title: ''
  type: Documentation
  url: https://ajuda.vobi.com.br/pt-BR
- group: operate
  title: ''
  type: ChangeLog
  url: https://ajuda.vobi.com.br/pt-br/collections/2612734-atualizacoes
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vobi.com.br/vobi-pay-precos-e-taxas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homehero-cdn.s3.sa-east-1.amazonaws.com/Termos+de+uso+-+Vobi+-+website.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homehero-cdn.s3.sa-east-1.amazonaws.com/Poli%CC%81tica_Externa_Vobi.pdf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://homehero-cdn.s3.sa-east-1.amazonaws.com/Poli%CC%81tica_Externa_Vobi.pdf
- group: other
  title: ''
  type: Leadership
  url: https://www.vobi.com.br/team/equipe-vobi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vobibr
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCaOA4b_G2UXA9KNYB4twu9A
- group: company
  title: ''
  type: Careers
  url: https://go.vobi.com.br/carreira
coverage:
  checked: '2026-12-24'
  detail: Vobi's only machine surface is the MCP connector at api.vobi.com.br/mcp, which answers 401 and is OAuth-protected for signed-in customers of an invite-only platform, and no public REST reference or OpenAPI is published on www.vobi.com.br or the ajuda.vobi.com.br help center.
  evidence:
  - status: 401
    url: https://api.vobi.com.br/mcp
  - status: 200
    url: https://api.vobi.com.br/.well-known/oauth-protected-resource/mcp
  - status: 200
    url: https://www.vobi.com.br/funcionalidades/mcp-da-vobi
  reason: auth-required
  state: gated
created: '2026-12-24'
description: Vobi is a São Paulo construction and project management SaaS for Brazilian builders, renovation and engineering firms, developers, contractors and architecture and interior design offices. It combines budgeting with native SINAPI cost tables, scheduling, financial and purchasing management, site diaries, a client portal, a sales CRM, the Vobi Cobranças payments add-on (powered by Asaas), WhatsApp-driven AI agents, and an MCP connector that lets ChatGPT, Claude and other assistants read and write project data. Founded in 2021 and backed by Y Combinator; the platform is invite-only and publishes no public REST API.
image: https://www.vobi.com.br/_cdn/5eea5dfec93ece3437353cb2/6b2932c1315d7d40dddc6eaa_Substitui%C3%A7%C3%A3o%20opengraphs.webp
layout: provider
mcp_servers:
- description: Vobi documents "MCP da Vobi", a Model Context Protocol integration that connects the Vobi construction-management platform to ChatGPT, Claude and other MCP-capable assistants as a custom connector. Th
  name: MCP da Vobi
  slug: mcp-da-vobi
modified: '2026-12-24'
name: Vobi
nav: Providers
network: true
overview: 'Vobi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Project Management, Architecture, and Brazil.


  Vobi''s developer surface includes authentication, changelog, engineering blog, signup flow, documentation, pricing, YouTube channel, and 19 more developer resources.'
plans:
- name: Vobi Plans Pricing
  plan_count: 1
  slug: vobi-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Vobi Rate Limits
  slug: vobi-rate-limits
scopes:
- name: Vobi Scopes
  scope_count: 2
  slug: vobi-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 19.5
      score: 26.8
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vobi Authentication
  slug: vobi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vobi Domain Security
  slug: vobi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vobi
tags:
- Company
- Construction
- Project Management
- Architecture
- Brazil
- MCP
- AI Agents
- Payments
website: https://www.vobi.com.br
---
