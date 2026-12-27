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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FIPE API Agentic Access
  operation_count: 11
  slug: api-br-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://fipe.api.br/api/v2
  baseurl_source: declared
  description: The Busca por código Fipe API from FIPE API, for busca por código fipe.
  name: FIPE API Busca por código Fipe API
  slug: api-br-busca-por-codigo-fipe-api
- baseURL: https://fipe.api.br/api/v2
  baseurl_source: declared
  description: The Busca por placa (Alpha) API from FIPE API, for busca por placa (alpha).
  name: FIPE API Busca por placa (Alpha) API
  slug: api-br-busca-por-placa-alpha-api
- baseURL: https://fipe.api.br/api/v2
  baseurl_source: declared
  description: The Fipe API from FIPE API, for fipe.
  name: FIPE API Fipe API
  slug: api-br-fipe-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/api-br/agentic-access/api-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/api-br-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/api-br/rate-limits/api-br-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-br-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-br/plans/api-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-br-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/api-br/rules/api-br-rules.yml
  title: ''
  type: Spectral
  url: rules/api-br-rules.yml
- group: design
  href: https://artifacts.apis.io/api-br/vocabulary/api-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/api-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/api-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/api-br/data-model/api-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/api-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/api-br/conventions/api-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-br-conventions.yml
- group: auth
  href: https://artifacts.apis.io/api-br/authentication/api-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-br-authentication.yml
- group: operate
  href: https://artifacts.apis.io/api-br/lifecycle/api-br-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/api-br-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/api-br/lifecycle/api-br-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/api-br-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/api-br/errors/api-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-br/conformance/api-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-br-conformance.yml
- group: other
  href: https://artifacts.apis.io/api-br/overlays/api-br-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/api-br-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/api-br/llms/api-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-br-llms.txt
- group: build
  href: https://artifacts.apis.io/api-br/mcp/api-br-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/api-br-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/api-br/mcp/api-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/api-br-mcp.yml
- group: agent
  href: https://artifacts.apis.io/api-br/well-known/api-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/api-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/api-br/hosts/api-br-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/api-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-br/vendors/api-br-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/api-br-vendors.yml
- group: build
  href: https://artifacts.apis.io/api-br/packages/api-br-packages.yml
  title: ''
  type: SDKs
  url: packages/api-br-packages.yml
- group: build
  href: https://artifacts.apis.io/api-br/packages/api-br-packages.yml
  title: ''
  type: Packages
  url: packages/api-br-packages.yml
- group: start
  title: ''
  type: Login
  url: https://fipe.api.br/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parallelum
- group: auth
  href: https://artifacts.apis.io/api-br/security/api-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fipe.api.br/
- group: docs
  title: ''
  type: Documentation
  url: https://fipe.api.br/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://fipe.api.br/docs/api
- group: company
  title: ''
  type: Blog
  url: https://fipe.api.br/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fipe.api.br/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://fipe.api.br/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fipe.api.br/termos-de-uso
- group: agent
  title: ''
  type: LlmsTxt
  url: https://fipe.api.br/llms.txt
created: '2026-12-24'
description: FIPE API (fipe.api.br) is an independent Brazilian service that delivers the official FIPE vehicle reference table — the monthly list of average prices for cars, motorcycles and trucks published by Fundação Instituto de Pesquisas Econômicas — as JSON over a public REST API, with a monthly-synced historical series, CSV export and a remote MCP server for AI assistants. Online since 2015, it offers a free tier plus a paid Pro plan, and is not affiliated with FIPE itself.
image: https://fipe.api.br/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fipe.api.br over HTTP requiring OAuth.
  name: FIPE API MCP Server
  slug: fipe
modified: '2026-12-25'
name: FIPE API
nav: Providers
network: true
overview: 'FIPE API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Busca por código Fipe API, Busca por placa (Alpha) API, and Fipe API. Tagged areas include Fipe, Vehicle Pricing, Automotive, Brazil, and REST API.


  The FIPE API catalog on APIs.io includes 1 Spectral governance ruleset.


  FIPE API''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: FIPE API Plans Pricing
  plan_count: 2
  slug: api-br-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: FIPE API Rate Limits Plates
  slug: api-br-rate-limits-plates
- limit_count: 3
  name: FIPE API Rate Limits
  slug: api-br-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: FIPE API API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: api-br-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 13.3
      score: 15.0
      weight: 0.15
    base: 48.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.72
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 51.3
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: FIPE API Authentication
  slug: api-br-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FIPE API Domain Security
  slug: api-br-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 4
skills:
- name: look-up-a-vehicle-by-brazilian-licence-plate-alpha
  slug: api-br-plate-lookup
  url: https://artifacts.apis.io/api-br/skills/api-br-plate-lookup.md
- name: price-a-vehicle-by-brand-model-and-year
  slug: api-br-price-by-brand-model-year
  url: https://artifacts.apis.io/api-br/skills/api-br-price-by-brand-model-year.md
- name: price-a-vehicle-by-fipe-code
  slug: api-br-price-by-fipe-code
  url: https://artifacts.apis.io/api-br/skills/api-br-price-by-fipe-code.md
- name: pull-the-fipe-price-history-for-a-vehicle
  slug: api-br-price-history
  url: https://artifacts.apis.io/api-br/skills/api-br-price-history.md
slug: api-br
tags:
- Fipe
- Vehicle Pricing
- Automotive
- Brazil
- REST API
- MCP
- Public Data
- Reference Data
website: https://fipe.api.br/
---
