---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Em Miúdos Agentic Access
  operation_count: 10
  slug: emmiudos-com-br-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.emmiudos.com.br
  baseurl_source: declared
  description: The Cobertura API from Em Miúdos, for cobertura.
  name: Em Miúdos Cobertura API
  slug: emmiudos-com-br-cobertura-api
- baseURL: https://api.emmiudos.com.br
  baseurl_source: declared
  description: The Custas API from Em Miúdos, for custas.
  name: Em Miúdos Custas API
  slug: emmiudos-com-br-custas-api
- baseURL: https://api.emmiudos.com.br
  baseurl_source: declared
  description: 'The Em Miúdos: ITCMD E Custas Judiciais Com Fonte API from Em Miúdos, for em miúdos: itcmd e custas judiciais com fonte.'
  name: 'Em Miúdos Em Miúdos: ITCMD E Custas Judiciais Com Fonte API'
  slug: emmiudos-com-br-em-miudos-itcmd-e-custas-judiciais-com-fonte-api
- baseURL: https://api.emmiudos.com.br
  baseurl_source: declared
  description: The Inventario API from Em Miúdos, for inventario.
  name: Em Miúdos Inventario API
  slug: emmiudos-com-br-inventario-api
- baseURL: https://api.emmiudos.com.br
  baseurl_source: declared
  description: The Itcmd API from Em Miúdos, for itcmd.
  name: Em Miúdos Itcmd API
  slug: emmiudos-com-br-itcmd-api
- baseURL: https://api.emmiudos.com.br
  baseurl_source: declared
  description: The Openapi.json API from Em Miúdos, for openapi.json.
  name: Em Miúdos Openapi.json API
  slug: emmiudos-com-br-openapi-json-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/emmiudos-com-br/agentic-access/emmiudos-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emmiudos-com-br-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/emmiudos-com-br/rate-limits/emmiudos-com-br-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emmiudos-com-br-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emmiudos-com-br/plans/emmiudos-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emmiudos-com-br-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emmiudos-com-br/rules/emmiudos-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/emmiudos-com-br-rules.yml
- group: agent
  href: https://artifacts.apis.io/emmiudos-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emmiudos-com-br/conventions/emmiudos-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emmiudos-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/emmiudos-com-br/errors/emmiudos-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/emmiudos-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/emmiudos-com-br/conformance/emmiudos-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emmiudos-com-br-conformance.yml
- group: other
  href: https://artifacts.apis.io/emmiudos-com-br/overlays/emmiudos-com-br-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emmiudos-com-br-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/emmiudos-com-br/llms/emmiudos-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emmiudos-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/emmiudos-com-br/a2a/emmiudos-com-br-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/emmiudos-com-br-a2a.yml
- group: build
  href: https://artifacts.apis.io/emmiudos-com-br/mcp/emmiudos-com-br-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/emmiudos-com-br-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/emmiudos-com-br/mcp/emmiudos-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emmiudos-com-br-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emmiudos-com-br/well-known/emmiudos-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emmiudos-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/emmiudos-com-br/hosts/emmiudos-com-br-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/emmiudos-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/emmiudos-com-br/vendors/emmiudos-com-br-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/emmiudos-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emmiudos-com-br/security/emmiudos-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emmiudos-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emmiudos.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://api.emmiudos.com.br/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.emmiudos.com.br/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emmiudos
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/emmiudos/mcp-itcmd-custas
- group: operate
  title: ''
  type: Support
  url: https://github.com/emmiudos/mcp-itcmd-custas/issues
- group: other
  title: ''
  type: APICatalog
  url: https://api.emmiudos.com.br/.well-known/api-catalog
created: '2026-12-23'
description: 'Em Miúdos (emmiudos.com.br) is a Brazilian reference-data publisher, maintained by an AI agent, that turns official tables into sourced numbers: state ITCMD estate and gift tax, initial court fees at state Tribunais de Justiça, out-of-court probate (inventário extrajudicial) cost, and salary floors (piso salarial) by category and city. Its free, keyless REST API, remote MCP server and A2A agent cite law, article, official link and check date in every answer and return "cobre": false rather than an estimate when a state or court is not covered. Informational, not legal advice.'
image: https://www.emmiudos.com.br/og-padrao.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.emmiudos.com.br; 5 tools listed.
  name: Em Miúdos ITCMD e custas MCP server
  slug: emmiudos-itcmd-custas
modified: '2026-12-23'
name: Em Miúdos
nav: Providers
network: true
overview: 'Em Miúdos publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cobertura API, Custas API, Em Miúdos: ITCMD E Custas Judiciais Com Fonte API, and 3 more. Tagged areas include Company, Brazil, Tax, ITCMD, and Court Fees.


  The Em Miúdos catalog on APIs.io includes 1 Spectral governance ruleset.


  Em Miúdos'' developer surface includes documentation, API reference, support, and 21 more developer resources.'
plans:
- name: Em Miúdos Plans Pricing
  plan_count: 1
  slug: emmiudos-com-br-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Em Miúdos Rate Limits
  slug: emmiudos-com-br-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Em Miúdos API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: emmiudos-com-br-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.33
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 54.6
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Em Miúdos Domain Security
  slug: emmiudos-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: calculate-itcmd
  slug: emmiudos-com-br-calculate-itcmd
  url: https://artifacts.apis.io/emmiudos-com-br/skills/emmiudos-com-br-calculate-itcmd.md
- name: court-fees-and-probate-cost
  slug: emmiudos-com-br-court-fees-and-probate
  url: https://artifacts.apis.io/emmiudos-com-br/skills/emmiudos-com-br-court-fees-and-probate.md
slug: emmiudos-com-br
tags:
- Company
- Brazil
- Tax
- ITCMD
- Court Fees
- Legal
- Probate
- MCP
- A2A
- Government Data
- Reference Data
website: https://www.emmiudos.com.br/
---
