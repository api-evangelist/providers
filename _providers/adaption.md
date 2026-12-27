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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Adaption Agentic Access
  operation_count: 65
  slug: adaption-agentic-access
  summary_line: 65 operations · 34 acting
api_count: 2
apis:
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: Create, list, run, evaluate, download, and publish adaptive datasets.
  name: Adaption Datasets API
  slug: adaption-datasets-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The autoscientist API from Adaption, for autoscientist.
  name: Adaption Autoscientist API
  slug: adaption-autoscientist-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The Dataset API from Adaption, for dataset.
  name: Adaption Dataset API
  slug: adaption-dataset-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The invent API from Adaption, for invent.
  name: Adaption Invent API
  slug: adaption-invent-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The leaderboard API from Adaption, for leaderboard.
  name: Adaption Leaderboard API
  slug: adaption-leaderboard-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The models API from Adaption, for models.
  name: Adaption Models API
  slug: adaption-models-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The responses API from Adaption, for responses.
  name: Adaption Responses API
  slug: adaption-responses-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The stacks API from Adaption, for stacks.
  name: Adaption Stacks API
  slug: adaption-stacks-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The tools API from Adaption, for tools.
  name: Adaption Tools API
  slug: adaption-tools-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The training-models API from Adaption, for training-models.
  name: Adaption Training Models API
  slug: adaption-training-models-api
- description: Core public API for Adaption platform.
  name: Adaption Main API
  slug: adaption-main-api
- baseURL: https://api.prod.adaptionlabs.ai
  baseurl_source: declared
  description: The Chat Completions API from Adaption, for chat completions.
  name: Adaption Chat Completions API
  slug: adaption-chat-completions-api
artifact_total: 59
collections:
- collection_type: open
  name: Adaption Adaptive Data Datasets API
  slug: open-adaption-datasets-api
- collection_type: open
  name: Adaption Adaptive Data Datasets Upload API
  slug: open-adaption-upload-api
common:
- group: agent
  href: https://artifacts.apis.io/adaption/agentic-access/adaption-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adaption-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adaption/rules/adaption-rules.yml
  title: ''
  type: Spectral
  url: rules/adaption-rules.yml
- group: design
  href: https://artifacts.apis.io/adaption/json-ld/adaption-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adaption-context.jsonld
- group: design
  href: https://artifacts.apis.io/adaption/vocabulary/adaption-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adaption-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adaption/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adaption/data-model/adaption-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adaption-data-model.yml
- group: design
  href: https://artifacts.apis.io/adaption/conventions/adaption-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adaption-conventions.yml
- group: design
  href: https://artifacts.apis.io/adaption/conventions/adaption-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adaption-conventions.yml
- group: design
  href: https://artifacts.apis.io/adaption/errors/adaption-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adaption-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adaption/conformance/adaption-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaption-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adaption/llms/adaption-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaption-llms.txt
- group: agent
  href: https://artifacts.apis.io/adaption/well-known/adaption-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adaption-well-known.yml
- group: other
  href: https://artifacts.apis.io/adaption/hosts/adaption-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adaption-hosts.yml
- group: build
  href: https://artifacts.apis.io/adaption/integrations/adaption-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adaption-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/adaption/vendors/adaption-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adaption-vendors.yml
- group: build
  href: https://artifacts.apis.io/adaption/packages/adaption-packages.yml
  title: ''
  type: SDKs
  url: packages/adaption-packages.yml
- group: build
  href: https://artifacts.apis.io/adaption/packages/adaption-packages.yml
  title: ''
  type: Packages
  url: packages/adaption-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaptionlabs
- group: auth
  href: https://artifacts.apis.io/adaption/authentication/adaption-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adaption-authentication.yml
- group: other
  href: https://artifacts.apis.io/adaption/capabilities/adaption-capability-edges.yml
  title: Adaption Business Capability Map
  type: CapabilityMap
  url: capabilities/adaption-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.adaptionlabs.ai/
- group: auth
  href: https://artifacts.apis.io/adaption/security/adaption-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaption-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.adaptionlabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.adaptionlabs.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.adaptionlabs.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.adaptionlabs.ai/introduction/getting-started
- group: company
  title: ''
  type: Blog
  url: https://adaptionlabs.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.adaptionlabs.ai/app/auth
- group: start
  title: ''
  type: Login
  url: https://www.adaptionlabs.ai/app/auth
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/sHhG8kwVav
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adaptionlabs.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adaptionlabs.ai/privacy-policy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.adaptionlabs.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://adaptionlabs.ai/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Adaption (Adaption Labs) is a San Francisco AI research company building adaptive, continuously-learning AI systems rather than relying on ever-larger static models. Founded in 2026 by former Cohere leaders Sara Hooker and Sudip Roy, it exited stealth with a $50M seed round led by Emergence Capital. Its first product, Adaptive Data, exposes a REST API and official Python SDK to ingest, adapt, evaluate, and export model-ready training datasets — folding data-optimization techniques usually reserved for frontier labs into a self-serve workflow for everyday teams.
image: https://adaptionlabs.ai/opengraph-image.jpg?opengraph-image.28ce77cd.jpg
json_schemas:
- name: ChatCompletionChunkDto
  property_count: 7
  slug: adaption-chat-completion-chunk-dto
- name: ChatCompletionDto
  property_count: 7
  slug: adaption-chat-completion-dto
- name: CreateChatCompletionDto
  property_count: 21
  slug: adaption-create-chat-completion-dto
- name: CreateInventedDatasetDto
  property_count: 12
  slug: adaption-create-invented-dataset-dto
- name: CreateResponseDto
  property_count: 14
  slug: adaption-create-response-dto
- name: DatasetCreateResponse
  property_count: 3
  slug: adaption-dataset-create-response
- name: DatasetGetEvaluationResponse
  property_count: 4
  slug: adaption-dataset-get-evaluation-response
- name: DatasetListItem
  property_count: 7
  slug: adaption-dataset-list-item
- name: DatasetRunParams
  property_count: 7
  slug: adaption-dataset-run-params
- name: DatasetRunResponse
  property_count: 6
  slug: adaption-dataset-run-response
- name: Dataset
  property_count: 12
  slug: adaption-dataset
- name: LeaderboardOverviewResponseDto
  property_count: 3
  slug: adaption-leaderboard-overview-response-dto
- name: LeaderboardResponseDto
  property_count: 4
  slug: adaption-leaderboard-response-dto
- name: ListModelsResponseDto
  property_count: 2
  slug: adaption-list-models-response-dto
- name: ListToolsResponseDto
  property_count: 2
  slug: adaption-list-tools-response-dto
- name: PublicAugmentDto
  property_count: 7
  slug: adaption-public-augment-dto
- name: PublicAugmentResponseDto
  property_count: 6
  slug: adaption-public-augment-response-dto
- name: PublicAutoScientistRunDto
  property_count: 17
  slug: adaption-public-auto-scientist-run-dto
- name: PublicAutoScientistRunListDto
  property_count: 2
  slug: adaption-public-auto-scientist-run-list-dto
- name: PublicCreateAutoScientistRunDto
  property_count: 14
  slug: adaption-public-create-auto-scientist-run-dto
- name: PublicCreateStackDto
  property_count: 7
  slug: adaption-public-create-stack-dto
- name: PublicExpandResponseDto
  property_count: 5
  slug: adaption-public-expand-response-dto
- name: PublicExtendTrajectoriesResponseDto
  property_count: 7
  slug: adaption-public-extend-trajectories-response-dto
- name: PublicInventDomainsResponseDto
  property_count: 1
  slug: adaption-public-invent-domains-response-dto
- name: PublicInventedDatasetDto
  property_count: 14
  slug: adaption-public-invented-dataset-dto
- name: PublicLaunchDto
  property_count: 10
  slug: adaption-public-launch-dto
- name: PublicLaunchResponseDto
  property_count: 8
  slug: adaption-public-launch-response-dto
- name: PublicRecommendHyperparamsDto
  property_count: 4
  slug: adaption-public-recommend-hyperparams-dto
- name: PublicRecommendHyperparamsResponseDto
  property_count: 2
  slug: adaption-public-recommend-hyperparams-response-dto
- name: PublicStackDeletedDto
  property_count: 3
  slug: adaption-public-stack-deleted-dto
- name: PublicStackDto
  property_count: 11
  slug: adaption-public-stack-dto
- name: PublicStackListDto
  property_count: 5
  slug: adaption-public-stack-list-dto
- name: PublicTrainingModelListDto
  property_count: 1
  slug: adaption-public-training-model-list-dto
- name: PublicUpdateStackDto
  property_count: 6
  slug: adaption-public-update-stack-dto
- name: ResponseObjectDto
  property_count: 13
  slug: adaption-response-object-dto
- name: ResponseStreamEventDto
  property_count: 9
  slug: adaption-response-stream-event-dto
jsonld:
- class_count: 120
  name: Adaption Context
  property_count: 209
  slug: adaption-context
layout: provider
modified: '2026-07-17'
name: Adaption
nav: Providers
network: true
overview: 'Adaption publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Datasets API, Autoscientist API, Dataset API, and 9 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Training Data, and Datasets.


  The Adaption catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Adaption''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, support, and 27 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Adaption API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 8
  slug: adaption-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.91
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 4.8
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adaption/adaption-2026-07-25T181551.png
security:
- kind: authentication
  name: Adaption Authentication
  slug: adaption-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Adaption Domain Security
  slug: adaption-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: adaption-create-run-download
  slug: adaption-create-run-download
  url: https://artifacts.apis.io/adaption/skills/adaption-create-run-download.md
- name: adaption-invent-dataset
  slug: adaption-invent-dataset
  url: https://artifacts.apis.io/adaption/skills/adaption-invent-dataset.md
- name: adaption-retrieval-index-dataset
  slug: adaption-retrieval-index-dataset
  url: https://artifacts.apis.io/adaption/skills/adaption-retrieval-index-dataset.md
- name: adaption-upload-and-process-dataset
  slug: adaption-upload-and-process-dataset
  url: https://artifacts.apis.io/adaption/skills/adaption-upload-and-process-dataset.md
slug: adaption
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Training Data
- Datasets
- Data Augmentation
- LLM
- Model Training
- Developer Tools
website: https://www.adaptionlabs.ai/
---
