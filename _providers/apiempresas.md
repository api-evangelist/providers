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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: APIEmpresas Agentic Access
  operation_count: 33
  slug: apiempresas-agentic-access
  summary_line: 33 operations · 8 acting
api_count: 1
apis:
- baseURL: https://apiempresas.es/api/v1
  baseurl_source: declared
  description: 'REST API for Spanish company data from the BORME and public procurement sources: CIF lookup, name search, KYB verification, BORME history, risk profile, public contracts, subsidies, tenders, sanctions'
  name: APIEmpresas API
  slug: apiempresas-api
- description: Official remote MCP server (streamable HTTP) exposing Spanish company data tools; anonymous access returns four read-only tools with a daily limit, an API key unlocks the full tool set. Also shipped a
  name: APIEmpresas MCP Server
  slug: apiempresas-mcp
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/apiempresas/capabilities/apiempresas-capability-edges.yml
  title: APIEmpresas Business Capability Map
  type: CapabilityMap
  url: capabilities/apiempresas-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apiempresas/agentic-access/apiempresas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apiempresas-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apiempresas/rate-limits/apiempresas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apiempresas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apiempresas/plans/apiempresas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apiempresas-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apiempresas/rules/apiempresas-rules.yml
  title: ''
  type: Spectral
  url: rules/apiempresas-rules.yml
- group: design
  href: https://artifacts.apis.io/apiempresas/vocabulary/apiempresas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apiempresas-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/apiempresas/sandbox/apiempresas-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apiempresas-sandbox.yml
- group: design
  href: https://artifacts.apis.io/apiempresas/errors/apiempresas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apiempresas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apiempresas/conformance/apiempresas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apiempresas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apiempresas/llms/apiempresas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiempresas-llms.txt
- group: agent
  href: https://artifacts.apis.io/apiempresas/mcp/apiempresas-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apiempresas-mcp.yml
- group: auth
  href: https://artifacts.apis.io/apiempresas/authentication/apiempresas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apiempresas-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://apiempresas.es/
- group: agent
  href: https://artifacts.apis.io/apiempresas/well-known/apiempresas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiempresas-well-known.yml
- group: build
  href: https://artifacts.apis.io/apiempresas/integrations/apiempresas-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apiempresas-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apiempresas/hosts/apiempresas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiempresas-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiempresas/vendors/apiempresas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiempresas-vendors.yml
- group: build
  href: https://artifacts.apis.io/apiempresas/packages/apiempresas-packages.yml
  title: ''
  type: SDKs
  url: packages/apiempresas-packages.yml
- group: build
  href: https://artifacts.apis.io/apiempresas/packages/apiempresas-packages.yml
  title: ''
  type: Packages
  url: packages/apiempresas-packages.yml
- group: auth
  href: https://artifacts.apis.io/apiempresas/security/apiempresas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiempresas-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://apiempresas.es/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://apiempresas.es/api/referencia
- group: commercial
  title: ''
  type: Pricing
  url: https://apiempresas.es/precios
- group: start
  title: ''
  type: SignUp
  url: https://apiempresas.es/register?intent=api&plan=free
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/54989633/2sBYHVxKxb
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abasmartinc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apiempresas.es/confianza
created: '2026-10-30'
description: 'APIEmpresas (apiempresas.es, also offered in English as Spain Company API) is a Spanish REST API that turns publications of the Boletín Oficial del Registro Mercantil (BORME) and the Plataforma de Contratación del Sector Público into JSON: company lookup by CIF, search by name, KYB verification, directors, BORME acts history, public contracts, subsidies, open tenders, EU/UN/OFAC sanctions screening, risk profiles, change feeds, watchlists and webhooks. Authentication is an X-API-KEY header; a free sandbox, official SDKs for Node.js, Python and PHP, and an official MCP server (remote and npx) are published.'
layout: provider
mcp_servers:
- description: Remote MCP server at apiempresas.es over streamable HTTP requiring an API key.
  name: APIEmpresas MCP Server
  slug: apiempresas
modified: '2026-12-06'
name: APIEmpresas
nav: Providers
network: true
overview: 'APIEmpresas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Company Data, Risk Assessment, Spanish, and KYB.


  The APIEmpresas catalog on APIs.io includes 1 Spectral governance ruleset.


  APIEmpresas'' developer surface includes sandbox, authentication, documentation, API reference, pricing, signup flow, and 21 more developer resources.'
plans:
- name: APIEmpresas Plans Pricing
  plan_count: 4
  slug: apiempresas-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: APIEmpresas Rate Limits
  slug: apiempresas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: APIEmpresas API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 8
  slug: apiempresas-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 20.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 54.8
    developer_ergonomics: 46.5
    discoverability: 71.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: APIEmpresas Authentication
  slug: apiempresas-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: APIEmpresas Domain Security
  slug: apiempresas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apiempresas
tags:
- Company
- Company Data
- Risk Assessment
- Spanish
- KYB
- Business Registry
- Sanctions Screening
- Public Procurement
- MCP
website: https://apiempresas.es/
---
