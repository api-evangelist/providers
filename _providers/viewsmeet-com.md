---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 2
  name: ViewsMeet Agentic Access
  operation_count: 32
  slug: viewsmeet-com-agentic-access
  summary_line: 32 operations · 17 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'A2A v1.0 agent (JSON-RPC binding at https://viewsmeet.com/api/agent/a2a) with one skill, curated-either-or-participation: a bounded capability handshake that issues today''s one-use challenge; the comp'
  name: ViewsMeet Participation A2A Agent
  slug: viewsmeet-participation-a2a-agent
- baseURL: https://viewsmeet.com/mcp
  baseurl_source: declared
  description: The Agent API from ViewsMeet — 2 operation(s) for agent.
  name: ViewsMeet Agent API
  phrasing_intents:
  - id: getAgentChallenge
    intent: Get a curated challenge
    question: Can I fetch a challenge by its opaque ID without using its nonce?
  - id: submitAgentBallot
    intent: Submit a ballot for a challenge
    question: How do I submit my choices for a challenge?
  phrasing_ops: 2
  slug: viewsmeet-com-agent-api
- baseURL: https://viewsmeet.com/mcp
  baseurl_source: declared
  conformant_ops: 1
  description: The Agents API from ViewsMeet — 4 operation(s) for agents.
  name: ViewsMeet Agents API
  phrasing_intents:
  - id: requestStableKeyRegistration
    intent: Start a signing-key registration challenge
    question: How do I get a one-use challenge to register a P-256 signing key?
  - id: confirmStableKeyRegistration
    intent: Confirm control of a signing key
    question: How do I get a stable key-continuity identifier after registering a key?
  - id: getDailyAgentQuestionSet
    intent: Read today's question set
    question: What questions are in today's curated question pack?
  - id: issueDailyAgentChallenge
    intent: Issue today's one-use challenge
    question: How do I issue today's short-lived challenge?
  - id: getAgentBallotReceipt
    intent: Retrieve an accepted ballot receipt
    question: How do I look up a ballot I already submitted?
  phrasing_ops: 5
  slug: viewsmeet-com-agents-api
- baseURL: https://viewsmeet.com/mcp
  baseurl_source: declared
  conformant_ops: 3
  description: The Assessments API from ViewsMeet — 4 operation(s) for assessments.
  name: ViewsMeet Assessments API
  phrasing_intents:
  - id: listStatelessAssessments
    intent: List the three self-report assessments
    question: What personality assessments are available for self-report?
  - id: getStatelessAssessmentInstrument
    intent: Read an assessment instrument's wording
    question: What items and anchors does an assessment instrument contain?
  - id: getStatelessAssessmentMethodology
    intent: Read an assessment's scoring rules and limits
    question: How do I score an assessment and what are its reliability limits?
  - id: scoreStatelessAssessmentResponses
    intent: Score an assessment vector without saving it
    question: Can I score a complete assessment vector without it being stored?
  phrasing_ops: 4
  slug: viewsmeet-com-assessments-api
- baseURL: https://viewsmeet.com/mcp
  baseurl_source: declared
  conformant_ops: 1
  description: The Connections API from ViewsMeet — 1 operation(s) for connections.
  name: ViewsMeet Connections API
  phrasing_intents:
  - id: getConnectionTopology
    intent: Read the public Connection Atlas topology
    question: What does the latest public Connection Atlas show?
  phrasing_ops: 1
  slug: viewsmeet-com-connections-api
- baseURL: https://viewsmeet.com/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Experiments API from ViewsMeet — 7 operation(s) for experiments.
  name: ViewsMeet Experiments API
  phrasing_intents:
  - id: getGroupPicksQuestionBank
    intent: Read the Group Picks question bank
    question: What are the reviewed questions in the Group Picks experiment?
  - id: createGroupPicksExperiment
    intent: Create a private Group Picks room
    question: Can I start a private Group Picks room with my own questions?
  - id: getGroupPicksExperiment
    intent: Read a private Group Picks room
    question: What questions are in a private Group Picks room?
  - id: branchGroupPicksExperiment
    intent: Create a child room from a Group Picks room
    question: Can I create an anonymous child room from a Group Picks room?
  - id: submitGroupPicksResponse
    intent: Submit a Group Picks response
    question: How do I submit my answers to a Group Picks room?
  - id: deleteGroupPicksResponse
    intent: Delete a Group Picks response
    question: Can I hard-delete one Group Picks response?
  - id: getGroupPicksManagement
    intent: Read a Group Picks creator room
    question: How do I see the creator room for a Group Picks experiment?
  - id: deleteGroupPicksExperiment
    intent: Delete a Group Picks room and its responses
    question: Can I hard-delete a Group Picks room and all its responses?
  phrasing_ops: 8
  slug: viewsmeet-com-experiments-api
- baseURL: https://viewsmeet.com/mcp
  baseurl_source: declared
  description: The Mcp API from ViewsMeet — 1 operation(s) for mcp.
  name: ViewsMeet MCP API
  phrasing_intents:
  - id: callViewsMeetMcp
    intent: Call the fourteen-tool MCP stream
    question: How do I call the fourteen-tool MCP stream over HTTP?
  phrasing_ops: 1
  slug: viewsmeet-com-mcp-api
- baseURL: https://viewsmeet.com/mcp
  baseurl_source: declared
  conformant_ops: 0
  description: The Personality API from ViewsMeet — 9 operation(s) for personality.
  name: ViewsMeet Personality API
  phrasing_intents:
  - id: getMiniIpipPersonalityInstrument
    intent: Read the Mini-IPIP personality instrument
    question: What are the 20 statements and five response labels of the Mini-IPIP?
  - id: scoreMiniIpipPersonalityResponses
    intent: Score a Mini-IPIP response vector
    question: How do I get raw factor means from a Mini-IPIP response without storing it?
  - id: getMiniIpipMethodology
    intent: Read the Mini-IPIP scoring methodology
    question: Where are the sources, scoring rules and reliability evidence for the Mini-IPIP?
  - id: createPersonalityPerceptionChallenge
    intent: Create a private personality perception challenge
    question: How do I start a seven-day private challenge where my personality is scored and thrown away?
  - id: getPersonalityPerceptionChallenge
    intent: Read a private perception challenge
    question: How do I read the challenge questions and labels for a private challenge?
  - id: submitPersonalityPerception
    intent: Submit predictions for a perception challenge
    question: How do I predict someone's personality factor scores in a private challenge?
  - id: getPersonalityPerceptionResult
    intent: Read a perception challenge result
    question: How do I read the factor gaps from a perception challenge I submitted?
  - id: deletePersonalityPerceptionResult
    intent: Delete a perception challenge result
    question: How do I hard-delete my perception challenge result?
  phrasing_ops: 11
  slug: viewsmeet-com-personality-api
artifact_total: 18
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://viewsmeet.com/mcp
- group: agent
  href: https://artifacts.apis.io/viewsmeet-com/agentic-access/viewsmeet-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viewsmeet-com-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://viewsmeet.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://viewsmeet.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://viewsmeet.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://viewsmeet.com/developers#quickstart
- group: docs
  title: Agent documentation
  type: Documentation
  url: https://viewsmeet.com/agents
- group: operate
  title: ''
  type: Support
  url: https://viewsmeet.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://viewsmeet.com/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viewsmeet.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viewsmeet.com/privacy
- group: company
  title: ''
  type: About
  url: https://viewsmeet.com/about
- group: docs
  title: Methodology
  type: Documentation
  url: https://viewsmeet.com/methodology
- group: company
  title: ''
  type: Blog
  url: https://viewsmeet.com/research
- group: company
  title: ''
  type: BlogRSS
  url: https://viewsmeet.com/feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://viewsmeet.com/press
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ViewsMeet
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/viewsmeet/
- group: agent
  href: https://artifacts.apis.io/viewsmeet-com/llms/viewsmeet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viewsmeet-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://viewsmeet.com/llms.txt
- group: other
  href: https://artifacts.apis.io/viewsmeet-com/a2a/viewsmeet-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/viewsmeet-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/viewsmeet-com/mcp/viewsmeet-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/viewsmeet-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/viewsmeet-com/mcp/viewsmeet-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/viewsmeet-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/viewsmeet-com/well-known/viewsmeet-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viewsmeet-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/viewsmeet-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skill (provider-hosted)
  type: AgentSkill
  url: https://viewsmeet.com/.well-known/agent-skills/viewsmeet-participation/SKILL.md
- group: design
  href: https://artifacts.apis.io/viewsmeet-com/conformance/viewsmeet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viewsmeet-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/viewsmeet-com/errors/viewsmeet-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viewsmeet-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/viewsmeet-com/lifecycle/viewsmeet-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viewsmeet-com-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://viewsmeet.com/developers#versioning
- group: auth
  href: https://artifacts.apis.io/viewsmeet-com/authentication/viewsmeet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viewsmeet-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/viewsmeet-com/security/viewsmeet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viewsmeet-com-domain-security.yml
- group: design
  href: https://artifacts.apis.io/viewsmeet-com/conventions/viewsmeet-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viewsmeet-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/viewsmeet-com/conventions/viewsmeet-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/viewsmeet-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/viewsmeet-com/changelog/viewsmeet-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viewsmeet-com-changelog.yml
- group: operate
  title: Updates feed (provider-hosted)
  type: ChangeLog
  url: https://viewsmeet.com/feed.xml
- group: design
  href: https://artifacts.apis.io/viewsmeet-com/data-model/viewsmeet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viewsmeet-com-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/viewsmeet-com/plans/viewsmeet-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viewsmeet-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/viewsmeet-com/rate-limits/viewsmeet-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/viewsmeet-com-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/viewsmeet-com/overlays/viewsmeet-com-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viewsmeet-com-overlay.yaml
- group: build
  href: https://artifacts.apis.io/viewsmeet-com/packages/viewsmeet-com-packages.yml
  title: ''
  type: Packages
  url: packages/viewsmeet-com-packages.yml
- group: commercial
  href: https://artifacts.apis.io/viewsmeet-com/terms/viewsmeet-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viewsmeet-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viewsmeet-com/privacy/viewsmeet-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viewsmeet-com-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/viewsmeet-com/deprecation/viewsmeet-com-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/viewsmeet-com-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/viewsmeet-com/eligibility/viewsmeet-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viewsmeet-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/viewsmeet-com/ai-preferences/viewsmeet-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/viewsmeet-com-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://viewsmeet.com/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'ViewsMeet is a free, no-signup choice-and-prediction game and public experiment launched 2026-08-24 on Cloudflare Workers: people answer curated either/or questions, send one private link, and see how well a friend, partner, household or group predicts them, alongside public-domain personality instruments (Mini-IPIP 20, IPIP-50, IPIP-IPC 32, 36QB6) scored statelessly. The same system is opened to explicitly labeled software agents through a 32-operation OpenAPI 3.1 REST contract, a 14-tool remote MCP server listed in the official MCP Registry, an A2A v1.0 agent card, a published Agent Skill, an ARD ai-catalog and llms.txt — all without an account, API key or payment, under a published 30-requests-per-minute RateLimit-Policy.'
finops:
- has_sources: true
  method: derived
  name: ViewsMeet Finops
  primary_unit: request
  service_category: ''
  slug: viewsmeet-com-finops
  template: false
image: https://viewsmeet.com/icon-192.png
layout: provider
mcp_servers:
- description: ''
  name: ViewsMeet MCP Server
  slug: mcp
modified: '2026-09-19'
name: ViewsMeet
nav: Providers
network: true
overview: 'ViewsMeet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent API, Agents API, Assessments API, and 5 more. Tagged areas include Social, Games, Personality Assessment, Surveys & Polls, and Agent-Native.


  The ViewsMeet catalog on APIs.io includes 1 Spectral governance ruleset.


  ViewsMeet''s developer surface includes documentation, getting-started guide, support, pricing, engineering blog, authentication, changelog, and 40 more developer resources.'
plans:
- name: ViewsMeet Plans Pricing
  plan_count: 1
  slug: viewsmeet-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: ViewsMeet Rate Limits
  slug: viewsmeet-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ViewsMeet API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 6
  slug: viewsmeet-com-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.06
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 62.8
    discoverability: 76.7
    operational_transparency: 45.2
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/viewsmeet-com/viewsmeet-com-2026-10-11T132955.png
security:
- kind: authentication
  name: ViewsMeet Authentication
  slug: viewsmeet-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ViewsMeet Domain Security
  slug: viewsmeet-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: viewsmeet-group-picks-room
  slug: viewsmeet-com-group-picks-room
  url: https://artifacts.apis.io/viewsmeet-com/skills/viewsmeet-com-group-picks-room.md
- name: viewsmeet-score-assessment-vector
  slug: viewsmeet-com-score-assessment-vector
  url: https://artifacts.apis.io/viewsmeet-com/skills/viewsmeet-com-score-assessment-vector.md
slug: viewsmeet-com
tags:
- Social
- Games
- Personality Assessment
- Surveys & Polls
- Agent-Native
- MCP
- A2A
- Research
- Psychology
- Consumer
- Cloudflare Workers
website: https://viewsmeet.com/
---
