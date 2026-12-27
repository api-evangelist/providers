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
    cli: half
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Talc Agentic Access
  operation_count: 12
  slug: talc-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.talc.ai
  baseurl_source: declared
  description: The Dataset API from Talc, for dataset.
  name: Talc Dataset API
  slug: talc-dataset-api
- baseURL: https://api.talc.ai
  baseurl_source: declared
  description: The Evals API from Talc, for evals.
  name: Talc Evals API
  slug: talc-evals-api
- baseURL: https://api.talc.ai
  baseurl_source: declared
  description: The Kb API from Talc, for kb.
  name: Talc Kb API
  slug: talc-kb-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/talc/agentic-access/talc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/talc/rules/talc-rules.yml
  title: ''
  type: Spectral
  url: rules/talc-rules.yml
- group: design
  href: https://artifacts.apis.io/talc/json-ld/talc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/talc-context.jsonld
- group: design
  href: https://artifacts.apis.io/talc/vocabulary/talc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/talc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/talc/data-model/talc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talc-data-model.yml
- group: build
  href: https://artifacts.apis.io/talc/cli/talc-cli.yml
  title: ''
  type: CLI
  url: cli/talc-cli.yml
- group: design
  href: https://artifacts.apis.io/talc/conventions/talc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/talc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/talc/authentication/talc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talc-authentication.yml
- group: design
  href: https://artifacts.apis.io/talc/lifecycle/talc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/talc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/talc/errors/talc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talc/conformance/talc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talc-conformance.yml
- group: other
  href: https://artifacts.apis.io/talc/overlays/talc-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talc-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/talc/hosts/talc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/talc-hosts.yml
- group: other
  href: https://artifacts.apis.io/talc/vendors/talc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/talc-vendors.yml
- group: build
  href: https://artifacts.apis.io/talc/packages/talc-packages.yml
  title: ''
  type: SDKs
  url: packages/talc-packages.yml
- group: build
  href: https://artifacts.apis.io/talc/packages/talc-packages.yml
  title: ''
  type: Packages
  url: packages/talc-packages.yml
- group: auth
  href: https://artifacts.apis.io/talc/security/talc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talc.ai
- group: company
  title: ''
  type: Blog
  url: https://talc.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Talc-AI
- group: docs
  title: ''
  type: Documentation
  url: https://api.talc.ai/docs
created: '2026-12-23'
description: Talc AI is a Y Combinator-backed company whose current product extracts events, metrics and insights from narrative medical notes and patient charts at scale, following a customer-defined abstraction rubric, citing sources and flagging ambiguous cases for human review. Its API host api.talc.ai publishes the Talc data generation API, a FastAPI service for uploading knowledge bases and generating evaluation datasets of questions and rubric-graded test cases from them, which is also driven by the first-party talc command-line client on PyPI.
json_schemas:
- name: Body_upload_kb_evals_kb_create__friendly_name__post
  property_count: 1
  slug: talc-body-upload-kb-evals-kb-create-friendly-name-post
- name: Body_upload_kb_kb_create__friendly_name__post
  property_count: 1
  slug: talc-body-upload-kb-kb-create-friendly-name-post
- name: DatasetCreationJob
  property_count: 7
  slug: talc-dataset-creation-job
- name: KnowledgeBase
  property_count: 4
  slug: talc-knowledge-base
- name: QuestionGenerationConfig
  property_count: 3
  slug: talc-question-generation-config
- name: TestCaseWithRubric
  property_count: 5
  slug: talc-test-case-with-rubric
jsonld:
- class_count: 12
  name: Talc Context
  property_count: 29
  slug: talc-context
layout: provider
modified: '2026-12-24'
name: Talc
nav: Providers
network: true
overview: 'Talc publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Dataset API, Evals API, and Kb API. Tagged areas include Company, Artificial Intelligence, Healthcare, Medical Records, and LLM Evaluation.


  The Talc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Talc''s developer surface includes CLI, authentication, engineering blog, documentation, and 18 more developer resources.'
plans:
- name: Talc Plans Pricing
  plan_count: 0
  slug: talc-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Talc Rate Limits
  slug: talc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Talc API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: talc-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.81
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 41.3
    discoverability: 62.5
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Talc Authentication
  slug: talc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Talc Domain Security
  slug: talc-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: talc-generate-eval-dataset
  slug: talc-generate-eval-dataset
  url: https://artifacts.apis.io/talc/skills/talc-generate-eval-dataset.md
- name: talc-upload-kb-and-list
  slug: talc-upload-kb-and-list
  url: https://artifacts.apis.io/talc/skills/talc-upload-kb-and-list.md
slug: talc
tags:
- Company
- Artificial Intelligence
- Healthcare
- Medical Records
- LLM Evaluation
- Synthetic Data
- Data Extraction
website: https://talc.ai
---
