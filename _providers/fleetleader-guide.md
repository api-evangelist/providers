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
  score: 18.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only guide registry API providing access to guides, taxonomy and capability spine.
  name: Fleet Leader Guide API
  slug: fleet-leader-guide-api
- description: 'Fleet Leader Guide API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fleet Leader Guide API
  slug: fleetleader-guide-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/fleetleader-guide/rules/fleetleader-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/fleetleader-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/fleetleader-guide/json-ld/fleetleader-guide-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fleetleader-guide-context.jsonld
- group: design
  href: https://artifacts.apis.io/fleetleader-guide/vocabulary/fleetleader-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fleetleader-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fleetleader-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fleetleader-guide/data-model/fleetleader-guide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fleetleader-guide-data-model.yml
- group: design
  href: https://artifacts.apis.io/fleetleader-guide/conformance/fleetleader-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fleetleader-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fleetleader-guide/llms/fleetleader-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fleetleader-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/fleetleader-guide/mcp/fleetleader-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fleetleader-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fleetleader-guide/mcp/fleetleader-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fleetleader-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/fleetleader-guide/hosts/fleetleader-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetleader-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/fleetleader-guide/vendors/fleetleader-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetleader-guide-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetleader.guide/terms
- group: operate
  title: ''
  type: Support
  url: https://fleetleader.guide/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetleader.guide/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://fleetleader.guide/guides
- group: docs
  title: ''
  type: APIReference
  url: https://fleetleader.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/fleetleader-guide/security/fleetleader-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetleader-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetleader.guide/
created: '2026-11-08'
description: Fleet Leader Guide is a platform that curates and presents guides, resources, and tools for managing and leading fleets of vehicles, equipment, or assets. It offers a searchable library of best practices, case studies, and instructional content aimed at improving operational efficiency, safety, and strategic decision‑making for fleet managers and leaders. The site integrates community contributions and expert insights to help users navigate the complexities of fleet leadership.
image: https://fleetleader.guide/opengraph-image-1oy18k?29435694197f5727
json_schemas:
- name: GetApiV1GuidesResponse
  property_count: 3
  slug: fleetleader-guide-get-api-v1-guides-response
jsonld:
- class_count: 1
  name: Fleetleader Guide Context
  property_count: 0
  slug: fleetleader-guide-context
layout: provider
mcp_servers:
- description: Remote MCP server at fleetleader.guide.
  name: Fleet Leader Guide MCP Server
  slug: fleetleader-guide-mcp-yml
modified: '2026-11-08'
name: Fleet Leader Guide
nav: Providers
network: true
overview: 'Fleet Leader Guide is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fleet Management, Leadership, Guides, and Vehicles.


  The Fleet Leader Guide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fleet Leader Guide''s developer surface includes support, documentation, API reference, and 15 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Fleet Leader Guide API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: fleetleader-guide-rules
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 19.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 20.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetleader-guide/fleetleader-guide-2026-12-08T205842.png
security:
- kind: domain-security
  name: Fleet Leader Guide Domain Security
  slug: fleetleader-guide-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fleetleader-guide
tags:
- Company
- Fleet Management
- Leadership
- Guides
- Vehicles
website: https://fleetleader.guide/
---
