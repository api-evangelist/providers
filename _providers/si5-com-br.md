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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SI5 Global Agentic Access
  operation_count: 2
  slug: si5-com-br-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://global.si5.com.br/api
  baseurl_source: declared
  description: Look up products in the SI5 Global catalog by GS1 barcode (GTIN/EAN) or search them by name, returning brand, category, photo and Brazilian fiscal codes (NCM, CEST) for ERP, POS and e-commerce integra
  name: SI5 Products API
  slug: si5-com-br-products-api
- description: Remote Model Context Protocol server for the SI5 Global catalog, exposing barcode lookup, product search by name and NCM code lookup as tools for AI agents; listed in the official MCP registry as io.g
  name: SI5 Global MCP Server
  slug: si5-com-br-mcp
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/si5-com-br/rate-limits/si5-com-br-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/si5-com-br-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/si5-com-br/plans/si5-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/si5-com-br-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/si5-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/si5-com-br/mcp/si5-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/si5-com-br-mcp.yml
- group: agent
  href: https://artifacts.apis.io/si5-com-br/agentic-access/si5-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/si5-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/si5-com-br/rules/si5-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/si5-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/si5-com-br/json-ld/si5-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/si5-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/si5-com-br/vocabulary/si5-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/si5-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/si5-com-br/data-model/si5-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/si5-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/si5-com-br/errors/si5-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/si5-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/si5-com-br/conformance/si5-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/si5-com-br-conformance.yml
- group: auth
  href: https://artifacts.apis.io/si5-com-br/well-known/si5-com-br-global-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/si5-com-br-global-security.txt
- group: agent
  href: https://artifacts.apis.io/si5-com-br/well-known/si5-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/si5-com-br-well-known.yml
- group: build
  href: https://artifacts.apis.io/si5-com-br/integrations/si5-com-br-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/si5-com-br-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/si5-com-br/authentication/si5-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/si5-com-br-authentication.yml
- group: agent
  href: https://artifacts.apis.io/si5-com-br/llms/si5-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/si5-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/si5-com-br/hosts/si5-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/si5-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/si5-com-br/vendors/si5-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/si5-com-br-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.si5.com.br/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.si5.com.br/
- group: auth
  href: https://artifacts.apis.io/si5-com-br/security/si5-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/si5-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://si5.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://global.si5.com.br/documentacao
- group: commercial
  title: ''
  type: Pricing
  url: https://global.si5.com.br/precos/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://central.si5.com.br/politica-de-privacidade
- group: other
  title: ''
  type: APIsJSON
  url: https://global.si5.com.br/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://global.si5.com.br/.well-known/api-catalog
created: '2026-11-24'
description: SI5 provides a suite of cloud-based tools for Brazilian retailers, including the SI5 Central integration platform, SI5 Estoque inventory app, and SI5 Global product catalog API. It enables ERP systems to exchange fiscal XMLs, synchronize stock, and access product data such as NCM, CEST, and images via a public JSON API. The platform also offers audit features for tax compliance and integrates with Brazil’s SEFAZ system. SI5 aims to streamline commercial management for merchants across inventory, finance, and fiscal reporting.
image: https://si5.com.br/assets/si5-v5/og-si5.png
json_schemas:
- name: ProdutoDetalhe
  property_count: 23
  slug: si5-com-br-produto-detalhe
- name: Produto
  property_count: 13
  slug: si5-com-br-produto
jsonld:
- class_count: 2
  name: Si5 Com Br Context
  property_count: 15
  slug: si5-com-br-context
layout: provider
mcp_servers:
- description: Official remote MCP server for the SI5 Global product catalog (GS1 barcode lookup, product search by name, NCM code lookup). Published in the MCP registry as io.github.dhoneshost/si5-global.
  name: SI5 Global MCP server
  slug: si5-global-mcp-server
modified: '2026-12-19'
name: SI5 Global
nav: Providers
network: true
overview: 'SI5 Global publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including SI5 Products API, and 1 more. Tagged areas include Retail, ERP, Inventory, Tax Compliance, and Brazil.


  The SI5 Global catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SI5 Global''s developer surface includes authentication, documentation, pricing, and 24 more developer resources.'
plans:
- name: SI5 Global Plans Pricing
  plan_count: 6
  slug: si5-com-br-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: SI5 Global Rate Limits
  slug: si5-com-br-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: SI5 Global API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: si5-com-br-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 15.1
      score: 20.8
      weight: 0.15
    base: 52.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 36.5
    discoverability: 85.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SI5 Global Authentication
  slug: si5-com-br-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SI5 Global Domain Security
  slug: si5-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: si5-com-br
tags:
- Retail
- ERP
- Inventory
- Tax Compliance
- Brazil
website: https://si5.com.br/
---
