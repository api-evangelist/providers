---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: indieml-app Agentic Access
  operation_count: 4
  slug: indieml-app-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- description: The Keys API from indieml-app — 1 operation(s) for keys.
  name: indieml-app Keys API
  phrasing_intents:
  - id: generate_key_v1_keys_generate_post
    intent: Generate a substance evaluation key
    question: How do I get a key to evaluate text for substance and depth?
  phrasing_ops: 1
  slug: indieml-app-keys-api
- description: The Score API from indieml-app — 3 operation(s) for score.
  name: indieml-app Score API
  phrasing_intents:
  - id: score_text_v1_score_substance_post
    intent: Score a single text for substance
    question: How do I get a substance score for one piece of text?
  - id: score_text_batch_v1_score_substance_batch_post
    intent: Score text for substance and depth
    question: Can I batch-score a list of text entries for substance?
  - id: score_demo_v1_score_demo_post
    intent: Score a demo text for substance
    question: How do I score a demo text for substance?
  phrasing_ops: 3
  slug: indieml-app-score-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/indieml-app/capabilities/indieml-app-capability-edges.yml
  title: indieml-app Business Capability Map
  type: CapabilityMap
  url: capabilities/indieml-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/indieml-app/agentic-access/indieml-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indieml-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/indieml-app/plans/indieml-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indieml-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/indieml-app/rules/indieml-app-rules.yml
  title: ''
  type: Spectral
  url: rules/indieml-app-rules.yml
- group: design
  href: https://artifacts.apis.io/indieml-app/json-ld/indieml-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indieml-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/indieml-app/vocabulary/indieml-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indieml-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/indieml-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/indieml-app/data-model/indieml-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indieml-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/indieml-app/authentication/indieml-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indieml-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/indieml-app/errors/indieml-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indieml-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indieml-app/conformance/indieml-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indieml-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indieml-app/llms/indieml-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indieml-app-llms.txt
- group: other
  href: https://artifacts.apis.io/indieml-app/hosts/indieml-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indieml-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/indieml-app/packages/indieml-app-packages.yml
  title: ''
  type: SDKs
  url: packages/indieml-app-packages.yml
- group: build
  href: https://artifacts.apis.io/indieml-app/packages/indieml-app-packages.yml
  title: ''
  type: Packages
  url: packages/indieml-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/indieml-app/security/indieml-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indieml-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indieml.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://indieml.app/docs
- group: docs
  title: ''
  type: Documentation
  url: https://indieml.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://indieml.app/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://indieml.app/#pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ezchx/indieml
created: '2026-10-30'
description: IndieML provides the Substance API, a high‑speed, transformer‑based service that evaluates digital text for substance, depth, and clarity in under 25 ms. Designed for high‑volume pipelines, it filters content without semantic bias, offering free and paid plans, SDKs for Python and Node.js, and integrations with LangChain, Salesforce, and Zendesk. The API runs on an asynchronous FastAPI backend with INT8‑quantized ONNX models, ensuring low latency and privacy by never storing user text.
image: https://indieml.app/images/final-logo.svg
json_schemas:
- name: KeyRequest
  property_count: 1
  slug: indieml-app-key-request
- name: ScoreBatchRequest
  property_count: 1
  slug: indieml-app-score-batch-request
- name: ScoreBatchResponse
  property_count: 1
  slug: indieml-app-score-batch-response
- name: ScoreRequest
  property_count: 1
  slug: indieml-app-score-request
- name: ScoreResponse
  property_count: 1
  slug: indieml-app-score-response
jsonld:
- class_count: 8
  name: Indieml App Context
  property_count: 13
  slug: indieml-app-context
layout: provider
modified: '2026-10-30'
name: indieml-app
nav: Providers
network: true
overview: 'indieml-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Keys API and Score API. Tagged areas include Artificial Intelligence, Natural Language Processing, Text Analysis, and Machine Learning.


  The indieml-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  indieml-app''s developer surface includes authentication, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: indieml-app Plans Pricing
  plan_count: 4
  slug: indieml-app-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: indieml-app Rate Limits
  slug: indieml-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: indieml-app API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: indieml-app-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.67
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 60.8
    developer_ergonomics: 50.5
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/indieml-app/indieml-app-2026-11-03T133738.png
security:
- kind: authentication
  name: indieml-app Authentication
  slug: indieml-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: indieml-app Domain Security
  slug: indieml-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: score-text
  slug: score-text
  url: https://artifacts.apis.io/indieml-app/skills/score-text.md
slug: indieml-app
tags:
- Artificial Intelligence
- Natural Language Processing
- Text Analysis
- Machine Learning
website: https://indieml.app/
---
