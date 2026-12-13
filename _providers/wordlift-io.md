---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: WordLift Agentic Access
  operation_count: 42
  slug: wordlift-io-agentic-access
  summary_line: 42 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Generation completions.
  name: WordLift Content Generation Completion API
  slug: wordlift-io-content-generation-completion-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: List fields from graphql query.
  name: WordLift Content Generation Fields API
  slug: wordlift-io-content-generation-fields-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: List the available linguistic models.
  name: WordLift Content Generation Models API
  slug: wordlift-io-content-generation-models-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage Presets
  name: WordLift Content Generation Presets API
  slug: wordlift-io-content-generation-presets-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage content generation records.
  name: WordLift Content Generation Records API
  slug: wordlift-io-content-generation-records-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Export Content Generation Records in text/csv format.
  name: WordLift Content Generation Records Export API
  slug: wordlift-io-content-generation-records-export-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Render the given prompt template.
  name: WordLift Content Generation Renders API
  slug: wordlift-io-content-generation-renders-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage content generation stats.
  name: WordLift Content Generation Stats API
  slug: wordlift-io-content-generation-stats-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage content generation syncs.
  name: WordLift Content Generation Syncs API
  slug: wordlift-io-content-generation-syncs-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Word biases connected to prompts.
  name: WordLift Content Generation Word biases API
  slug: wordlift-io-content-generation-word-biases-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Content Generation projects.
  name: WordLift Content Generations API
  slug: wordlift-io-content-generations-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Q&A Sets Smart Content generations.
  name: WordLift Question and Answer Sets API
  slug: wordlift-io-question-and-answer-sets-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Q&A resources.
  name: WordLift Questions and Answers API
  slug: wordlift-io-questions-and-answers-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Manage validation rules for Generative AI projects.
  name: WordLift Rules API
  slug: wordlift-io-rules-api
- baseURL: https://api.wordlift.io
  baseurl_source: declared
  description: Operations on Smart Content projects.
  name: WordLift Smart Contents API
  slug: wordlift-io-smartcontents-api
artifact_total: 32
asyncapis:
- description: ''
  name: Wordlift Io Webhooks
  slug: wordlift-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/wordlift-io/capabilities/wordlift-io-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/wordlift-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wordlift-io/agentic-access/wordlift-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wordlift-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wordlift-io/plans/wordlift-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordlift-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/rules/wordlift-io-rules.yml
  title: ''
  type: Spectral
  url: rules/wordlift-io-rules.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/json-ld/wordlift-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wordlift-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/wordlift-io/vocabulary/wordlift-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wordlift-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wordlift-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/asyncapi/wordlift-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wordlift-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/data-model/wordlift-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wordlift-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/errors/wordlift-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wordlift-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wordlift-io/conformance/wordlift-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordlift-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wordlift-io/llms/wordlift-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordlift-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/wordlift-io/well-known/wordlift-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wordlift-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wordlift-io/hosts/wordlift-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordlift-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wordlift-io/vendors/wordlift-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wordlift-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wordlift.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.wordlift.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wordlift.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://wordlift.io/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://wordlift.io/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wordlift
- group: company
  title: ''
  type: Blog
  url: https://wordlift.io/blog/en
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wordlift.io/agent-wordlift/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wordlift.io/
- group: auth
  href: https://artifacts.apis.io/wordlift-io/scopes/wordlift-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wordlift-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wordlift-io/authentication/wordlift-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordlift-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wordlift-io/security/wordlift-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordlift-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordlift.io/
created: '2026-11-28'
description: WordLift provides AI‑powered SEO solutions that help businesses improve visibility, engage customers, and transform data into actionable insights. Their platform offers tools for semantic knowledge graphs, entity resolution, content optimization, and AI readiness monitoring, serving sectors such as e‑commerce, travel, legal services, and media. WordLift’s services include visibility solutions, product performance, AI agents, intelligence services, and a suite of free AI SEO tools, all aimed at enhancing digital presence across search platforms.
image: https://wordlift.io/wp-content/uploads/2024/09/feat-image-gen-01-fig.png
json_schemas:
- name: ContentGenerationRequest
  property_count: 12
  slug: wordlift-io-content-generation-request
- name: ContentGeneration
  property_count: 16
  slug: wordlift-io-content-generation
- name: QuestionAndAnswerSet
  property_count: 8
  slug: wordlift-io-question-and-answer-set
- name: Record
  property_count: 14
  slug: wordlift-io-record
- name: RuleRequest
  property_count: 15
  slug: wordlift-io-rule-request
- name: Rule
  property_count: 18
  slug: wordlift-io-rule
jsonld:
- class_count: 40
  name: Wordlift Io Context
  property_count: 84
  slug: wordlift-io-context
layout: provider
modified: '2026-11-28'
name: WordLift
nav: Providers
network: true
overview: 'WordLift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Content Generation Completion API, Content Generation Fields API, Content Generation Models API, and 12 more. Tagged areas include Artificial Intelligence, SEO, Semantic Web, Knowledge Graph, and Content Optimization.


  The WordLift catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WordLift''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, authentication, and 22 more developer resources.'
plans:
- name: WordLift Plans Pricing
  plan_count: 3
  slug: wordlift-io-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: WordLift API Rules
  rule_count: 70
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 14
  slug: wordlift-io-rules
scopes:
- name: WordLift Scopes
  scope_count: 1
  slug: wordlift-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.01
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WordLift Authentication
  slug: wordlift-io-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: WordLift Domain Security
  slug: wordlift-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: wordlift-io-list-content-fields
  slug: wordlift-io-list-content-fields
- name: wordlift-io-manage-question-and-answer-sets
  slug: wordlift-io-manage-question-and-answer-sets
- name: wordlift-io-manage-questions-and-answers
  slug: wordlift-io-manage-questions-and-answers
slug: wordlift-io
tags:
- Artificial Intelligence
- SEO
- Semantic Web
- Knowledge Graph
- Content Optimization
- Company
website: https://wordlift.io/
---
