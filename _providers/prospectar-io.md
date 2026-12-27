---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Prospectar Agentic Access
  operation_count: 2
  slug: prospectar-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP exposing the list_catalog_items and list_crm_stages read-only tools; tools/list is anonymous, tool calls require OAuth (PKCE or device code) or a prospectar_ bea
  name: Prospectar MCP Server
  slug: prospectar-mcp
- baseURL: https://api.prospectar.io/v1
  baseurl_source: declared
  description: O que a Empresa vende.
  name: Prospectar Catálogo API
  slug: prospectar-io-catalogo-api
- baseURL: https://api.prospectar.io/v1
  baseurl_source: declared
  description: As etapas por onde passam os contatos da Empresa.
  name: Prospectar Funil API
  slug: prospectar-io-funil-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/prospectar-io/agentic-access/prospectar-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prospectar-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/prospectar-io/rate-limits/prospectar-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prospectar-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prospectar-io/plans/prospectar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prospectar-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/rules/prospectar-io-rules.yml
  title: ''
  type: Spectral
  url: rules/prospectar-io-rules.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/json-ld/prospectar-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prospectar-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/prospectar-io/vocabulary/prospectar-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prospectar-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prospectar-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/data-model/prospectar-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prospectar-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/conventions/prospectar-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prospectar-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/prospectar-io/scopes/prospectar-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prospectar-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/lifecycle/prospectar-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prospectar-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/errors/prospectar-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/prospectar-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/errors/prospectar-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prospectar-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prospectar-io/conformance/prospectar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prospectar-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prospectar-io/llms/prospectar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prospectar-io-llms.txt
- group: build
  href: https://artifacts.apis.io/prospectar-io/mcp/prospectar-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/prospectar-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/prospectar-io/mcp/prospectar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prospectar-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prospectar-io/well-known/prospectar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prospectar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/prospectar-io/hosts/prospectar-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prospectar-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/prospectar-io/integrations/prospectar-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prospectar-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prospectar-io/vendors/prospectar-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prospectar-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prospectar-io/authentication/prospectar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prospectar-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prospectar-io/security/prospectar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prospectar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prospectar.io/
- group: docs
  title: ''
  type: Documentation
  url: https://prospectar.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://prospectar.io/api
- group: commercial
  title: ''
  type: Pricing
  url: https://prospectar.io/precos
- group: operate
  title: ''
  type: FAQ
  url: https://prospectar.io/faq
- group: operate
  title: ''
  type: Support
  url: https://help.featury.app/openwings/prospectar
- group: start
  title: ''
  type: Login
  url: https://app.prospectar.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prospectar.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prospectar.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/prospectar_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prospectar-io
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/prospectar.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prospectar.io/privacy
created: '2026-12-25'
description: 'Prospectar is a Brazilian (Curitiba, PR) WhatsApp sales-automation platform: an AI agent sends the first WhatsApp message to prospects found on Google Maps or the Receita Federal CNPJ base, answers inbound leads on WhatsApp and Instagram, qualifies them and books meetings into a shared sales funnel and calendar. It publishes a small read-only REST API and a remote MCP server (Streamable HTTP, OAuth with PKCE or a prospectar_ bearer key) that let an AI assistant read a company''s Catalog of plans, services and prices and the names of its Funnel stages.'
image: https://prospectar.io/apple-touch-icon.png
jsonld:
- class_count: 1
  name: Prospectar Io Context
  property_count: 1
  slug: prospectar-io-context
layout: provider
mcp_servers:
- description: Remote, read-only MCP server that lets an AI assistant read a Prospectar company's Catalog (plans, services, products and prices) and its sales Funnel stage names. Documented at https://prospectar.io/
  name: Prospectar MCP server
  slug: prospectar-mcp-server
modified: '2026-12-25'
name: Prospectar
nav: Providers
network: true
overview: 'Prospectar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Catálogo API, Funil API, and 1 more. Tagged areas include Company, WhatsApp, Sales Automation, CRM, and Artificial Intelligence.


  The Prospectar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prospectar''s developer surface includes authentication, documentation, getting-started guide, pricing, FAQ, support, and 30 more developer resources.'
plans:
- name: Prospectar Plans Pricing
  plan_count: 2
  slug: prospectar-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Prospectar Rate Limits
  slug: prospectar-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Prospectar API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: prospectar-io-rules
scopes:
- name: Prospectar Scopes
  scope_count: 2
  slug: prospectar-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.16
      facet: regulatory
      mean: 15.1
      score: 29.5
      weight: 0.15
    base: 48.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.76
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Prospectar Authentication
  slug: prospectar-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prospectar Domain Security
  slug: prospectar-io-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: read-catalog-and-funnel
  slug: prospectar-io-read-catalog-and-funnel
  url: https://artifacts.apis.io/prospectar-io/skills/prospectar-io-read-catalog-and-funnel.md
slug: prospectar-io
tags:
- Company
- WhatsApp
- Sales Automation
- CRM
- Artificial Intelligence
- MCP
- Lead Generation
- Brazil
website: https://prospectar.io/
---
