---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Hamming AI Agentic Access
  operation_count: 16
  slug: hamming-ai-agentic-access
  summary_line: 16 operations · 11 acting
api_count: 1
apis:
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Manage datasets of test cases and scenarios.
  name: Hamming AI Datasets API
  slug: hamming-ai-datasets-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Create and run experiments and experiment items.
  name: Hamming AI Experiments API
  slug: hamming-ai-experiments-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Ingest traces, logs, and production call logs.
  name: Hamming AI Monitoring API
  slug: hamming-ai-monitoring-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: List and fetch versioned prompts from the registry.
  name: Hamming AI Prompts API
  slug: hamming-ai-prompts-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Register custom scoring functions.
  name: Hamming AI Scoring API
  slug: hamming-ai-scoring-api
- baseURL: https://app.hamming.ai/api/rest
  baseurl_source: declared
  description: Run voice agents against datasets and retrieve experiment calls.
  name: Hamming AI Voice Testing API
  slug: hamming-ai-voice-testing-api
artifact_total: 43
collections:
- collection_type: open
  name: Hamming AI REST Datasets API
  slug: open-hamming-ai-datasets-api
- collection_type: open
  name: Hamming AI REST Datasets Experiments API
  slug: open-hamming-ai-experiments-api
- collection_type: open
  name: Hamming AI REST Datasets Monitoring API
  slug: open-hamming-ai-monitoring-api
- collection_type: open
  name: Hamming AI REST Datasets Prompts API
  slug: open-hamming-ai-prompts-api
- collection_type: open
  name: Hamming AI REST Datasets Scoring API
  slug: open-hamming-ai-scoring-api
- collection_type: open
  name: Hamming AI REST Datasets Voice Testing API
  slug: open-hamming-ai-voice-testing-api
- collection_type: open
  name: Hamming AI REST API
  slug: open-hamming-ai
common:
- group: design
  href: https://artifacts.apis.io/hamming-ai/rules/hamming-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hamming-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hamming-ai/json-ld/hamming-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hamming-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hamming-ai/vocabulary/hamming-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hamming-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hamming-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hamming-ai/data-model/hamming-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hamming-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hamming-ai/security/hamming-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hamming-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hamming-ai/errors/hamming-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hamming-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hamming-ai/conformance/hamming-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hamming-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hamming-ai/llms/hamming-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hamming-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hamming-ai/well-known/hamming-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hamming-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hamming-ai/hosts/hamming-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hamming-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hamming-ai/vendors/hamming-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hamming-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://hamming.ai/glossary/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hamming.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hamming.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hamming.ai/privacy
- group: auth
  href: https://artifacts.apis.io/hamming-ai/security/hamming-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hamming-ai-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://hamming.ai/blog
- group: other
  href: https://artifacts.apis.io/hamming-ai/capabilities/hamming-ai-capability-edges.yml
  title: Hamming AI Business Capability Map
  type: CapabilityMap
  url: capabilities/hamming-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hamming-ai/agentic-access/hamming-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hamming-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hamming-ai/security/hamming-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hamming-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hamming-ai/authentication/hamming-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hamming-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HammingHQ
- group: company
  title: ''
  type: Website
  url: https://hamming.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hamming.ai
- group: commercial
  href: https://artifacts.apis.io/hamming-ai/plans/hamming-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hamming-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hamming-ai/rate-limits/hamming-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hamming-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hamming-ai/finops/hamming-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/hamming-ai-finops.yml
created: '2026-06-21'
description: Hamming AI is a testing, evaluation, and observability platform for voice and LLM AI agents. Its REST API runs experiments and voice/call test runs against your agents, manages datasets, registers custom scorers and evaluations, and ingests traces, logs, and production call logs for monitoring. A prompt optimizer and registry round out the platform.
finops:
- has_sources: true
  method: generated
  name: Hamming AI Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: hamming-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hamming-ai.png
json_schemas:
- name: CallLogRequest
  property_count: 0
  slug: hamming-ai-call-log-request
- name: CreateDatasetRequest
  property_count: 2
  slug: hamming-ai-create-dataset-request
- name: CreateExperimentRequest
  property_count: 4
  slug: hamming-ai-create-experiment-request
- name: CreateLivekitRoomsRequest
  property_count: 2
  slug: hamming-ai-create-livekit-rooms-request
- name: CreateLivekitRoomsResponse
  property_count: 2
  slug: hamming-ai-create-livekit-rooms-response
- name: Dataset
  property_count: 3
  slug: hamming-ai-dataset
- name: DatasetWithItems
  property_count: 4
  slug: hamming-ai-dataset-with-items
- name: EndExperimentItemRequest
  property_count: 3
  slug: hamming-ai-end-experiment-item-request
- name: ExperimentItem
  property_count: 6
  slug: hamming-ai-experiment-item
- name: Experiment
  property_count: 5
  slug: hamming-ai-experiment
- name: IngestLogsRequest
  property_count: 1
  slug: hamming-ai-ingest-logs-request
- name: IngestTracesRequest
  property_count: 1
  slug: hamming-ai-ingest-traces-request
- name: Prompt
  property_count: 4
  slug: hamming-ai-prompt
- name: RegisterScoringFunctionsRequest
  property_count: 1
  slug: hamming-ai-register-scoring-functions-request
- name: RunVoiceAgentRequest
  property_count: 2
  slug: hamming-ai-run-voice-agent-request
- name: RunVoiceAgentResponse
  property_count: 1
  slug: hamming-ai-run-voice-agent-response
- name: StartExperimentItemRequest
  property_count: 3
  slug: hamming-ai-start-experiment-item-request
- name: UpdateExperimentRequest
  property_count: 1
  slug: hamming-ai-update-experiment-request
- name: VoiceCall
  property_count: 5
  slug: hamming-ai-voice-call
jsonld:
- class_count: 19
  name: Hamming Ai Context
  property_count: 29
  slug: hamming-ai-context
layout: provider
modified: '2026-10-06'
name: Hamming AI
nav: Providers
network: true
overview: 'Hamming AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Datasets API, Experiments API, Monitoring API, and 3 more. Tagged areas include Artificial Intelligence, Voice Agents, LLM, Testing, and Evaluation.


  The Hamming AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hamming AI''s developer surface includes engineering blog, authentication, documentation, and 25 more developer resources.'
plans:
- name: Hamming AI Plans Pricing
  plan_count: 2
  slug: hamming-ai-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Hamming AI Rate Limits
  slug: hamming-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Hamming AI API Rules
  rule_count: 68
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 3
  slug: hamming-ai-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 17.9
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.4
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 16.9
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hamming-ai/hamming-ai-2026-07-25T220600.png
security:
- kind: authentication
  name: Hamming AI Authentication
  slug: hamming-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hamming AI Domain Security
  slug: hamming-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hamming AI Vulnerability Disclosure
  slug: hamming-ai-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: hamming-ai-create-and-retrieve-dataset
  slug: hamming-ai-create-and-retrieve-dataset
  url: https://artifacts.apis.io/hamming-ai/skills/hamming-ai-create-and-retrieve-dataset.md
- name: hamming-ai-experiment-workflow
  slug: hamming-ai-experiment-workflow
  url: https://artifacts.apis.io/hamming-ai/skills/hamming-ai-experiment-workflow.md
slug: hamming-ai
tags:
- Artificial Intelligence
- Voice Agents
- LLM
- Testing
- Evaluation
- Observability
website: https://hamming.ai/
---
