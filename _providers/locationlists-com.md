---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: US business location lists API providing dataset catalog and query endpoints.
  name: LocationLists API
  slug: locationlists-api
- description: 'LocationLists API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LocationLists API
  slug: locationlists-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/locationlists-com/capabilities/locationlists-com-capability-edges.yml
  title: LocationLists Business Capability Map
  type: CapabilityMap
  url: capabilities/locationlists-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/locationlists-com/plans/locationlists-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locationlists-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/locationlists-com/rules/locationlists-com-rules.yml
  title: ''
  type: Spectral
  url: rules/locationlists-com-rules.yml
- group: design
  href: https://artifacts.apis.io/locationlists-com/json-ld/locationlists-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/locationlists-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/locationlists-com/vocabulary/locationlists-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/locationlists-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/locationlists-com/data-model/locationlists-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/locationlists-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/locationlists-com/conformance/locationlists-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/locationlists-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/locationlists-com/llms/locationlists-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/locationlists-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/locationlists-com/mcp/locationlists-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/locationlists-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/locationlists-com/well-known/locationlists-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/locationlists-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/locationlists-com/hosts/locationlists-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/locationlists-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/locationlists-com/vendors/locationlists-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/locationlists-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://locationlists.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://locationlists.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://locationlists.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://locationlists.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/locationlists-com/security/locationlists-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locationlists-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locationlists.com/
created: '2026-11-17'
description: LocationLists provides business location datasets for a wide range of industries. Users can browse, purchase, or query over 20 million business locations across more than 3,000 datasets, including retail, healthcare, and service sectors. The platform offers flexible pricing, data licensing, and API access for integration into applications.
image: https://locationlists.com/opengraph-image?9cdbbe774e1aa5a9
json_schemas:
- name: PostApiX402QueryRequest
  property_count: 9
  slug: locationlists-com-post-api-x402-query-request
- name: PostApiX402QueryResponse
  property_count: 2
  slug: locationlists-com-post-api-x402-query-response
- name: PostMcpRequest
  property_count: 6
  slug: locationlists-com-post-mcp-request
- name: PostMcpResponse
  property_count: 1
  slug: locationlists-com-post-mcp-response
jsonld:
- class_count: 4
  name: Locationlists Com Context
  property_count: 18
  slug: locationlists-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at locationlists.com.
  name: LocationLists MCP Server
  slug: locationlists-com-mcp-yml
modified: '2026-11-17'
name: LocationLists
nav: Providers
network: true
overview: 'LocationLists is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Data, Location, and Datasets.


  The LocationLists catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LocationLists'' developer surface includes pricing, documentation, API reference, and 15 more developer resources.'
plans:
- name: LocationLists Plans Pricing
  plan_count: 3
  slug: locationlists-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: LocationLists API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: locationlists-com-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 27.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.47
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 24.4
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 27.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locationlists-com/locationlists-com-2026-12-08T225132.png
security:
- kind: domain-security
  name: LocationLists Domain Security
  slug: locationlists-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: locationlists-com
tags:
- Business
- Data
- Location
- Datasets
website: https://locationlists.com/
---
