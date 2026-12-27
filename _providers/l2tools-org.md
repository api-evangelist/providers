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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: L2Tools Agentic Access
  operation_count: 5
  slug: l2tools-org-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://l2tools.org/
  baseurl_source: declared
  description: NPC search and record data
  name: L2Tools NPCs API
  slug: l2tools-org-npcs-api
- baseURL: https://l2tools.org/
  baseurl_source: declared
  description: Deterministic Lineage 2 calculations
  name: L2Tools Tools API
  slug: l2tools-org-tools-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/l2tools-org/capabilities/l2tools-org-capability-edges.yml
  title: L2Tools Business Capability Map
  type: CapabilityMap
  url: capabilities/l2tools-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/l2tools-org/agentic-access/l2tools-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/l2tools-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/l2tools-org/rules/l2tools-org-rules.yml
  title: ''
  type: Spectral
  url: rules/l2tools-org-rules.yml
- group: design
  href: https://artifacts.apis.io/l2tools-org/json-ld/l2tools-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/l2tools-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/l2tools-org/vocabulary/l2tools-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/l2tools-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/l2tools-org/data-model/l2tools-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/l2tools-org-data-model.yml
- group: operate
  href: https://artifacts.apis.io/l2tools-org/changelog/l2tools-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/l2tools-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/l2tools-org/errors/l2tools-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/l2tools-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/l2tools-org/conformance/l2tools-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/l2tools-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/l2tools-org/llms/l2tools-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/l2tools-org-llms.txt
- group: build
  href: https://artifacts.apis.io/l2tools-org/mcp/l2tools-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/l2tools-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/l2tools-org/mcp/l2tools-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/l2tools-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/l2tools-org/well-known/l2tools-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/l2tools-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/l2tools-org/hosts/l2tools-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/l2tools-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/l2tools-org/vendors/l2tools-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/l2tools-org-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://l2tools.org/community/news
- group: start
  title: ''
  type: Login
  url: https://l2tools.org/account/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://l2tools.org/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://l2tools.org/developers
- group: auth
  href: https://artifacts.apis.io/l2tools-org/security/l2tools-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/l2tools-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://l2tools.org/
- group: docs
  title: ''
  type: Documentation
  url: https://l2tools.org/interlude
- group: operate
  title: ''
  type: Support
  url: https://l2tools.org/support
created: '2026-11-15'
description: L2Tools provides a comprehensive database and toolkit for the Lineage 2 online game. It offers detailed information on classes, skills, items, drops, quests, mobs, and world locations, along with calculators for experience, loot, and crafting. The site includes community features such as forums, market listings, and support resources, helping players manage their characters and trade in-game assets.
image: https://l2tools.org/og-default-square-v4.png
json_schemas:
- name: NpcDropsResponse
  property_count: 5
  slug: l2tools-org-npc-drops-response
- name: NpcResponse
  property_count: 2
  slug: l2tools-org-npc-response
- name: NpcSearchResponse
  property_count: 4
  slug: l2tools-org-npc-search-response
- name: SoulCrystalResponse
  property_count: 4
  slug: l2tools-org-soul-crystal-response
- name: XpResponse
  property_count: 4
  slug: l2tools-org-xp-response
jsonld:
- class_count: 7
  name: L2Tools Org Context
  property_count: 24
  slug: l2tools-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at l2tools.org.
  name: L2Tools MCP Server
  slug: l2tools-org-mcp-yml
modified: '2026-11-15'
name: L2Tools
nav: Providers
network: true
overview: 'L2Tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: NPCs API and Tools API. Tagged areas include Gaming, Database, Tools, Community, and Lineage2.


  The L2Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  L2Tools'' developer surface includes changelog, API reference, documentation, support, and 19 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: L2Tools API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: l2tools-org-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 32.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: L2Tools Domain Security
  slug: l2tools-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: l2tools-org
tags:
- Gaming
- Database
- Tools
- Community
- Lineage2
website: https://l2tools.org/
---
