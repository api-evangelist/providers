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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.fleetbid.co
  baseurl_source: declared
  description: FleetBid API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: FleetBid API
  slug: fleetbid-co-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/fleetbid-co/capabilities/fleetbid-co-capability-edges.yml
  title: FleetBid Business Capability Map
  type: CapabilityMap
  url: capabilities/fleetbid-co-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fleetbid-co/rules/fleetbid-co-rules.yml
  title: ''
  type: Spectral
  url: rules/fleetbid-co-rules.yml
- group: design
  href: https://artifacts.apis.io/fleetbid-co/json-ld/fleetbid-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fleetbid-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/fleetbid-co/vocabulary/fleetbid-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fleetbid-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fleetbid-co/data-model/fleetbid-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fleetbid-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/fleetbid-co/conformance/fleetbid-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fleetbid-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fleetbid-co/llms/fleetbid-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fleetbid-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/fleetbid-co/mcp/fleetbid-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fleetbid-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/fleetbid-co/hosts/fleetbid-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetbid-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/fleetbid-co/vendors/fleetbid-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetbid-co-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fleetbid.co/developers
- group: auth
  href: https://artifacts.apis.io/fleetbid-co/security/fleetbid-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetbid-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetbid.co
- group: docs
  title: ''
  type: Documentation
  url: https://fleetbid.co/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetbid.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetbid.co/terms
coverage:
  checked: '2026-12-09'
  detail: Developers page loads via JavaScript and provides no machine‑readable spec, only HTML rendered client‑side.
  evidence:
  - status: 200
    url: https://fleetbid.co/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-09'
description: FleetBid aggregates government and fleet vehicle auction listings, providing open lot data and reported sold prices from public auction sites. It offers searchable catalogs, market value insights, and tools for buyers, without running auctions itself. The service compiles data from multiple sources to help users assess vehicle availability and pricing across categories such as cars, trucks, and specialty vehicles.
image: https://fleetbid.co/opengraph-image?b7a8dbdd0a41b440
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: fleetbid-co-post-mcp-request
jsonld:
- class_count: 1
  name: Fleetbid Co Context
  property_count: 4
  slug: fleetbid-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fleetbid.co.
  name: FleetBid MCP Server
  slug: fleetbid-co-mcp-yml
modified: '2026-12-09'
name: FleetBid
nav: Providers
network: true
overview: 'FleetBid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Auctions, Vehicles, Data, and Marketplace.


  The FleetBid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FleetBid''s developer surface includes documentation and 15 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: FleetBid API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: fleetbid-co-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FleetBid Domain Security
  slug: fleetbid-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fleetbid-co
tags:
- Company
- Auctions
- Vehicles
- Data
- Marketplace
website: https://fleetbid.co
---
