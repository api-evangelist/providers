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
    agent_card: flavored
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Remote GeoSystems Agentic Access
  operation_count: 5
  slug: linevision-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://remotegeo.com/wp-json
  baseurl_source: declared
  description: Geospatial Full Motion Video Recorders & Mapping Software API
  name: Remote GeoSystems API
  slug: remote-geosystems-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/linevision/agentic-access/linevision-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linevision-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/linevision/rules/linevision-rules.yml
  title: ''
  type: Spectral
  url: rules/linevision-rules.yml
- group: design
  href: https://artifacts.apis.io/linevision/json-ld/linevision-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linevision-context.jsonld
- group: design
  href: https://artifacts.apis.io/linevision/vocabulary/linevision-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linevision-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linevision/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linevision/data-model/linevision-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linevision-data-model.yml
- group: design
  href: https://artifacts.apis.io/linevision/errors/linevision-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linevision-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linevision/conformance/linevision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linevision-conformance.yml
- group: other
  href: https://artifacts.apis.io/linevision/a2a/linevision-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/linevision-a2a.yml
- group: agent
  href: https://artifacts.apis.io/linevision/well-known/linevision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linevision-well-known.yml
- group: other
  href: https://artifacts.apis.io/linevision/hosts/linevision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linevision-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.linevision.com/web/signin/
- group: auth
  href: https://artifacts.apis.io/linevision/security/linevision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linevision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linevision.com/
- group: other
  title: ''
  type: Image
  url: https://remotegeo.com/wp-content/uploads/2023/01/LineVision-Online-Logo.webp
- group: commercial
  title: ''
  type: Pricing
  url: https://remotegeo.com/software/linevision-online/#LVOL-Pricing
- group: operate
  title: ''
  type: Contact
  url: https://remotegeo.com/contact/
created: '2026-12-05'
description: Remote GeoSystems, operating under the LineVision brand, provides a geospatial cloud platform that enables users to visualize, analyze, and manage spatial data. Based in Fort Collins, Colorado, the company offers services for remote sensing, GIS data integration, and real‑time mapping solutions. Their website showcases product offerings, technical documentation, and contact information for enterprise customers seeking cloud‑based geospatial capabilities.
json_schemas:
- name: Content
  property_count: 8
  slug: linevision-content
- name: SearchResult
  property_count: 5
  slug: linevision-search-result
jsonld:
- class_count: 4
  name: Linevision Context
  property_count: 14
  slug: linevision-context
layout: provider
modified: '2026-12-05'
name: Remote GeoSystems
nav: Providers
network: true
overview: 'Remote GeoSystems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial, Cloud, GIS, Data Visualization, and Remote Sensing.


  The Remote GeoSystems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Remote GeoSystems'' developer surface includes pricing and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Remote GeoSystems API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: linevision-rules
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 21.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 25.0
    developer_ergonomics: 6.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/linevision/linevision-2026-12-08T224757.png
security:
- kind: domain-security
  name: Remote GeoSystems Domain Security
  slug: linevision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linevision
tags:
- Geospatial
- Cloud
- GIS
- Data Visualization
- Remote Sensing
website: https://linevision.com/
---
