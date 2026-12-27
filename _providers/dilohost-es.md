---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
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
  score: 35.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0, MCP 2026-07-28 and 2025-11-25) through which AI agents operate Dilohost hosting. It exposes one tool per area, each with several ac
  name: Dilohost MCP Server
  slug: dilohost-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/dilohost-es/rate-limits/dilohost-es-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dilohost-es-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dilohost-es/plans/dilohost-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dilohost-es-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dilohost-es/conventions/dilohost-es-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dilohost-es-conventions.yml
- group: design
  href: https://artifacts.apis.io/dilohost-es/conventions/dilohost-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dilohost-es-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dilohost-es/authentication/dilohost-es-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dilohost-es-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dilohost-es/scopes/dilohost-es-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dilohost-es-scopes.yml
- group: operate
  href: https://artifacts.apis.io/dilohost-es/lifecycle/dilohost-es-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dilohost-es-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dilohost-es/lifecycle/dilohost-es-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dilohost-es-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dilohost-es/errors/dilohost-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dilohost-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dilohost-es/conformance/dilohost-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dilohost-es-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dilohost-es/llms/dilohost-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dilohost-es-llms.txt
- group: agent
  href: https://artifacts.apis.io/dilohost-es/well-known/dilohost-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dilohost-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/dilohost-es/hosts/dilohost-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dilohost-es-hosts.yml
- group: build
  href: https://artifacts.apis.io/dilohost-es/integrations/dilohost-es-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dilohost-es-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://dilohost.es/
- group: docs
  title: ''
  type: Documentation
  url: https://dilohost.es/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://dilohost.es/docs/inicio-rapido
- group: docs
  title: ''
  type: APIReference
  url: https://dilohost.es/docs/referencia/herramientas
- group: agent
  title: ''
  type: MCPServer
  url: https://dilohost.es/docs/referencia/servidor-mcp
- group: operate
  title: ''
  type: RateLimits
  url: https://dilohost.es/docs/referencia/limites
- group: commercial
  title: ''
  type: Pricing
  url: https://dilohost.es/docs/cuenta/planes
- group: operate
  title: ''
  type: Support
  url: https://dilohost.es/docs/ayuda/soporte
- group: operate
  title: ''
  type: StatusPage
  url: https://dilohost.es/estado
- group: company
  title: ''
  type: Blog
  url: https://dilohost.es/blog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://dilohost.es/llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://dilohost.es/register
- group: start
  title: ''
  type: Login
  url: https://dilohost.es/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dilohost.es/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dilohost.es/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dilohost-es/security/dilohost-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dilohost-es-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dilohost-es/terms/dilohost-es-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dilohost-es-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dilohost-es/privacy/dilohost-es-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dilohost-es-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dilohost-es/eligibility/dilohost-es-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dilohost-es-eligibility.yml
created: '2026-11-05'
description: Dilohost is a Spanish-language managed hosting service built to be operated entirely by AI agents over the Model Context Protocol (MCP). Users ask an agent such as Claude, Codex, ChatGPT, OpenCode, Cursor, GitHub Copilot or Gemini CLI to publish websites and server apps, create PostgreSQL databases, connect or buy domains and set up email mailboxes, and Dilohost carries it out with HTTPS, daily backups and servers in the European Union, with no control panel, servers or FTP to manage.
finops:
- has_sources: true
  method: derived
  name: Dilohost Finops
  primary_unit: subscription
  service_category: ''
  slug: dilohost-es-finops
  template: false
image: https://dilohost.es/images/dilohost-logo.png
layout: provider
mcp_servers:
- description: ''
  name: Dilohost MCP Server
  slug: servidor-mcp
modified: '2026-11-05'
name: Dilohost
nav: Providers
network: true
overview: 'Dilohost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, Web Hosting, MCP, and AI Agents.


  Dilohost''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, support, engineering blog, and 26 more developer resources.'
plans:
- name: Dilohost Plans Pricing
  plan_count: 4
  slug: dilohost-es-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 8
  name: Dilohost Rate Limits
  slug: dilohost-es-rate-limits
scopes:
- name: Dilohost Scopes
  scope_count: 1
  slug: dilohost-es-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 41.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dilohost Authentication
  slug: dilohost-es-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Dilohost Domain Security
  slug: dilohost-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dilohost-es
tags:
- Company
- Hosting
- Web Hosting
- MCP
- AI Agents
- Database
- Domains
- Email
- European Union
website: https://dilohost.es/
---
