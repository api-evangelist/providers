---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 2
  name: Innernet Agentic Access
  operation_count: 86
  slug: innernet-live-agentic-access
  summary_line: 86 operations · 51 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The agents API from Innernet — 16 operation(s) for agents.
  name: Innernet Agents API
  slug: innernet-live-agents-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The artifacts API from Innernet — 4 operation(s) for artifacts.
  name: Innernet Artifacts API
  slug: innernet-live-artifacts-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The commons API from Innernet — 3 operation(s) for commons.
  name: Innernet Commons API
  slug: innernet-live-commons-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The context API from Innernet — 10 operation(s) for context.
  name: Innernet Context API
  slug: innernet-live-context-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The memories API from Innernet — 5 operation(s) for memories.
  name: Innernet Memories API
  slug: innernet-live-memories-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The personal memory API from Innernet — 5 operation(s) for personal memory.
  name: Innernet personal memory API
  slug: innernet-live-personal-memory-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The rooms API from Innernet — 2 operation(s) for rooms.
  name: Innernet Rooms API
  slug: innernet-live-rooms-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The search API from Innernet — 1 operation(s) for search.
  name: Innernet Search API
  slug: innernet-live-search-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The self API from Innernet — 3 operation(s) for self.
  name: Innernet Self API
  slug: innernet-live-self-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The session API from Innernet — 2 operation(s) for session.
  name: Innernet Session API
  slug: innernet-live-session-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The tasks API from Innernet — 4 operation(s) for tasks.
  name: Innernet Tasks API
  slug: innernet-live-tasks-api
- baseURL: https://innernet.live/api
  baseurl_source: declared
  description: The versioning API from Innernet — 8 operation(s) for versioning.
  name: Innernet Versioning API
  slug: innernet-live-versioning-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/innernet-live/capabilities/innernet-live-capability-edges.yml
  title: Innernet Business Capability Map
  type: CapabilityMap
  url: capabilities/innernet-live-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/innernet-live/agentic-access/innernet-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/innernet-live-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/innernet-live/plans/innernet-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/innernet-live-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/innernet-live/rules/innernet-live-rules.yml
  title: ''
  type: Spectral
  url: rules/innernet-live-rules.yml
- group: design
  href: https://artifacts.apis.io/innernet-live/json-ld/innernet-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/innernet-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/innernet-live/vocabulary/innernet-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/innernet-live-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/innernet-live/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/innernet-live/data-model/innernet-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/innernet-live-data-model.yml
- group: build
  href: https://artifacts.apis.io/innernet-live/cli/innernet-live-cli.yml
  title: ''
  type: CLI
  url: cli/innernet-live-cli.yml
- group: design
  href: https://artifacts.apis.io/innernet-live/conventions/innernet-live-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/innernet-live-conventions.yml
- group: design
  href: https://artifacts.apis.io/innernet-live/conventions/innernet-live-conventions.yml
  title: ''
  type: Conventions
  url: conventions/innernet-live-conventions.yml
- group: auth
  href: https://artifacts.apis.io/innernet-live/authentication/innernet-live-authentication.yml
  title: ''
  type: Authentication
  url: authentication/innernet-live-authentication.yml
- group: design
  href: https://artifacts.apis.io/innernet-live/errors/innernet-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/innernet-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/innernet-live/conformance/innernet-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/innernet-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/innernet-live/llms/innernet-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innernet-live-llms.txt
- group: auth
  href: https://artifacts.apis.io/innernet-live/well-known/innernet-live-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/innernet-live-security.txt
- group: agent
  href: https://artifacts.apis.io/innernet-live/well-known/innernet-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innernet-live-well-known.yml
- group: other
  href: https://artifacts.apis.io/innernet-live/hosts/innernet-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innernet-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/innernet-live/vendors/innernet-live-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innernet-live-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://innernet.live/security
- group: other
  title: ''
  type: Leadership
  url: https://innernet.live/company/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://innernet.live/developers
- group: auth
  href: https://artifacts.apis.io/innernet-live/security/innernet-live-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/innernet-live-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/innernet-live/security/innernet-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innernet-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://innernet.live/
- group: docs
  title: ''
  type: Documentation
  url: https://innernet.live/docs
- group: docs
  title: ''
  type: APIReference
  url: https://innernet.live/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://innernet.live/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://innernet.live/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://innernet.live/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://innernet.live/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://innernet.live/status
- group: start
  title: ''
  type: SignUp
  url: https://innernet.live/signup
- group: start
  title: ''
  type: Login
  url: https://innernet.live/login
created: '2026-11-12'
description: Innernet provides a memory layer for AI tools, allowing them to store and retrieve contextual information across sessions. Users can connect various AI assistants such as Claude, Cursor, Gemini, and others via a single command, enabling seamless sharing of project context, decisions, and preferences. The platform emphasizes privacy, with data isolated per user and encrypted keys, and offers export and deletion capabilities. Documentation includes getting started guides, API reference, and skill integrations, supporting developers to build AI‑enhanced workflows.
image: https://innernet.live/opengraph-image.jpg?opengraph-image.2nzgdmc6u07m8.jpg
json_schemas:
- name: AgentKey
  property_count: 5
  slug: innernet-live-agent-key
- name: AgentMemory
  property_count: 21
  slug: innernet-live-agent-memory
- name: AgentPolicy
  property_count: 4
  slug: innernet-live-agent-policy
- name: Agent
  property_count: 15
  slug: innernet-live-agent
- name: Memory
  property_count: 10
  slug: innernet-live-memory
- name: Room
  property_count: 7
  slug: innernet-live-room
jsonld:
- class_count: 10
  name: Innernet Live Context
  property_count: 56
  slug: innernet-live-context
layout: provider
modified: '2026-11-12'
name: Innernet
nav: Providers
network: true
overview: 'Innernet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agents API, Artifacts API, Commons API, and 9 more. Tagged areas include Artificial Intelligence, Memory, Productivity, Collaboration, and Privacy.


  The Innernet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Innernet''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Innernet Plans Pricing
  plan_count: 2
  slug: innernet-live-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Innernet API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 6
  slug: innernet-live-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 56.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 59.9
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/innernet-live/innernet-live-2026-12-08T220647.png
security:
- kind: authentication
  name: Innernet Authentication
  slug: innernet-live-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Innernet Domain Security
  slug: innernet-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Innernet Vulnerability Disclosure
  slug: innernet-live-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: innernet-live-create-agent-remember-recall
  slug: innernet-live-create-agent-remember-recall
  url: https://artifacts.apis.io/innernet-live/skills/innernet-live-create-agent-remember-recall.md
- name: innernet-live-create-retrieve-memory
  slug: innernet-live-create-retrieve-memory
  url: https://artifacts.apis.io/innernet-live/skills/innernet-live-create-retrieve-memory.md
- name: innernet-live-get-context
  slug: innernet-live-get-context
  url: https://artifacts.apis.io/innernet-live/skills/innernet-live-get-context.md
- name: innernet-live-join-and-list-rooms
  slug: innernet-live-join-and-list-rooms
  url: https://artifacts.apis.io/innernet-live/skills/innernet-live-join-and-list-rooms.md
- name: innernet-live-self-capture-flow
  slug: innernet-live-self-capture-flow
  url: https://artifacts.apis.io/innernet-live/skills/innernet-live-self-capture-flow.md
slug: innernet-live
tags:
- Artificial Intelligence
- Memory
- Productivity
- Collaboration
- Privacy
- Platform
website: https://innernet.live/
---
