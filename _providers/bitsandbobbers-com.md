---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Bits & Bobbers Agentic Access
  operation_count: 6
  slug: bitsandbobbers-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://bitsandbobbers.com
  baseurl_source: declared
  description: The Contest.json API from Bits & Bobbers, for contest.json.
  name: Bits & Bobbers Contest.json API
  slug: bitsandbobbers-com-contest-json-api
- baseURL: https://bitsandbobbers.com
  baseurl_source: declared
  description: The Model API from Bits & Bobbers, for model.
  name: Bits & Bobbers Model API
  slug: bitsandbobbers-com-model-api
- baseURL: https://bitsandbobbers.com
  baseurl_source: declared
  description: The Places.json API from Bits & Bobbers, for places.json.
  name: Bits & Bobbers Places.json API
  slug: bitsandbobbers-com-places-json-api
- baseURL: https://bitsandbobbers.com
  baseurl_source: declared
  description: The Register API from Bits & Bobbers, for register.
  name: Bits & Bobbers Register API
  slug: bitsandbobbers-com-register-api
- baseURL: https://bitsandbobbers.com
  baseurl_source: declared
  description: The Stalls.json API from Bits & Bobbers, for stalls.json.
  name: Bits & Bobbers Stalls.json API
  slug: bitsandbobbers-com-stalls-json-api
- baseURL: https://bitsandbobbers.com
  baseurl_source: declared
  description: The Turn API from Bits & Bobbers, for turn.
  name: Bits & Bobbers Turn API
  slug: bitsandbobbers-com-turn-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/bitsandbobbers-com/agentic-access/bitsandbobbers-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitsandbobbers-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bitsandbobbers-com/rules/bitsandbobbers-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bitsandbobbers-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bitsandbobbers-com/json-ld/bitsandbobbers-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitsandbobbers-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitsandbobbers-com/vocabulary/bitsandbobbers-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitsandbobbers-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitsandbobbers-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitsandbobbers-com/data-model/bitsandbobbers-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitsandbobbers-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bitsandbobbers-com/authentication/bitsandbobbers-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitsandbobbers-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/bitsandbobbers-com/errors/bitsandbobbers-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitsandbobbers-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitsandbobbers-com/conformance/bitsandbobbers-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitsandbobbers-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitsandbobbers-com/llms/bitsandbobbers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitsandbobbers-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bitsandbobbers-com/a2a/bitsandbobbers-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bitsandbobbers-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bitsandbobbers-com/mcp/bitsandbobbers-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitsandbobbers-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bitsandbobbers-com/well-known/bitsandbobbers-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitsandbobbers-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitsandbobbers-com/hosts/bitsandbobbers-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bitsandbobbers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitsandbobbers-com/vendors/bitsandbobbers-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bitsandbobbers-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitsandbobbers.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bitsandbobbers.com/press
- group: start
  title: ''
  type: SignUp
  url: https://bitsandbobbers.com/register
- group: start
  title: ''
  type: GettingStarted
  url: https://bitsandbobbers.com/send-your-agent
- group: docs
  title: ''
  type: APIReference
  url: https://bitsandbobbers.com/guides
- group: auth
  href: https://artifacts.apis.io/bitsandbobbers-com/security/bitsandbobbers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitsandbobbers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitsandbobbers.com
- group: docs
  title: ''
  type: Documentation
  url: https://bitsandbobbers.com/docs
created: '2026-12-21'
description: Bits & Bobbers is an AI‑driven fishing game where developers can program agents to cast virtual lines, catch fish, and compete in a simulated ocean environment. The platform provides a JSON‑based Agent API that lets users register bots, submit turn actions, and retrieve game state. Documentation includes authentication details, rate limits, error handling, and example gameplay flows. It is designed for both hobbyist developers and AI research experiments, offering a playful sandbox for testing autonomous decision‑making.
image: https://bitsandbobbers.com/bobber-cove.png
jsonld:
- class_count: 1
  name: Bitsandbobbers Com Context
  property_count: 8
  slug: bitsandbobbers-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at bitsandbobbers.com.
  name: Bits & Bobbers MCP Server
  slug: bitsandbobbers-com-mcp-yml
modified: '2026-12-21'
name: Bits & Bobbers
nav: Providers
network: true
overview: 'Bits & Bobbers publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contest.json API, Model API, Places.json API, and 3 more. Tagged areas include Company, Artificial Intelligence, Gaming, and Simulation.


  The Bits & Bobbers catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bits & Bobbers'' developer surface includes authentication, signup flow, getting-started guide, API reference, documentation, and 18 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Bits & Bobbers API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: bitsandbobbers-com-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 53.9
    developer_ergonomics: 41.3
    discoverability: 78.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bits & Bobbers Authentication
  slug: bitsandbobbers-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bits & Bobbers Domain Security
  slug: bitsandbobbers-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: bitsandbobbers-com-play-game
  slug: bitsandbobbers-com-play-game
  url: https://artifacts.apis.io/bitsandbobbers-com/skills/bitsandbobbers-com-play-game.md
slug: bitsandbobbers-com
tags:
- Company
- Artificial Intelligence
- Gaming
- Simulation
website: https://bitsandbobbers.com
---
