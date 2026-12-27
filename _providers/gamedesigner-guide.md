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
- description: API documentation for Game Designer guides and resources.
  name: Game Designer Guides API
  slug: game-designer-guides-api
- description: 'Game Designer API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Game Designer API
  slug: gamedesigner-guide-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/gamedesigner-guide/rules/gamedesigner-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/gamedesigner-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/gamedesigner-guide/json-ld/gamedesigner-guide-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gamedesigner-guide-context.jsonld
- group: design
  href: https://artifacts.apis.io/gamedesigner-guide/vocabulary/gamedesigner-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gamedesigner-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gamedesigner-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gamedesigner-guide/data-model/gamedesigner-guide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gamedesigner-guide-data-model.yml
- group: design
  href: https://artifacts.apis.io/gamedesigner-guide/conformance/gamedesigner-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gamedesigner-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gamedesigner-guide/llms/gamedesigner-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamedesigner-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/gamedesigner-guide/mcp/gamedesigner-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gamedesigner-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gamedesigner-guide/mcp/gamedesigner-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gamedesigner-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/gamedesigner-guide/hosts/gamedesigner-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gamedesigner-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/gamedesigner-guide/vendors/gamedesigner-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gamedesigner-guide-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://gamedesigner.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/gamedesigner-guide/security/gamedesigner-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamedesigner-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gamedesigner.guide/
- group: docs
  title: ''
  type: Documentation
  url: https://gamedesigner.guide/guides
- group: company
  title: ''
  type: About
  url: https://gamedesigner.guide/about
- group: operate
  title: ''
  type: Help
  url: https://gamedesigner.guide/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamedesigner.guide/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gamedesigner.guide/terms
coverage:
  checked: '2026-11-09'
  detail: Provider's site lists an OpenAPI URL but the spec belongs to bicycle.guide, not Game Designer.
  evidence:
  - status: 200
    url: https://gamedesigner.guide/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Game Designer is an online resource dedicated to the discipline of game design, offering a curated collection of guides, books, and articles. It aims to make the extensive literature on game design accessible to newcomers and professionals alike, providing practical insights and structured learning paths for designing engaging games.
image: https://gamedesigner.guide/opengraph-image-1oy18k?29435694197f5727
json_schemas:
- name: GetApiV1GuidesResponse
  property_count: 3
  slug: gamedesigner-guide-get-api-v1-guides-response
jsonld:
- class_count: 1
  name: Gamedesigner Guide Context
  property_count: 0
  slug: gamedesigner-guide-context
layout: provider
mcp_servers:
- description: Remote MCP server at gamedesigner.guide.
  name: Game Designer MCP Server
  slug: gamedesigner-guide-mcp-yml
modified: '2026-11-09'
name: Game Designer
nav: Providers
network: true
overview: 'Game Designer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Game Design, Education, Guides, Books, and Community.


  The Game Designer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Game Designer''s developer surface includes API reference, documentation, and 17 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Game Designer API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: gamedesigner-guide-rules
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 18.4
      score: 10.6
      weight: 0.15
    base: 19.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.32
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
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gamedesigner-guide/gamedesigner-guide-2026-12-08T211332.png
security:
- kind: domain-security
  name: Game Designer Domain Security
  slug: gamedesigner-guide-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gamedesigner-guide
tags:
- Game Design
- Education
- Guides
- Books
- Community
website: https://gamedesigner.guide/
---
