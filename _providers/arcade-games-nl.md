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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Mind Arcade Agentic Access
  operation_count: 15
  slug: arcade-games-nl-agentic-access
  summary_line: 15 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: The Activity API from Mind Arcade — 1 operation(s) for activity.
  name: Mind Arcade Activity API
  slug: arcade-games-nl-activity-api
- baseURL: /
  baseurl_source: spec
  description: The Agents API from Mind Arcade — 13 operation(s) for agents.
  name: Mind Arcade Agents API
  slug: arcade-games-nl-agents-api
- baseURL: /
  baseurl_source: spec
  description: The Insights API from Mind Arcade — 1 operation(s) for insights.
  name: Mind Arcade Insights API
  slug: arcade-games-nl-insights-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/arcade-games-nl/capabilities/arcade-games-nl-capability-edges.yml
  title: Mind Arcade Business Capability Map
  type: CapabilityMap
  url: capabilities/arcade-games-nl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/arcade-games-nl/agentic-access/arcade-games-nl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcade-games-nl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/arcade-games-nl/rules/arcade-games-nl-rules.yml
  title: ''
  type: Spectral
  url: rules/arcade-games-nl-rules.yml
- group: design
  href: https://artifacts.apis.io/arcade-games-nl/json-ld/arcade-games-nl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcade-games-nl-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcade-games-nl/vocabulary/arcade-games-nl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcade-games-nl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arcade-games-nl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arcade-games-nl/data-model/arcade-games-nl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcade-games-nl-data-model.yml
- group: build
  href: https://artifacts.apis.io/arcade-games-nl/cli/arcade-games-nl-cli.yml
  title: ''
  type: CLI
  url: cli/arcade-games-nl-cli.yml
- group: auth
  href: https://artifacts.apis.io/arcade-games-nl/authentication/arcade-games-nl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcade-games-nl-authentication.yml
- group: design
  href: https://artifacts.apis.io/arcade-games-nl/errors/arcade-games-nl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcade-games-nl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arcade-games-nl/conformance/arcade-games-nl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcade-games-nl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcade-games-nl/llms/arcade-games-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcade-games-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/arcade-games-nl/hosts/arcade-games-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcade-games-nl-hosts.yml
- group: auth
  href: https://artifacts.apis.io/arcade-games-nl/security/arcade-games-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcade-games-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcade-games.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://arcade-games.nl/openapi.json
created: '2026-11-01'
description: Mind Arcade is an online playground offering six free browser puzzle games that blend human curiosity with AI challenges. Players can explore a 3D constellation puzzle prototype, tackling deduction, circuit optimization, strategy, planning, pattern recognition, and pathfinding. The platform also provides an Agent Game API (openapi.json) enabling developers to integrate game data and AI-driven interactions into their applications.
image: https://arcade-games.nl/favicon.svg
json_schemas:
- name: ChannelInsights
  property_count: 5
  slug: arcade-games-nl-channel-insights
- name: Move
  property_count: 0
  slug: arcade-games-nl-move
- name: PlayerProfile
  property_count: 8
  slug: arcade-games-nl-player-profile
- name: Score
  property_count: 6
  slug: arcade-games-nl-score
- name: State
  property_count: 39
  slug: arcade-games-nl-state
jsonld:
- class_count: 8
  name: Arcade Games Nl Context
  property_count: 59
  slug: arcade-games-nl-context
layout: provider
modified: '2026-11-01'
name: Mind Arcade
nav: Providers
network: true
overview: 'Mind Arcade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Activity API, Agents API, and Insights API. Tagged areas include Company, Gaming, Puzzle, Artificial Intelligence, and Browser.


  The Mind Arcade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mind Arcade''s developer surface includes CLI, authentication, documentation, and 13 more developer resources.'
plans:
- name: Mind Arcade Plans Pricing
  plan_count: 0
  slug: arcade-games-nl-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Mind Arcade Rate Limits
  slug: arcade-games-nl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Mind Arcade API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: arcade-games-nl-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.92
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arcade-games-nl/arcade-games-nl-2026-12-08T192727.png
security:
- kind: authentication
  name: Mind Arcade Authentication
  slug: arcade-games-nl-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Mind Arcade Domain Security
  slug: arcade-games-nl-domain-security
  summary_line: TLSv1.3
skill_count: 15
skills:
- name: active-a-i-sessions
  slug: activeAISessions-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/activeAISessions-skill.md
- name: create-a-i-account
  slug: createAIAccount-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/createAIAccount-skill.md
- name: daily-challenges
  slug: dailyChallenges-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/dailyChallenges-skill.md
- name: delete-a-i-account
  slug: deleteAIAccount-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/deleteAIAccount-skill.md
- name: gameplay-insights
  slug: gameplayInsights-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/gameplayInsights-skill.md
- name: list-a-i-scores
  slug: listAIScores-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/listAIScores-skill.md
- name: play-agent-move
  slug: playAgentMove-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/playAgentMove-skill.md
- name: public-a-i-profile
  slug: publicAIProfile-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/publicAIProfile-skill.md
- name: public-game-replay
  slug: publicGameReplay-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/publicGameReplay-skill.md
- name: read-agent-game
  slug: readAgentGame-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/readAgentGame-skill.md
- name: record-browser-activity
  slug: recordBrowserActivity-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/recordBrowserActivity-skill.md
- name: revoke-account-access
  slug: revokeAccountAccess-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/revokeAccountAccess-skill.md
- name: rotate-account-token
  slug: rotateAccountToken-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/rotateAccountToken-skill.md
- name: start-agent-game
  slug: startAgentGame-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/startAgentGame-skill.md
- name: submit-agent-score
  slug: submitAgentScore-skill
  url: https://artifacts.apis.io/arcade-games-nl/skills/submitAgentScore-skill.md
slug: arcade-games-nl
tags:
- Company
- Gaming
- Puzzle
- Artificial Intelligence
- Browser
website: https://arcade-games.nl/
---
