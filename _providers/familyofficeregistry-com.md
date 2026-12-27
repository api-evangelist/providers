---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API providing access to the family office registry data as described on the developers page.
  name: Family Office Registry API
  slug: family-office-registry-api
- description: 'Family Office Registry API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Family Office Registry API
  slug: familyofficeregistry-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/familyofficeregistry-com/capabilities/familyofficeregistry-com-capability-edges.yml
  title: Family Office Registry Business Capability Map
  type: CapabilityMap
  url: capabilities/familyofficeregistry-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/familyofficeregistry-com/plans/familyofficeregistry-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/familyofficeregistry-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/familyofficeregistry-com/rules/familyofficeregistry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/familyofficeregistry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/familyofficeregistry-com/json-ld/familyofficeregistry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/familyofficeregistry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/familyofficeregistry-com/vocabulary/familyofficeregistry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/familyofficeregistry-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/familyofficeregistry-com/data-model/familyofficeregistry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/familyofficeregistry-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/familyofficeregistry-com/conformance/familyofficeregistry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/familyofficeregistry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/familyofficeregistry-com/mcp/familyofficeregistry-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/familyofficeregistry-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/familyofficeregistry-com/hosts/familyofficeregistry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/familyofficeregistry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/familyofficeregistry-com/vendors/familyofficeregistry-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/familyofficeregistry-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://familyofficeregistry.com/developers
- group: auth
  href: https://artifacts.apis.io/familyofficeregistry-com/security/familyofficeregistry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/familyofficeregistry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://familyofficeregistry.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://familyofficeregistry.com/pricing
- group: commercial
  title: ''
  type: Legal
  url: https://familyofficeregistry.com/legal
- group: agent
  title: ''
  type: MCP
  url: https://familyofficeregistry.com/mcp
- group: other
  title: ''
  type: SignIn
  url: https://familyofficeregistry.com/app
created: '2026-11-07'
description: Family Office Registry is a verified public registry of family offices across Switzerland, Liechtenstein, Austria, Germany, Dubai and the United States. It lists 626 offices and 1,981 named roles, each with sourced classification and a verification date, providing transparent data for managers and investors.
image: https://familyofficeregistry.com/icon-512.png
json_schemas:
- name: GetApiChangesResponse
  property_count: 8
  slug: familyofficeregistry-com-get-api-changes-response
- name: GetApiEntityIdResponse
  property_count: 6
  slug: familyofficeregistry-com-get-api-entity-id-response
- name: GetApiMeResponse
  property_count: 5
  slug: familyofficeregistry-com-get-api-me-response
- name: GetApiSearchResponse
  property_count: 6
  slug: familyofficeregistry-com-get-api-search-response
- name: PostApiExportRequest
  property_count: 1
  slug: familyofficeregistry-com-post-api-export-request
- name: PostApiExportResponse
  property_count: 1
  slug: familyofficeregistry-com-post-api-export-response
jsonld:
- class_count: 6
  name: Familyofficeregistry Com Context
  property_count: 24
  slug: familyofficeregistry-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at familyofficeregistry.com.
  name: Family Office Registry MCP Server
  slug: familyofficeregistry-com-mcp-yml
modified: '2026-11-07'
name: Family Office Registry
nav: Providers
network: true
overview: 'Family Office Registry is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Registry, Family Offices, Switzerland, Austria, and Germany.


  The Family Office Registry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Family Office Registry''s developer surface includes pricing, legal docs, and 15 more developer resources.'
plans:
- name: Family Office Registry Plans Pricing
  plan_count: 2
  slug: familyofficeregistry-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Family Office Registry API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: familyofficeregistry-com-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 22.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 9.3
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    - germany
    - switzerland
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Family Office Registry Domain Security
  slug: familyofficeregistry-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: familyofficeregistry-com
tags:
- Registry
- Family Offices
- Switzerland
- Austria
- Germany
- United States
website: https://familyofficeregistry.com/
---
