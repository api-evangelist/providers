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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nonobench Agentic Access
  operation_count: 12
  slug: nonobench-com-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Compare API from Nonobench — 1 operation(s) for compare.
  name: Nonobench Compare API
  slug: nonobench-com-compare-api
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Families API from Nonobench — 1 operation(s) for families.
  name: Nonobench Families API
  slug: nonobench-com-families-api
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Health API from Nonobench — 1 operation(s) for health.
  name: Nonobench Health API
  slug: nonobench-com-health-api
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Leaderboard API from Nonobench — 1 operation(s) for leaderboard.
  name: Nonobench Leaderboard API
  slug: nonobench-com-leaderboard-api
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Models API from Nonobench — 2 operation(s) for models.
  name: Nonobench Models API
  slug: nonobench-com-models-api
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Providers API from Nonobench — 1 operation(s) for providers.
  name: Nonobench Providers API
  slug: nonobench-com-providers-api
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Puzzles API from Nonobench — 4 operation(s) for puzzles.
  name: Nonobench Puzzles API
  slug: nonobench-com-puzzles-api
- baseURL: https://www.nonobench.com
  baseurl_source: declared
  description: The Runs API from Nonobench — 1 operation(s) for runs.
  name: Nonobench Runs API
  slug: nonobench-com-runs-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/nonobench-com/agentic-access/nonobench-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nonobench-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nonobench-com/rules/nonobench-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nonobench-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nonobench-com/json-ld/nonobench-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nonobench-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nonobench-com/vocabulary/nonobench-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nonobench-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nonobench-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nonobench-com/data-model/nonobench-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nonobench-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nonobench-com/errors/nonobench-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nonobench-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nonobench-com/conformance/nonobench-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nonobench-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nonobench-com/llms/nonobench-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nonobench-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nonobench-com/mcp/nonobench-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nonobench-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nonobench-com/well-known/nonobench-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nonobench-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nonobench-com/hosts/nonobench-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nonobench-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nonobench-com/vendors/nonobench-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nonobench-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nonobench.com/privacy
- group: auth
  href: https://artifacts.apis.io/nonobench-com/security/nonobench-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nonobench-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nonobench.com/
created: '2026-11-19'
description: Nonobench provides an LLM-driven benchmark platform for solving Nonogram (Picross) puzzles. It evaluates and compares how well large language models perform on these visual reasoning tasks, offering interactive results, visualizations, and leaderboards to track AI reasoning capabilities across models such as GPT, Claude, and others. The site also supplies datasets, scoring metrics, and tools for researchers to assess model performance on puzzle solving challenges.
image: https://www.nonobench.com/opengraph-image?d0b84d50f86ad46a
json_schemas:
- name: Leaderboard
  property_count: 3
  slug: nonobench-com-leaderboard
- name: ModelPuzzles
  property_count: 5
  slug: nonobench-com-model-puzzles
- name: Model
  property_count: 20
  slug: nonobench-com-model
- name: PuzzleResults
  property_count: 7
  slug: nonobench-com-puzzle-results
- name: Puzzle
  property_count: 8
  slug: nonobench-com-puzzle
- name: RunPage
  property_count: 4
  slug: nonobench-com-run-page
jsonld:
- class_count: 9
  name: Nonobench Com Context
  property_count: 43
  slug: nonobench-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.nonobench.com.
  name: Nonobench MCP Server
  slug: nonobench-com-mcp-yml
modified: '2026-11-19'
name: Nonobench
nav: Providers
network: true
overview: 'Nonobench publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Compare API, Families API, Health API, and 5 more. Tagged areas include Artificial Intelligence, Benchmarks, LLM, Nonogram, and Puzzle.


  The Nonobench catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Nonobench API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 3
  slug: nonobench-com-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 1.7
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Nonobench Domain Security
  slug: nonobench-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: nonobench-com-compare-models
  slug: nonobench-com-compare-models
  url: https://artifacts.apis.io/nonobench-com/skills/nonobench-com-compare-models.md
slug: nonobench-com
tags:
- Artificial Intelligence
- Benchmarks
- LLM
- Nonogram
- Puzzle
website: https://nonobench.com/
---
