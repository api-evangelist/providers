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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CarteaMare Agentic Access
  operation_count: 12
  slug: carteamare-ro-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://carteamare.ro/api/v1
  baseurl_source: declared
  description: 'Free REST API with public data on firms in the Romanian Trade Register (ONRC), Ministry of Finance financial statements and ANAF tax data: company lookup by CUI, search, financials, VAT and e-Factura '
  name: CarteaMare API
  slug: carteamare-api
- description: Remote streamable-HTTP MCP server exposing the same Romanian company data to AI assistants (search, company profile, financials, VAT/e-Factura invoice check, new companies, CUI validation and watchlis
  name: CarteaMare MCP Server
  slug: carteamare-mcp
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/carteamare-ro/agentic-access/carteamare-ro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carteamare-ro-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/carteamare-ro/rate-limits/carteamare-ro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carteamare-ro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carteamare-ro/plans/carteamare-ro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carteamare-ro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carteamare-ro/rules/carteamare-ro-rules.yml
  title: ''
  type: Spectral
  url: rules/carteamare-ro-rules.yml
- group: design
  href: https://artifacts.apis.io/carteamare-ro/json-ld/carteamare-ro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carteamare-ro-context.jsonld
- group: design
  href: https://artifacts.apis.io/carteamare-ro/vocabulary/carteamare-ro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carteamare-ro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/carteamare-ro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/carteamare-ro/data-model/carteamare-ro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carteamare-ro-data-model.yml
- group: design
  href: https://artifacts.apis.io/carteamare-ro/conventions/carteamare-ro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carteamare-ro-conventions.yml
- group: design
  href: https://artifacts.apis.io/carteamare-ro/errors/carteamare-ro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carteamare-ro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carteamare-ro/conformance/carteamare-ro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carteamare-ro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/carteamare-ro/llms/carteamare-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carteamare-ro-llms.txt
- group: build
  href: https://artifacts.apis.io/carteamare-ro/mcp/carteamare-ro-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/carteamare-ro-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/carteamare-ro/mcp/carteamare-ro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/carteamare-ro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/carteamare-ro/well-known/carteamare-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carteamare-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/carteamare-ro/hosts/carteamare-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carteamare-ro-hosts.yml
- group: other
  href: https://artifacts.apis.io/carteamare-ro/vendors/carteamare-ro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carteamare-ro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/carteamare-ro/authentication/carteamare-ro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carteamare-ro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carteamare-ro/security/carteamare-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carteamare-ro-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://carteamare.ro/en/api/docs
- group: company
  title: ''
  type: Website
  url: https://carteamare.ro
- group: start
  title: ''
  type: DeveloperPortal
  url: https://carteamare.ro/en/api
- group: start
  title: ''
  type: SignUp
  url: https://carteamare.ro/en/api/key
- group: operate
  title: ''
  type: Support
  url: https://carteamare.ro/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carteamare.ro/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carteamare.ro/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://carteamare.ro/en/api
created: '2026-12-16'
description: CarteaMare is a Romanian company-information site and free public API covering every firm on the Romanian Trade Register (ONRC). The REST API and a remote MCP server return company identity by CUI, name search, annual financial statements from the Ministry of Finance (2008-2025), VAT, VAT-on-cash and e-Factura status and tax debts from ANAF, a risk score, newly registered companies, CUI check-digit validation, and a watchlist of company changes. Access is free with an emailed API key (X-API-Key), with a small keyless allowance for testing.
image: https://carteamare.ro/apple-touch-icon.png
json_schemas:
- name: Company
  property_count: 20
  slug: carteamare-ro-company
- name: Financials
  property_count: 19
  slug: carteamare-ro-financials
- name: ListItem
  property_count: 13
  slug: carteamare-ro-list-item
- name: Meta
  property_count: 4
  slug: carteamare-ro-meta
- name: Source
  property_count: 4
  slug: carteamare-ro-source
- name: WatchEvent
  property_count: 12
  slug: carteamare-ro-watch-event
jsonld:
- class_count: 9
  name: Carteamare Ro Context
  property_count: 64
  slug: carteamare-ro-context
layout: provider
mcp_servers:
- description: Remote MCP server at carteamare.ro over streamable HTTP requiring an API key; 10 tools listed.
  name: CarteaMare MCP Server
  slug: carteamare-mcp-server
modified: '2026-12-16'
name: CarteaMare
nav: Providers
network: true
overview: 'CarteaMare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Company Data, Romania, Business Registry, and Financial Statements.


  The CarteaMare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CarteaMare''s developer surface includes authentication, documentation, signup flow, support, pricing, and 22 more developer resources.'
plans:
- name: CarteaMare Plans Pricing
  plan_count: 3
  slug: carteamare-ro-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 7
  name: CarteaMare Rate Limits
  slug: carteamare-ro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: CarteaMare API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: carteamare-ro-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 84.0
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CarteaMare Authentication
  slug: carteamare-ro-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CarteaMare Domain Security
  slug: carteamare-ro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: carteamare-company-due-diligence
  slug: carteamare-ro-company-due-diligence
  url: https://artifacts.apis.io/carteamare-ro/skills/carteamare-ro-company-due-diligence.md
- name: carteamare-watchlist-monitoring
  slug: carteamare-ro-watchlist-monitoring
  url: https://artifacts.apis.io/carteamare-ro/skills/carteamare-ro-watchlist-monitoring.md
slug: carteamare-ro
tags:
- Company
- Company Data
- Romania
- Business Registry
- Financial Statements
- VAT
- Tax
- KYB
- MCP
website: https://carteamare.ro
---
