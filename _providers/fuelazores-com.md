---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FuelAzores Agentic Access
  operation_count: 3
  slug: fuelazores-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://www.fuelazores.com
  baseurl_source: declared
  description: The Articles API from FuelAzores — 1 operation(s) for articles.
  name: FuelAzores Articles API
  slug: fuelazores-com-articles-api
- baseURL: https://www.fuelazores.com
  baseurl_source: declared
  description: The History API from FuelAzores — 1 operation(s) for history.
  name: FuelAzores History API
  slug: fuelazores-com-history-api
- baseURL: https://www.fuelazores.com
  baseurl_source: declared
  description: The Prices API from FuelAzores — 1 operation(s) for prices.
  name: FuelAzores Prices API
  slug: fuelazores-com-prices-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/fuelazores-com/capabilities/fuelazores-com-capability-edges.yml
  title: FuelAzores Business Capability Map
  type: CapabilityMap
  url: capabilities/fuelazores-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fuelazores-com/agentic-access/fuelazores-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fuelazores-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fuelazores-com/rules/fuelazores-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fuelazores-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/fuelazores-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fuelazores-com/errors/fuelazores-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fuelazores-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fuelazores-com/conformance/fuelazores-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fuelazores-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fuelazores-com/llms/fuelazores-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fuelazores-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fuelazores-com/mcp/fuelazores-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fuelazores-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fuelazores-com/well-known/fuelazores-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fuelazores-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fuelazores-com/hosts/fuelazores-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fuelazores-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fuelazores-com/vendors/fuelazores-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fuelazores-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fuelazores.com/pt/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://www.fuelazores.com/developers
- group: auth
  href: https://artifacts.apis.io/fuelazores-com/security/fuelazores-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuelazores-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fuelazores.com/
created: '2026-11-08'
description: FuelAzores provides up‑to‑date fuel price information for the Azores archipelago, publishing daily maximum official gasoline and diesel prices per litre, along with historical data, sources and licensing. The service offers JSON, CSV and markdown endpoints for developers and integrates open data from regional authorities, supporting transparent access to energy cost data for consumers, researchers and applications.
image: https://www.fuelazores.com/brand/azores/social-preview.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.fuelazores.com.
  name: FuelAzores MCP Server
  slug: fuelazores-com-mcp-yml
modified: '2026-11-08'
name: FuelAzores
nav: Providers
network: true
overview: 'FuelAzores publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Articles API, History API, and Prices API. Tagged areas include Energy, Fuel, Prices, and Portugal.


  The FuelAzores catalog on APIs.io includes 1 Spectral governance ruleset.


  FuelAzores'' developer surface includes API reference and 14 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: FuelAzores API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: fuelazores-com-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 13.2
      score: 8.9
      weight: 0.15
    base: 30.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 13.3
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fuelazores-com/fuelazores-com-2026-12-08T210945.png
security:
- kind: domain-security
  name: FuelAzores Domain Security
  slug: fuelazores-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: get-fuel-prices
  slug: fuelazores-com-get_fuel_prices
  url: https://artifacts.apis.io/fuelazores-com/skills/fuelazores-com-get_fuel_prices.md
slug: fuelazores-com
tags:
- Energy
- Fuel
- Prices
- Portugal
website: https://fuelazores.com/
---
