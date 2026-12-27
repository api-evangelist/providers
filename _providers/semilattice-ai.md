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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Semilattice Agentic Access
  operation_count: 26
  slug: semilattice-ai-agentic-access
  summary_line: 26 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.semilattice.ai
  baseurl_source: declared
  description: Your context is the background on your company or product that every simulation is planned against.
  name: Semilattice Context API
  slug: semilattice-ai-context-api
- baseURL: https://api.semilattice.ai
  baseurl_source: declared
  description: A project groups the simulations about one piece of work, split into rounds.
  name: Semilattice Projects API
  slug: semilattice-ai-projects-api
- baseURL: https://api.semilattice.ai
  baseurl_source: declared
  description: 'A round is one version of what you are testing: the document, page or file it tests, its simulations, and one synthesis across them.'
  name: Semilattice Rounds API
  slug: semilattice-ai-rounds-api
- baseURL: https://api.semilattice.ai
  baseurl_source: declared
  description: The goals each kind of simulation offers, and what each goal needs from you.
  name: Semilattice Simulation Schema API
  slug: semilattice-ai-simulation-schema-api
- baseURL: https://api.semilattice.ai
  baseurl_source: declared
  description: A simulation asks one or more user models questions (User Research) or sends their simulated users through a page or a flow (User Journey). It is planned first, then run once you have checked the plan
  name: Semilattice Simulations API
  slug: semilattice-ai-simulations-api
- baseURL: https://api.semilattice.ai
  baseurl_source: declared
  description: A user model is a simulated version of a specific group of people, built from real human data. Every simulation runs against one or more. A segment is a user model cut from another by its simulated us
  name: Semilattice User Models API
  slug: semilattice-ai-user-models-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/semilattice-ai/well-known/semilattice-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/semilattice-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/semilattice-ai/agentic-access/semilattice-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semilattice-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/semilattice-ai/rules/semilattice-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/semilattice-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/semilattice-ai/json-ld/semilattice-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/semilattice-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/semilattice-ai/vocabulary/semilattice-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/semilattice-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/semilattice-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/semilattice-ai/data-model/semilattice-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/semilattice-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/semilattice-ai/changelog/semilattice-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/semilattice-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/semilattice-ai/errors/semilattice-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/semilattice-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/semilattice-ai/conformance/semilattice-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semilattice-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/semilattice-ai/llms/semilattice-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semilattice-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/semilattice-ai/a2a/semilattice-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/semilattice-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/semilattice-ai/hosts/semilattice-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/semilattice-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://semilattice.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://semilattice.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://semilattice.ai/press/times-radio-2026-08-15.mp3
- group: start
  title: ''
  type: Login
  url: https://semilattice.ai/auth/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/semilattice-research
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.semilattice.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://semilattice.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.semilattice.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/semilattice-ai/authentication/semilattice-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/semilattice-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/semilattice-ai/security/semilattice-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semilattice-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semilattice.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://app.semilattice.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://semilattice.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://semilattice.ai/about
created: '2026-11-24'
description: Semilattice provides a user simulation layer for agentic work, enabling agents to receive accurate human-like feedback quickly. Leveraging state-of-the-art models trained on real human data, it helps developers integrate realistic user interactions into their AI systems, advancing productivity and societal impact.
image: https://semilattice.ai/static/og-image.png
json_schemas:
- name: AttachArtefactBody
  property_count: 3
  slug: semilattice-ai-attach-artefact-body
- name: CreateProjectBody
  property_count: 2
  slug: semilattice-ai-create-project-body
- name: CreateSegmentBody
  property_count: 3
  slug: semilattice-ai-create-segment-body
- name: CreateSimulationBody
  property_count: 9
  slug: semilattice-ai-create-simulation-body
- name: EditSegmentBody
  property_count: 3
  slug: semilattice-ai-edit-segment-body
- name: UpdatePlanBody
  property_count: 7
  slug: semilattice-ai-update-plan-body
jsonld:
- class_count: 19
  name: Semilattice Ai Context
  property_count: 41
  slug: semilattice-ai-context
layout: provider
modified: '2026-11-24'
name: Semilattice
nav: Providers
network: true
overview: 'Semilattice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Context API, Projects API, Rounds API, and 3 more. Tagged areas include Artificial Intelligence, Simulation, Agents, User Feedback, and Platform.


  The Semilattice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Semilattice''s developer surface includes changelog, engineering blog, API reference, authentication, documentation, pricing, getting-started guide, and 20 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Semilattice API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: semilattice-ai-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.9
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Semilattice Authentication
  slug: semilattice-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Semilattice Domain Security
  slug: semilattice-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: semilattice-ai-create-and-retrieve-context
  slug: semilattice-ai-create-and-retrieve-context
  url: https://artifacts.apis.io/semilattice-ai/skills/semilattice-ai-create-and-retrieve-context.md
- name: semilattice-ai-create-and-retrieve-project
  slug: semilattice-ai-create-and-retrieve-project
  url: https://artifacts.apis.io/semilattice-ai/skills/semilattice-ai-create-and-retrieve-project.md
- name: semilattice-ai-start-round-workflow
  slug: semilattice-ai-start-round-workflow
  url: https://artifacts.apis.io/semilattice-ai/skills/semilattice-ai-start-round-workflow.md
slug: semilattice-ai
tags:
- Artificial Intelligence
- Simulation
- Agents
- User Feedback
- Platform
website: https://semilattice.ai/
---
