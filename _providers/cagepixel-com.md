---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to daily puzzles via a public Model Context Protocol (MCP) JSON-RPC endpoint.
  name: CagePixel MCP API
  slug: cagepixel-mcp-api
- description: CagePixel API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: CagePixel API
  slug: cagepixel-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/cagepixel-com/rules/cagepixel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cagepixel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cagepixel-com/json-ld/cagepixel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cagepixel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cagepixel-com/vocabulary/cagepixel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cagepixel-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cagepixel-com/data-model/cagepixel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cagepixel-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cagepixel-com/conformance/cagepixel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cagepixel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cagepixel-com/llms/cagepixel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cagepixel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cagepixel-com/hosts/cagepixel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cagepixel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cagepixel-com/vendors/cagepixel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cagepixel-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cagepixel-com/security/cagepixel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cagepixel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cagepixel.com
- group: docs
  title: ''
  type: Documentation
  url: https://cagepixel.com/api/
- group: operate
  title: ''
  type: Support
  url: https://cagepixel.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cagepixel.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cagepixel.com/terms/
coverage:
  checked: '2026-12-13'
  detail: The API documentation page provides only description of a JSON-RPC MCP endpoint without a machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://cagepixel.com/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: CagePixel provides three quiet logic games—Killer Sudoku, Nonogram, and Jigsaw Sudoku—directly in the browser. Users can play daily puzzles without signing up, with progress saved locally. The site offers free access to unlimited practice puzzles, detailed how‑to articles, and optional hints or timers. All content is free, ad‑free, and focused on clear, thoughtful gameplay.
image: https://cagepixel.com/assets/og.svg
json_schemas:
- name: PostMcpRequest
  property_count: 6
  slug: cagepixel-com-post-mcp-request
- name: PostMcpResponse
  property_count: 1
  slug: cagepixel-com-post-mcp-response
jsonld:
- class_count: 2
  name: Cagepixel Com Context
  property_count: 7
  slug: cagepixel-com-context
layout: provider
modified: '2026-12-13'
name: CagePixel
nav: Providers
network: true
overview: 'CagePixel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Puzzle, Logic, and Free.


  The CagePixel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CagePixel''s developer surface includes documentation, support, and 12 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: CagePixel API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: cagepixel-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 20.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CagePixel Domain Security
  slug: cagepixel-com-domain-security
  summary_line: TLSv1.3
slug: cagepixel-com
tags:
- Company
- Games
- Puzzle
- Logic
- Free
website: https://cagepixel.com
---
