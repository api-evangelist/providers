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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Elek (LIMIT SRL) Agentic Access
  operation_count: 19
  slug: elek-ro-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: Romanian electricity data (monthly county stats, charging locations) via public REST API.
  name: Elek API
  slug: elek-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Companies API from Elek (LIMIT SRL), for companies.
  name: Elek (LIMIT SRL) Companies API
  slug: elek-ro-companies-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Comparison API from Elek (LIMIT SRL), for comparison.
  name: Elek (LIMIT SRL) Comparison API
  slug: elek-ro-comparison-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The County Pages API from Elek (LIMIT SRL), for county pages.
  name: Elek (LIMIT SRL) County Pages API
  slug: elek-ro-county-pages-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Coverage API from Elek (LIMIT SRL), for coverage.
  name: Elek (LIMIT SRL) Coverage API
  slug: elek-ro-coverage-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Ev Rates API from Elek (LIMIT SRL), for ev rates.
  name: Elek (LIMIT SRL) Ev Rates API
  slug: elek-ro-ev-rates-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Guides API from Elek (LIMIT SRL), for guides.
  name: Elek (LIMIT SRL) Guides API
  slug: elek-ro-guides-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Locations API from Elek (LIMIT SRL), for locations.
  name: Elek (LIMIT SRL) Locations API
  slug: elek-ro-locations-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Prosumers API from Elek (LIMIT SRL), for prosumers.
  name: Elek (LIMIT SRL) Prosumers API
  slug: elek-ro-prosumers-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Prosumers.json API from Elek (LIMIT SRL), for prosumers.json.
  name: Elek (LIMIT SRL) Prosumers.json API
  slug: elek-ro-prosumers-json-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Recommendations API from Elek (LIMIT SRL), for recommendations.
  name: Elek (LIMIT SRL) Recommendations API
  slug: elek-ro-recommendations-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Services API from Elek (LIMIT SRL), for services.
  name: Elek (LIMIT SRL) Services API
  slug: elek-ro-services-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Stations API from Elek (LIMIT SRL), for stations.
  name: Elek (LIMIT SRL) Stations API
  slug: elek-ro-stations-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Stations.geojson API from Elek (LIMIT SRL), for stations.geojson.
  name: Elek (LIMIT SRL) Stations.geojson API
  slug: elek-ro-stations-geojson-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Suppliers API from Elek (LIMIT SRL), for suppliers.
  name: Elek (LIMIT SRL) Suppliers API
  slug: elek-ro-suppliers-api
- baseURL: https://www.elek.ro
  baseurl_source: declared
  description: The Tariffs API from Elek (LIMIT SRL), for tariffs.
  name: Elek (LIMIT SRL) Tariffs API
  slug: elek-ro-tariffs-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/elek-ro/agentic-access/elek-ro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elek-ro-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/elek-ro/rules/elek-ro-rules.yml
  title: ''
  type: Spectral
  url: rules/elek-ro-rules.yml
- group: design
  href: https://artifacts.apis.io/elek-ro/errors/elek-ro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elek-ro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elek-ro/conformance/elek-ro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elek-ro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elek-ro/llms/elek-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elek-ro-llms.txt
- group: agent
  href: https://artifacts.apis.io/elek-ro/mcp/elek-ro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/elek-ro-mcp.yml
- group: other
  href: https://artifacts.apis.io/elek-ro/hosts/elek-ro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/elek-ro-hosts.yml
- group: other
  href: https://artifacts.apis.io/elek-ro/vendors/elek-ro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/elek-ro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elek-ro/security/elek-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elek-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elek.ro/
- group: docs
  title: ''
  type: Documentation
  url: https://www.elek.ro/dezvoltatori/
created: '2026-12-20'
description: Elek (LIMIT SRL) operates in Romania offering free, read‑only access to monthly electricity consumption statistics by county, as well as data on electric vehicle charging station locations. The API provides JSON endpoints without authentication, enabling developers, researchers, and civic tech projects to retrieve detailed energy usage and charging infrastructure information across Romanian regions. This service is maintained by LIMIT SRL and is intended for open‑data use cases, supporting transparency and analysis of the national electricity market.
image: https://www.elek.ro/assets/casa.webp
layout: provider
mcp_servers:
- description: Remote MCP server at www.elek.ro.
  name: Elek (LIMIT SRL) MCP Server
  slug: elek-ro-mcp-yml
modified: '2026-12-20'
name: Elek (LIMIT SRL)
nav: Providers
network: true
overview: 'Elek (LIMIT SRL) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Companies API, Comparison API, County Pages API, and 13 more. Tagged areas include Company, Energy, Open Data, Romania, and Electricity.


  The Elek (LIMIT SRL) catalog on APIs.io includes 1 Spectral governance ruleset.


  Elek (LIMIT SRL)''s developer surface includes documentation and 10 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Elek (LIMIT SRL) API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: elek-ro-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.2
      score: 5.8
      weight: 0.15
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Elek (LIMIT SRL) Domain Security
  slug: elek-ro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elek-ro
tags:
- Company
- Energy
- Open Data
- Romania
- Electricity
- EV Charging
website: https://www.elek.ro/
---
