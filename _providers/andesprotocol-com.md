---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 6
  name: Andes Protocol - Chilean issuers (CMF) Agentic Access
  operation_count: 42
  slug: andesprotocol-com-agentic-access
  summary_line: 42 operations · 23 acting · 6 human-in-the-loop
api_count: 2
apis:
- description: 'Remote MCP server (Streamable HTTP) with read-only tools over the CMF registry of Chilean securities issuers: issuer lookup by name or RUT, entity profile (board, executives, largest shareholders and '
  name: Andes Protocol - Chilean issuers (CMF) MCP Server
  slug: andes-protocol-cmf-mcp-server
- description: 'Remote MCP server (Streamable HTTP) over ChileCompra / Mercado Publico procurement data: search tenders and Compras Agiles, read tender detail, assess fit for a company, buyer and supplier history, ma'
  name: Andes Protocol Procurement MCP Server
  slug: andes-protocol-procurement-mcp-server
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Agents API from Andes Protocol - Chilean issuers (CMF), for agents.
  name: Andes Protocol - Chilean issuers (CMF) Agents API
  slug: andesprotocol-com-agents-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Health API from Andes Protocol - Chilean issuers (CMF), for health.
  name: Andes Protocol - Chilean issuers (CMF) Health API
  slug: andesprotocol-com-health-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Mandates API from Andes Protocol - Chilean issuers (CMF), for mandates.
  name: Andes Protocol - Chilean issuers (CMF) Mandates API
  slug: andesprotocol-com-mandates-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Oauth API from Andes Protocol - Chilean issuers (CMF), for oauth.
  name: Andes Protocol - Chilean issuers (CMF) OAuth API
  slug: andesprotocol-com-oauth-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Organizations API from Andes Protocol - Chilean issuers (CMF), for organizations.
  name: Andes Protocol - Chilean issuers (CMF) Organizations API
  slug: andesprotocol-com-organizations-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Receipts API from Andes Protocol - Chilean issuers (CMF), for receipts.
  name: Andes Protocol - Chilean issuers (CMF) Receipts API
  slug: andesprotocol-com-receipts-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Review API from Andes Protocol - Chilean issuers (CMF), for review.
  name: Andes Protocol - Chilean issuers (CMF) Review API
  slug: andesprotocol-com-review-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The Verify API from Andes Protocol - Chilean issuers (CMF), for verify.
  name: Andes Protocol - Chilean issuers (CMF) Verify API
  slug: andesprotocol-com-verify-api
- baseURL: https://pass.andesprotocol.com
  baseurl_source: declared
  description: The .well Known API from Andes Protocol - Chilean issuers (CMF), for .well known.
  name: Andes Protocol - Chilean issuers (CMF) .well Known API
  slug: andesprotocol-com-well-known-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/andesprotocol-com/agentic-access/andesprotocol-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/andesprotocol-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/andesprotocol-com/rate-limits/andesprotocol-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/andesprotocol-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/andesprotocol-com/plans/andesprotocol-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/andesprotocol-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/rules/andesprotocol-com-rules.yml
  title: ''
  type: Spectral
  url: rules/andesprotocol-com-rules.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/json-ld/andesprotocol-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/andesprotocol-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/vocabulary/andesprotocol-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/andesprotocol-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/andesprotocol-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/data-model/andesprotocol-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/andesprotocol-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/conventions/andesprotocol-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/andesprotocol-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/andesprotocol-com/authentication/andesprotocol-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/andesprotocol-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/andesprotocol-com/scopes/andesprotocol-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/andesprotocol-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/lifecycle/andesprotocol-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/andesprotocol-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/errors/andesprotocol-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/andesprotocol-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/errors/andesprotocol-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/andesprotocol-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/andesprotocol-com/conformance/andesprotocol-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andesprotocol-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/andesprotocol-com/llms/andesprotocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andesprotocol-com-llms.txt
- group: build
  href: https://artifacts.apis.io/andesprotocol-com/mcp/andesprotocol-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/andesprotocol-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/andesprotocol-com/mcp/andesprotocol-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/andesprotocol-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/andesprotocol-com/well-known/andesprotocol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andesprotocol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/andesprotocol-com/hosts/andesprotocol-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/andesprotocol-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/andesprotocol-com/integrations/andesprotocol-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/andesprotocol-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/andesprotocol-com/vendors/andesprotocol-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/andesprotocol-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/andesprotocol-com/security/andesprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andesprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.andesprotocol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.andesprotocol.com/tools.md
- group: docs
  title: ''
  type: APIReference
  url: https://www.andesprotocol.com/tools.md
- group: operate
  title: ''
  type: Support
  url: https://www.andesprotocol.com/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.andesprotocol.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.andesprotocol.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.andesprotocol.com/terms.html
- group: other
  title: ''
  type: X
  url: https://x.com/andesprotocol
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.andesprotocol.com/privacy.html
created: '2026-12-24'
description: Andes Protocol - Chilean issuers (CMF) is the second hosted MCP server of Andes Protocol, a Santiago, Chile public-data toolkit for AI agents. Over Streamable HTTP at mcp.andesprotocol.com/cmf/mcp it answers who a company registered with Chile's financial regulator (Comision para el Mercado Financiero) is, who owns and runs it, its IFRS financials, material events, CMF sanctions, official indicators (UF, UTM, USD, EUR, IPC) and what it sells to the Chilean State, joined by the company's RUT to the Andes Protocol procurement server over ChileCompra / Mercado Publico data. Its tools are read-only and open to anonymous agents; AndesPass (pass.andesprotocol.com), the same operator's Know Your Agent credential and OAuth 2.1 authorization service, raises the limits for signed-in agents.
image: https://www.andesprotocol.com/og-image.jpg
jsonld:
- class_count: 2
  name: Andesprotocol Com Context
  property_count: 6
  slug: andesprotocol-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.andesprotocol.com over streamable HTTP; 8 tools listed.
  name: Andes Protocol - Chilean issuers (CMF)
  slug: andes-protocol-chilean-issuers
modified: '2026-12-24'
name: Andes Protocol - Chilean issuers (CMF)
nav: Providers
network: true
overview: 'Andes Protocol - Chilean issuers (CMF) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agents API, Health API, Mandates API, and 8 more. Tagged areas include Company, MCP, Financial Regulators, Chile, and Securities Issuers.


  The Andes Protocol - Chilean issuers (CMF) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Andes Protocol - Chilean issuers (CMF)''s developer surface includes authentication, documentation, API reference, support, pricing, and 27 more developer resources.'
plans:
- name: Andes Protocol - Chilean issuers (CMF) Plans Pricing
  plan_count: 3
  slug: andesprotocol-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Andes Protocol - Chilean issuers (CMF) Rate Limits
  slug: andesprotocol-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Andes Protocol - Chilean issuers (CMF) API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: andesprotocol-com-rules
scopes:
- name: Andes Protocol - Chilean issuers (CMF) Scopes
  scope_count: 4
  slug: andesprotocol-com-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 54.2
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Andes Protocol - Chilean issuers (CMF) Authentication
  slug: andesprotocol-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Andes Protocol - Chilean issuers (CMF) Domain Security
  slug: andesprotocol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: andes-companies
  slug: andesprotocol-com-andes-companies
  url: https://artifacts.apis.io/andesprotocol-com/skills/andesprotocol-com-andes-companies.md
- name: andes-procurement
  slug: andesprotocol-com-andes-procurement
  url: https://artifacts.apis.io/andesprotocol-com/skills/andesprotocol-com-andes-procurement.md
slug: andesprotocol-com
tags:
- Company
- MCP
- Financial Regulators
- Chile
- Securities Issuers
- Public Procurement
- Corporate Data
- AI Agents
- OAuth
website: https://www.andesprotocol.com/
---
