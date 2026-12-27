---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: three_quarters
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
    pagination_ratio: na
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Polycode Agentic Access
  operation_count: 50
  slug: polycode-co-uk-agentic-access
  summary_line: 50 operations · 24 acting
api_count: 1
apis:
- description: 'Agent2Agent (A2A) surface for marginalia: an agent card served from https://marginalia.polycode.co.uk/.well-known/agent-card.json (protocolVersion 0.3.0, JSONRPC, version 0.2.0) advertising three skil'
  name: marginalia A2A Agent
  slug: marginalia-a2a-agent
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Admin API from Polycode — 3 operation(s) for admin.
  name: Polycode Admin API
  slug: polycode-co-uk-admin-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Budget API from Polycode — 1 operation(s) for budget.
  name: Polycode Budget API
  phrasing_intents:
  - id: getBudget
    intent: Compare today's spend against budget caps
    question: How much have I spent so far this month compared with my budget?
  phrasing_ops: 1
  slug: polycode-co-uk-budget-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Chat API from Polycode — 3 operation(s) for chat.
  name: Polycode Chat API
  phrasing_intents:
  - id: postChat
    intent: Ask a question and get a reply back
    question: How do I ask a question and get a reply back asynchronously?
  - id: postMechanicalCompletion
    intent: Get a mechanical completion like OpenAI
    question: Can I send a chat completion request that looks like the OpenAI API?
  - id: getChatResult
    intent: Poll an async chat task
    question: How do I check whether my async chat task has finished?
  phrasing_ops: 3
  slug: polycode-co-uk-chat-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Diverts API from Polycode — 1 operation(s) for diverts.
  name: Polycode Diverts API
  phrasing_intents:
  - id: getDiverts
    intent: List mechanical auto-diverts and today's avoided-turn ROI
    question: What mechanical auto-diverts are set up on the Reflex graph?
  phrasing_ops: 1
  slug: polycode-co-uk-diverts-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Flag API from Polycode — 1 operation(s) for flag.
  name: Polycode Flag API
  phrasing_intents:
  - id: postFlag
    intent: Flag a memory node for review
    question: How do I report a memory node as inappropriate?
  phrasing_ops: 1
  slug: polycode-co-uk-flag-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Graph API from Polycode — 11 operation(s) for graph.
  name: Polycode Graph API
  phrasing_intents:
  - id: getActivity
    intent: List recent synth turns for a graph
    question: What has the AI synth been turning in my graph recently?
  - id: getSessionHistory
    intent: List a session's turn history
    question: How do I see every turn a visitor had in a session?
  - id: getSessionMeta
    intent: Get a session's introduction and searchability
    question: What introduction did a visitor give in a session?
  - id: getInsights
    intent: Get a graph's latest hourly insights
    question: What are the latest hourly insights for my graph?
  - id: getDailySummary
    intent: Get a graph's daily typed-edge summary
    question: Can I get a markdown prose summary of what my graph typed today?
  - id: getEntities
    intent: List extracted OWL types in a graph
    question: Which OWL classes, object properties and individuals does my graph contain?
  - id: refreshInsights
    intent: Regenerate a graph's insights now
    question: How do I force a graph to regenerate its insights immediately?
  - id: getTurn
    intent: Get one synthetic turn by id
    question: Can I fetch a single turn by its id?
  phrasing_ops: 11
  slug: polycode-co-uk-graph-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Graphs API from Polycode — 8 operation(s) for graphs.
  name: Polycode Graphs API
  phrasing_intents:
  - id: getDefaultGraph
    intent: Get the current default graph id
    question: Which graph id is my default right now?
  - id: listGraphs
    intent: List my memory graphs
    question: Which memory graphs do I have?
  - id: createPrivateGraph
    intent: Create a private graph
    question: How do I create a private graph that is archived from birth?
  - id: setRepo
    intent: Bind a private graph to a source repo
    question: How do I attach a private graph to a source repository?
  - id: clearUserDefault
    intent: Clear my per-user default graph
    question: How do I stop my private graph being my default?
  - id: deletePrivateGraph
    intent: Delete a private graph
    question: How do I delete a private graph I no longer need?
  - id: renamePrivateGraph
    intent: Rename a private graph
    question: How do I rename a private graph?
  - id: setUserDefault
    intent: Set a private graph as my default
    question: How do I make a private graph my login default?
  phrasing_ops: 10
  slug: polycode-co-uk-graphs-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Hooks API from Polycode — 3 operation(s) for hooks.
  name: Polycode Hooks API
  phrasing_intents:
  - id: postGitlabHook
    intent: Receive GitLab webhooks for a graph
    question: How does a GitLab push trigger a supervisor graph?
  - id: postGithubHook
    intent: Receive GitHub webhooks for a graph
    question: How does a GitHub push trigger a supervisor graph?
  - id: postHooksPush
    intent: Collect batched webhook events
    question: Can I send a batch of webhook messages to the generic collector?
  phrasing_ops: 3
  slug: polycode-co-uk-hooks-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Keys API from Polycode — 2 operation(s) for keys.
  name: Polycode Keys API
  phrasing_intents:
  - id: postKeys
    intent: Provision a private graph and mint an API key
    question: How do I get a new API key for a private graph?
  - id: getKeys
    intent: List my private graphs and their API keys
    question: Which private graphs do I have and what metadata is stored against each?
  - id: whoamiKey
    intent: Look up which graph an API key belongs to
    question: Which private graph does this API key resolve to?
  phrasing_ops: 3
  slug: polycode-co-uk-keys-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Me API from Polycode — 1 operation(s) for me.
  name: Polycode Me API
  phrasing_intents:
  - id: setMyDefaultGraph
    intent: Set my default graph
    question: How can I set my default graph in marginalia?
  phrasing_ops: 1
  slug: polycode-co-uk-me-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Openapi.json API from Polycode — 1 operation(s) for openapi.json.
  name: Polycode Openapi.json API
  phrasing_intents:
  - id: getOpenapi
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for the API?
  phrasing_ops: 1
  slug: polycode-co-uk-openapi-json-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Project API from Polycode — 1 operation(s) for project.
  name: Polycode Project API
  phrasing_intents:
  - id: postProjectOp
    intent: Send an operation to a project
    question: How do I send an operation to a shared project graph?
  phrasing_ops: 1
  slug: polycode-co-uk-project-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Projects API from Polycode — 3 operation(s) for projects.
  name: Polycode Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects in a graph
    question: Which projects are in my graph?
  - id: getProjectDetail
    intent: Get a project's file map, log and suggestions
    question: What files does a project contain, and what suggestions exist for it?
  - id: getProjectFile
    intent: Read a file inside a project
    question: How do I read a file inside a project?
  phrasing_ops: 3
  slug: polycode-co-uk-projects-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Sessions API from Polycode — 2 operation(s) for sessions.
  name: Polycode Sessions API
  phrasing_intents:
  - id: getSessionsSearch
    intent: Search session introductions
    question: How do I find sessions by keyword?
  - id: getSessionsLog
    intent: Read the session message log
    question: Can I see the combined visitor and socials messages for a session?
  phrasing_ops: 2
  slug: polycode-co-uk-sessions-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Status API from Polycode — 1 operation(s) for status.
  name: Polycode Status API
  phrasing_intents:
  - id: getStatus
    intent: Get deployment status
    question: Is the service up right now?
  phrasing_ops: 1
  slug: polycode-co-uk-status-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Test API from Polycode — 1 operation(s) for test.
  name: Polycode Test API
  phrasing_intents:
  - id: postTestSeed
    intent: Seed the sandbox with test fixtures
    question: How do I load test data into the sandbox for behaviour testing?
  phrasing_ops: 1
  slug: polycode-co-uk-test-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Usage API from Polycode — 2 operation(s) for usage.
  name: Polycode Usage API
  phrasing_intents:
  - id: getUsage
    intent: Drill down Bedrock usage by scope
    question: How much has the Bedrock model been used by one user or scope?
  - id: getUsageAll
    intent: List every LLM call and web search
    question: What LLM calls and web searches were made in a month?
  phrasing_ops: 2
  slug: polycode-co-uk-usage-api
- baseURL: https://marginalia.polycode.co.uk/api
  baseurl_source: declared
  description: The Visitor API from Polycode — 2 operation(s) for visitor.
  name: Polycode Visitor API
  phrasing_intents:
  - id: getVisitor
    intent: Look up a visitor's pseudonym
    question: What pseudonym was assigned to a visitor?
  - id: postVisitorLabel
    intent: Label a visitor as screened
    question: How do I mark a visitor as screened?
  phrasing_ops: 2
  slug: polycode-co-uk-visitor-api
artifact_total: 30
common:
- group: company
  title: ''
  type: Blog
  url: https://marginalia.polycode.co.uk/blog/
- group: other
  href: https://artifacts.apis.io/polycode-co-uk/capabilities/polycode-co-uk-capability-edges.yml
  title: Polycode Business Capability Map
  type: CapabilityMap
  url: capabilities/polycode-co-uk-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/polycode-co-uk/overlays/polycode-co-uk-marginalia-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/polycode-co-uk-marginalia-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://marginalia.polycode.co.uk/
- group: start
  title: 'developers page (client-rendered: model, deployed commit, Swagger UI at /developers/api)'
  type: DeveloperPortal
  url: https://marginalia.polycode.co.uk/developers
- group: docs
  title: ''
  type: Documentation
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://marginalia.polycode.co.uk/api/openapi.json
- group: start
  title: 'README — Talk to it: the A2A API (curl examples)'
  type: GettingStarted
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/README.md#talk-to-it--the-a2a-api
- group: start
  title: Tier-1 login (Google via Amazon Cognito)
  type: Login
  url: https://marginalia.polycode.co.uk/auth/login
- group: operate
  title: Operator contact (email) — issues, security disclosures, GDPR requests
  type: Support
  url: mailto:antony@polycode.co.uk
- group: commercial
  title: Terms (inline dialog on the chat surface, static HTML)
  type: TermsOfService
  url: https://marginalia.polycode.co.uk/#legal-text-terms
- group: commercial
  title: Privacy (inline dialog on the chat surface, static HTML)
  type: PrivacyPolicy
  url: https://marginalia.polycode.co.uk/#legal-text-privacy
- group: commercial
  title: ETHICS.md — redact-at-ingest privacy policy and visitor rights
  type: PrivacyPolicy
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/_developers/ETHICS.md
- group: commercial
  title: AGPL-3.0-only (code); CC-BY-SA 4.0 (visitor contributions)
  type: License
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/LICENSE
- group: other
  title: ''
  type: OpenSource
  url: https://gitlab.com/polycode-projects/marginalia
- group: build
  title: ''
  type: GitLabRepositories
  url: https://gitlab.com/polycode-projects/marginalia
- group: build
  title: ''
  type: GitLabOrganizations
  url: https://gitlab.com/polycode-projects
- group: operate
  title: NEXT.md — living handover and open items
  type: RoadMap
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/NEXT.md
- group: other
  href: https://artifacts.apis.io/polycode-co-uk/a2a/polycode-co-uk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/polycode-co-uk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/polycode-co-uk/well-known/polycode-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polycode-co-uk-well-known.yml
- group: agent
  href: https://artifacts.apis.io/polycode-co-uk/llms/polycode-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polycode-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/polycode-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/polycode-co-uk/authentication/polycode-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polycode-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/polycode-co-uk/conventions/polycode-co-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polycode-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/polycode-co-uk/errors/polycode-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polycode-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polycode-co-uk/lifecycle/polycode-co-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polycode-co-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polycode-co-uk/conformance/polycode-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polycode-co-uk-conformance.yml
- group: design
  href: https://artifacts.apis.io/polycode-co-uk/data-model/polycode-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polycode-co-uk-data-model.yml
- group: start
  href: https://artifacts.apis.io/polycode-co-uk/sandbox/polycode-co-uk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/polycode-co-uk-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/polycode-co-uk/plans/polycode-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polycode-co-uk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/polycode-co-uk/rate-limits/polycode-co-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polycode-co-uk-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/polycode-co-uk/packages/polycode-co-uk-packages.yml
  title: ''
  type: Packages
  url: packages/polycode-co-uk-packages.yml
- group: build
  href: https://artifacts.apis.io/polycode-co-uk/cli/polycode-co-uk-cli.yml
  title: ''
  type: CLI
  url: cli/polycode-co-uk-cli.yml
- group: agent
  href: https://artifacts.apis.io/polycode-co-uk/agentic-access/polycode-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polycode-co-uk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polycode-co-uk/security/polycode-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polycode-co-uk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/polycode-co-uk/security/polycode-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polycode-co-uk-vulnerability-disclosure.yml
- group: auth
  title: Security disclosures — email channel stated in ETHICS.md ("Issues, security disclosures, GDPR requests")
  type: Security
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/_developers/ETHICS.md
- group: other
  title: UK GDPR access / rectification / erasure by email with the session UUID
  type: DataSubjectRequest
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/_developers/ETHICS.md
- group: other
  title: AI-system disclaimer shown before the first message (model, region, operator)
  type: AITransparency
  url: https://marginalia.polycode.co.uk/
- group: other
  title: Flag this memory (dialog + POST /api/flag) — operator review flow
  type: NoticeAndAction
  url: https://marginalia.polycode.co.uk/
- group: other
  title: Hosting/inference region statement (Amazon Bedrock, eu-west-2)
  type: DataResidency
  url: https://gitlab.com/polycode-projects/marginalia/-/blob/main/README.md#operating
- group: other
  href: https://artifacts.apis.io/polycode-co-uk/privacy/polycode-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polycode-co-uk-privacy-policy.yml
created: '2026-09-19'
description: 'Polycode Limited is a UK information-technology consultancy (Companies House 10172940, Leeds, incorporated 2016) that operates marginalia, a small public chat experiment built on a shared, provenance-tracked memory graph: a language model synthesises conversations into an OWL-typed graph and questions are answered by narrowing that graph with SPARQL. marginalia publishes a public REST API (OpenAPI 3.0.3, 50 operations at https://marginalia.polycode.co.uk/api — async chat with task polling, session search and history, insights, projects, usage and budget, key-authed private graphs; no key for reads and chat), an A2A 0.3.0 agent card at /.well-known/agent-card.json with a live JSON-RPC endpoint (message/send, message/stream, tasks/get) advertising chat, recall-memory and research-projects skills, an OpenAI-shaped zero-token completion shim, a first-party CLI and the AGPL-3.0 source on GitLab. Visitor contributions are PII-redacted at ingest and republished under CC-BY-SA 4.0;
  a volatile flag keeps a turn out of shared memory. The corporate apex polycode.co.uk did not resolve when profiled; the product host is the live web presence.'
finops:
- has_sources: true
  method: derived
  name: Polycode Finops
  primary_unit: ''
  service_category: ''
  slug: polycode-co-uk-finops
  template: true
image: https://marginalia.polycode.co.uk/favicon.svg
layout: provider
modified: '2026-10-06'
name: Polycode
nav: Providers
network: true
overview: 'Polycode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Admin API, Budget API, Chat API, and 16 more. Tagged areas include Chat, Memory, Agents, A2A, and Knowledge Graph.


  The Polycode catalog on APIs.io includes 1 Spectral governance ruleset.


  Polycode''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 35 more developer resources.'
plans:
- name: Polycode Plans Pricing
  plan_count: 0
  slug: polycode-co-uk-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Polycode Rate Limits
  slug: polycode-co-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Polycode API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: polycode-co-uk-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.75
      facet: regulatory
      mean: 15.1
      score: 40.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.77
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 65.7
    discoverability: 66.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polycode-co-uk/polycode-co-uk-2026-10-11T112655.png
security:
- kind: authentication
  name: Polycode Authentication
  slug: polycode-co-uk-authentication
  summary_line: none/apiKey/openIdConnect/hmac · 4 schemes
- kind: domain-security
  name: Polycode Domain Security
  slug: polycode-co-uk-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Polycode Vulnerability Disclosure
  slug: polycode-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Chat with the marginalia memory graph
  slug: polycode-co-uk-chat-with-the-graph
  url: https://artifacts.apis.io/polycode-co-uk/skills/polycode-co-uk-chat-with-the-graph.md
- name: Recall marginalia's memory
  slug: polycode-co-uk-recall-memory
  url: https://artifacts.apis.io/polycode-co-uk/skills/polycode-co-uk-recall-memory.md
- name: Follow marginalia's research projects
  slug: polycode-co-uk-research-projects
  url: https://artifacts.apis.io/polycode-co-uk/skills/polycode-co-uk-research-projects.md
slug: polycode-co-uk
tags:
- Chat
- Memory
- Agents
- A2A
- Knowledge Graph
- Research
- Artificial Intelligence
- Open Source
- Consulting
- United Kingdom
website: https://marginalia.polycode.co.uk/
---
