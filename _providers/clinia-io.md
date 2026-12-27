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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Clinia Agentic Access
  operation_count: 3
  slug: clinia-io-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Public Streamable HTTP MCP server with no authentication that exposes the same benchmark, staffing and integration tools as the Clinia Tools API, all read-only.
  name: Clinia Tools MCP Server
  slug: clinia-tools-mcp
- description: OAuth-protected remote MCP server (beta) that lets Claude, ChatGPT, Cursor or VS Code read and, with explicit permission, change a clinic's conversations, CRM, AI agents, flows and settings within the
  name: Clinia MCP (Aplicativos de IA)
  slug: clinia-mcp
- baseURL: https://clinia.io
  baseurl_source: declared
  description: The Public API from Clinia, for public.
  name: Clinia Public API
  slug: clinia-io-public-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/clinia-io/agentic-access/clinia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clinia-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clinia-io/rate-limits/clinia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clinia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clinia-io/plans/clinia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clinia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clinia-io/rules/clinia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clinia-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/clinia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/clinia-io/changelog/clinia-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clinia-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/clinia-io/conventions/clinia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clinia-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clinia-io/authentication/clinia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clinia-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clinia-io/scopes/clinia-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clinia-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/clinia-io/lifecycle/clinia-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clinia-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clinia-io/errors/clinia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clinia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clinia-io/conformance/clinia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clinia-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clinia-io/llms/clinia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clinia-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clinia-io/mcp/clinia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clinia-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clinia-io/well-known/clinia-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clinia-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clinia-io/hosts/clinia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clinia-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clinia-io/integrations/clinia-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clinia-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clinia-io/vendors/clinia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clinia-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clinia-io/security/clinia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clinia.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clinia.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clinia.io/guias/guia-rapido
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.clinia.io/changelog/
- group: company
  title: ''
  type: Blog
  url: https://clinia.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://clinia.io/planos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clinia.io/politica-de-privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clinia.io/termos-de-uso
- group: operate
  title: ''
  type: Support
  url: https://clinia.io/perguntas-frequentes
- group: build
  title: ''
  type: Integrations
  url: https://clinia.io/integracoes
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://clinia.io/seguranca-e-lgpd
created: '2026-12-24'
description: 'Clinia is a Brazilian customer-service platform for clinics and hospitals that runs AI agents on the official WhatsApp Business API, with a shared inbox for WhatsApp, Instagram, Facebook and Web Chat, a CRM, automation flows and integrations with healthcare ERPs and scheduling systems. Clinia Tools is its free, unauthenticated public API and MCP server for clinic-service benchmarks, front-desk staffing estimates and ERP integration simulation; account data is reachable from AI apps through an OAuth-protected MCP server. Legal entity: CLINIA PLATAFORMA DE MARKETING DIGITAL PARA ÁREA DA SAÚDE LTDA.'
image: https://clinia.io/seo/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at clinia.io over streamable HTTP; 3 tools listed.
  name: Clinia MCP Server
  slug: clinia-tools
modified: '2026-12-24'
name: Clinia
nav: Providers
network: true
overview: 'Clinia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Public API, and 2 more. Tagged areas include Company, Healthcare, WhatsApp, Artificial Intelligence, and MCP.


  The Clinia catalog on APIs.io includes 1 Spectral governance ruleset.


  Clinia''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: Clinia Plans Pricing
  plan_count: 3
  slug: clinia-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Clinia Rate Limits
  slug: clinia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Clinia API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: clinia-io-rules
scopes:
- name: Clinia Scopes
  scope_count: 2
  slug: clinia-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    base: 46.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.11
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 54.8
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Clinia Authentication
  slug: clinia-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clinia Domain Security
  slug: clinia-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: assess-clinic-whatsapp-service
  slug: clinia-io-assess-clinic-whatsapp-service
  url: https://artifacts.apis.io/clinia-io/skills/clinia-io-assess-clinic-whatsapp-service.md
- name: simulate-erp-scheduling
  slug: clinia-io-simulate-erp-scheduling
  url: https://artifacts.apis.io/clinia-io/skills/clinia-io-simulate-erp-scheduling.md
slug: clinia-io
tags:
- Company
- Healthcare
- WhatsApp
- Artificial Intelligence
- MCP
- Clinics
- CRM
- Brazil
website: https://clinia.io/
---
