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
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Edifiable Agentic Access
  operation_count: 5
  slug: edifiable-fr-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://edifiable.fr/api
  baseurl_source: declared
  description: The Plan API from Edifiable — 5 operation(s) for plan.
  name: Edifiable Plan API
  slug: edifiable-fr-plan-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/edifiable-fr/capabilities/edifiable-fr-capability-edges.yml
  title: Edifiable Business Capability Map
  type: CapabilityMap
  url: capabilities/edifiable-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/edifiable-fr/agentic-access/edifiable-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edifiable-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/edifiable-fr/rules/edifiable-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/edifiable-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/edifiable-fr/json-ld/edifiable-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edifiable-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/edifiable-fr/vocabulary/edifiable-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edifiable-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/edifiable-fr/data-model/edifiable-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edifiable-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/edifiable-fr/errors/edifiable-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edifiable-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edifiable-fr/conformance/edifiable-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edifiable-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edifiable-fr/llms/edifiable-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edifiable-fr-llms.txt
- group: build
  href: https://artifacts.apis.io/edifiable-fr/mcp/edifiable-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/edifiable-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/edifiable-fr/mcp/edifiable-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/edifiable-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/edifiable-fr/hosts/edifiable-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edifiable-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/edifiable-fr/vendors/edifiable-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edifiable-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/edifiable-fr/security/edifiable-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edifiable-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edifiable.fr/
- group: start
  title: ''
  type: GettingStarted
  url: https://edifiable.fr/projet
- group: docs
  title: ''
  type: APIReference
  url: https://edifiable.fr/api
created: '2026-11-06'
description: Edifiable provides free, account‑less access to French urban planning data, translating local PLU (Plan Local d’Urbanisme) regulations into understandable information about zoning, building heights, setbacks and required permits for any parcel. It aggregates official municipal documents, offering a searchable service that helps citizens and developers understand what can be built on their land without needing to contact local authorities.
image: https://edifiable.fr/og.png
json_schemas:
- name: Permit
  property_count: 12
  slug: edifiable-fr-permit
- name: Plan
  property_count: 18
  slug: edifiable-fr-plan
- name: RegulatedMunicipalities
  property_count: 7
  slug: edifiable-fr-regulated-municipalities
- name: Street
  property_count: 19
  slug: edifiable-fr-street
- name: Zone
  property_count: 13
  slug: edifiable-fr-zone
jsonld:
- class_count: 10
  name: Edifiable Fr Context
  property_count: 61
  slug: edifiable-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at edifiable.fr.
  name: Edifiable MCP Server
  slug: edifiable-fr-mcp-yml
modified: '2026-11-06'
name: Edifiable
nav: Providers
network: true
overview: 'Edifiable publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Plan API. Tagged areas include Company, Urban Planning, Zoning, France, and Open Data.


  The Edifiable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Edifiable''s developer surface includes getting-started guide, API reference, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Edifiable API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: edifiable-fr-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 30.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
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
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Edifiable Domain Security
  slug: edifiable-fr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edifiable-fr
tags:
- Company
- Urban Planning
- Zoning
- France
- Open Data
website: https://edifiable.fr/
---
