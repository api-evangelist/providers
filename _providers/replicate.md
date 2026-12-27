---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Replicate Agentic Access
  operation_count: 27
  slug: replicate-agentic-access
  summary_line: 27 operations · 12 acting
api_count: 2
apis:
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Collections API from Replicate for working with collections over the Replicate HTTP API.
  name: Replicate Collections API
  phrasing_intents:
  - id: collections.list
    intent: List AI model collections
    question: Which collections of AI models are available to browse?
  - id: collections.get
    intent: Get the models in a collection
    question: What models are in a particular collection?
  phrasing_ops: 2
  slug: replicate-collections-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Deployments API from Replicate for working with deployments over the Replicate HTTP API.
  name: Replicate Deployments API
  phrasing_intents:
  - id: deployments.list
    intent: List my deployed models
    question: Which models have I deployed to production?
  - id: deployments.create
    intent: Deploy a model as a deployment
    question: How do I deploy a model so I can call it over HTTP?
  - id: deployments.delete
    intent: Delete a deployment
    question: Can I delete a deployment that's been offline for a while?
  - id: deployments.get
    intent: Get a deployment's details
    question: What hardware and instance limits does a specific deployment use?
  - id: deployments.update
    intent: Update a deployment's hardware or instance limits
    question: How do I scale the instance count up or down for an existing deployment?
  - id: deployments.predictions.create
    intent: Run a prediction on a deployment
    question: How do I generate an image with a model deployed as a deployment?
  phrasing_ops: 6
  slug: replicate-deployments-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Hardware API from Replicate for working with hardware over the Replicate HTTP API.
  name: Replicate Hardware API
  phrasing_intents:
  - id: hardware.list
    intent: List hardware available for models
    question: Which hardware SKUs can I run my models on?
  phrasing_ops: 1
  slug: replicate-hardware-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Models API from Replicate for working with models over the Replicate HTTP API.
  name: Replicate Models API
  phrasing_intents:
  - id: models.list
    intent: List public models
    question: Which public models are available to run?
  - id: models.create
    intent: Create a model
    question: How do I create a model I can run?
  phrasing_ops: 2
  slug: replicate-models-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Predictions API from Replicate for working with predictions over the Replicate HTTP API.
  name: Replicate Predictions API
  phrasing_intents:
  - id: predictions.list
    intent: List my AI predictions
    question: Which AI predictions have I run on Replicate?
  - id: predictions.create
    intent: Run a prediction on a model version
    question: How do I run a text prompt through a model version?
  - id: predictions.get
    intent: Get a prediction's status and output
    question: Has my prediction finished yet?
  phrasing_ops: 3
  slug: replicate-predictions-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Trainings API from Replicate for working with trainings over the Replicate HTTP API.
  name: Replicate Trainings API
  phrasing_intents:
  - id: trainings.list
    intent: List my trainings
    question: Which training runs have I created?
  phrasing_ops: 1
  slug: replicate-trainings-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Account API from Replicate, for account.
  name: Replicate Account API
  slug: replicate-account-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Files API from Replicate, for files.
  name: Replicate Files API
  slug: replicate-files-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Search API from Replicate, for search.
  name: Replicate Search API
  slug: replicate-search-api
- baseURL: https://api.replicate.com/v1
  baseurl_source: declared
  description: The Webhooks API from Replicate, for webhooks.
  name: Replicate Webhooks API
  slug: replicate-webhooks-api
arazzos:
- description: Read a curated collection, confirm a chosen model, run its latest version, and poll the prediction.
  name: Replicate Pick a Model from a Collection and Predict
  slug: replicate-collection-predict-workflow
- description: Pick hardware, create a deployment for a model version, then run a prediction via the deployment.
  name: Replicate Create a Deployment and Run a Prediction Through It
  slug: replicate-deploy-and-predict-workflow
- description: Look up a model, pick its latest version, run a prediction, and poll to completion.
  name: Replicate Resolve Latest Version and Predict
  slug: replicate-model-version-predict-workflow
- description: Run a prediction against an official model by name, then poll until complete.
  name: Replicate Run an Official Model and Poll
  slug: replicate-official-model-predict-workflow
- description: Run a model version, then poll the prediction until it reaches a terminal state.
  name: Replicate Create Prediction and Poll Until Complete
  slug: replicate-predict-and-poll-workflow
- description: Create a prediction, poll a bounded number of times, and cancel it if it has not finished.
  name: Replicate Run a Prediction with Bounded Wait and Cancel
  slug: replicate-predict-with-timeout-cancel-workflow
- description: Read a deployment, update its version and instance bounds, then run a prediction through it.
  name: Replicate Scale a Deployment and Run a Prediction
  slug: replicate-scale-deployment-and-predict-workflow
- description: Search public models by query, run a prediction on the top match's latest version, and poll it.
  name: Replicate Search for a Model and Run a Prediction
  slug: replicate-search-model-and-predict-workflow
- description: Start a fine-tuning run from a base model version, then poll until the training finishes.
  name: Replicate Start a Training and Poll Until Complete
  slug: replicate-train-model-and-poll-workflow
- description: Retrieve the default webhook signing secret, then create a prediction that posts to a webhook.
  name: Replicate Fetch Webhook Secret and Run a Webhook Prediction
  slug: replicate-webhook-secured-predict-workflow
artifact_total: 92
asyncapis:
- description: 'AsyncAPI definition for Replicate''s event-driven surfaces: - Server-Sent Events (SSE) stream returned for predictions where the model supports streaming output. The stream URL is published by the Pred'
  name: Replicate Streaming and Webhooks API
  slug: replicate-asyncapi
- description: ''
  name: Replicate Webhooks
  slug: replicate-webhooks
collections:
- collection_type: postman
  name: Replicate
  slug: postman-replicate
- collection_type: open
  name: Replicate Accounts API
  slug: open-replicate-accounts-api
- collection_type: open
  name: Replicate Accounts Cancel API
  slug: open-replicate-cancel-api
- collection_type: open
  name: Replicate Accounts Collections API
  slug: open-replicate-collections-api
- collection_type: open
  name: Replicate Accounts Deployments API
  slug: open-replicate-deployments-api
- collection_type: open
  name: Replicate Accounts Hardware API
  slug: open-replicate-hardware-api
- collection_type: open
  name: Replicate Accounts Model API
  slug: open-replicate-model-api
- collection_type: open
  name: Replicate Accounts Models API
  slug: open-replicate-models-api
- collection_type: open
  name: Replicate Accounts Name API
  slug: open-replicate-name-api
- collection_type: open
  name: Replicate Accounts Owner API
  slug: open-replicate-owner-api
- collection_type: open
  name: Replicate Accounts Predictions API
  slug: open-replicate-predictions-api
- collection_type: open
  name: Replicate Accounts Secrets API
  slug: open-replicate-secrets-api
- collection_type: open
  name: Replicate Accounts Slug API
  slug: open-replicate-slug-api
- collection_type: open
  name: Replicate Accounts Training API
  slug: open-replicate-training-api
- collection_type: open
  name: Replicate Accounts Trainings API
  slug: open-replicate-trainings-api
- collection_type: open
  name: Replicate Accounts Version API
  slug: open-replicate-version-api
- collection_type: open
  name: Replicate Accounts Webhooks API
  slug: open-replicate-webhooks-api
- collection_type: open
  name: Replicate
  slug: open-replicate
common:
- group: build
  href: https://artifacts.apis.io/replicate/cli/replicate-cli.yml
  title: ''
  type: CLI
  url: cli/replicate-cli.yml
- group: operate
  href: https://artifacts.apis.io/replicate/changelog/replicate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/replicate-changelog.yml
- group: design
  href: https://artifacts.apis.io/replicate/conventions/replicate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/replicate-conventions.yml
- group: design
  href: https://artifacts.apis.io/replicate/lifecycle/replicate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/replicate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/replicate/errors/replicate-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/replicate-error-codes.yml
- group: company
  title: ''
  type: Newsroom
  url: https://replicate.com/prasad111-maker/news
- group: design
  href: https://artifacts.apis.io/replicate/rules/replicate-rules.yml
  title: ''
  type: Spectral
  url: rules/replicate-rules.yml
- group: design
  href: https://artifacts.apis.io/replicate/rules/replicate-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/replicate-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/replicate/rules/replicate-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/replicate-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/replicate/json-ld/replicate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/replicate-context.jsonld
- group: agent
  href: https://artifacts.apis.io/replicate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/replicate/asyncapi/replicate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/replicate-webhooks.yml
- group: design
  href: https://artifacts.apis.io/replicate/data-model/replicate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replicate-data-model.yml
- group: design
  href: https://artifacts.apis.io/replicate/errors/replicate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/replicate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/replicate/conformance/replicate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replicate-conformance.yml
- group: other
  href: https://artifacts.apis.io/replicate/overlays/replicate-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/replicate-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/replicate/llms/replicate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replicate-llms.txt
- group: agent
  href: https://artifacts.apis.io/replicate/well-known/replicate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replicate-well-known.yml
- group: other
  href: https://artifacts.apis.io/replicate/hosts/replicate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replicate-hosts.yml
- group: build
  href: https://artifacts.apis.io/replicate/integrations/replicate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/replicate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/replicate/vendors/replicate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/replicate-vendors.yml
- group: build
  href: https://artifacts.apis.io/replicate/packages/replicate-packages.yml
  title: ''
  type: Packages
  url: packages/replicate-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://replicate.com/support
- group: start
  title: ''
  type: GettingStarted
  url: https://replicate.com/docs/topics/webhooks/setup-webhook
- group: operate
  href: https://artifacts.apis.io/replicate/rate-limits/replicate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/replicate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/replicate/finops/replicate-finops.yml
  title: ''
  type: FinOps
  url: finops/replicate-finops.yml
- group: commercial
  href: https://artifacts.apis.io/replicate/plans/replicate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replicate-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/replicate/capabilities/replicate-capability-edges.yml
  title: Replicate Business Capability Map
  type: CapabilityMap
  url: capabilities/replicate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/replicate/agentic-access/replicate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/replicate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/replicate/security/replicate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replicate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/replicate/authentication/replicate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replicate-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/replicate/overview
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-collection-predict-workflow.yml
  title: Replicate Pick a Model from a Collection and Predict
  type: Arazzo
  url: arazzo/replicate-collection-predict-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-deploy-and-predict-workflow.yml
  title: Replicate Create a Deployment and Run a Prediction Through It
  type: Arazzo
  url: arazzo/replicate-deploy-and-predict-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-model-version-predict-workflow.yml
  title: Replicate Resolve Latest Version and Predict
  type: Arazzo
  url: arazzo/replicate-model-version-predict-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-official-model-predict-workflow.yml
  title: Replicate Run an Official Model and Poll
  type: Arazzo
  url: arazzo/replicate-official-model-predict-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-predict-and-poll-workflow.yml
  title: Replicate Create Prediction and Poll Until Complete
  type: Arazzo
  url: arazzo/replicate-predict-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-predict-with-timeout-cancel-workflow.yml
  title: Replicate Run a Prediction with Bounded Wait and Cancel
  type: Arazzo
  url: arazzo/replicate-predict-with-timeout-cancel-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-scale-deployment-and-predict-workflow.yml
  title: Replicate Scale a Deployment and Run a Prediction
  type: Arazzo
  url: arazzo/replicate-scale-deployment-and-predict-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-search-model-and-predict-workflow.yml
  title: Replicate Search for a Model and Run a Prediction
  type: Arazzo
  url: arazzo/replicate-search-model-and-predict-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-train-model-and-poll-workflow.yml
  title: Replicate Start a Training and Poll Until Complete
  type: Arazzo
  url: arazzo/replicate-train-model-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/replicate/arazzo/replicate-webhook-secured-predict-workflow.yml
  title: Replicate Fetch Webhook Secret and Run a Webhook Prediction
  type: Arazzo
  url: arazzo/replicate-webhook-secured-predict-workflow.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://replicate.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://replicate.com/docs/topics/site-policy/subprocessors
- group: other
  title: ''
  type: NoticeAndAction
  url: https://replicate.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/replicate
- group: company
  title: ''
  type: Website
  url: https://replicate.com
- group: docs
  title: ''
  type: Documentation
  url: https://replicate.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://replicate.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://replicate.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://replicate.com/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replicate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replicate.com/privacy
- group: start
  title: ''
  type: Signup
  url: https://replicate.com/signin?next=/docs
- group: start
  title: ''
  type: Login
  url: https://replicate.com/signin
- group: other
  title: ''
  type: Playground
  url: https://replicate.com/explore
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replicate
- group: build
  title: ''
  type: SDKs
  url: https://replicate.com/docs/reference/client-libraries
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/replicate/replicate-python
- group: build
  title: ''
  type: Node.js SDK
  url: https://github.com/replicate/replicate-javascript
- group: other
  title: ''
  type: Cog
  url: https://github.com/replicate/cog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replicate.com
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://replicate.com/docs/reference/mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://replicate.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/replicate/terms/replicate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replicate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replicate/privacy/replicate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replicate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/replicate/eligibility/replicate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/replicate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/replicate/ai-preferences/replicate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/replicate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/replicate/data-license/replicate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/replicate-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://replicate.com/.well-known/agent-skills/index.json
created: '2024-11-13'
description: Replicate lets you run machine learning models in the cloud with a simple API. Thousands of open-source models are available, and you can run your own custom models at scale. Run image generation, language models, audio synthesis, video generation, and more with a few lines of code. Replicate makes AI accessible to every software engineer.
examples:
- key_count: 4
  name: Replicate Create Prediction Example
  slug: replicate-create-prediction-example
- key_count: 4
  name: Replicate List Models Example
  slug: replicate-list-models-example
features:
- T4 GPU at $0.000225/sec (cheapest)
- L40S GPU at $0.000975/sec
- A100 80GB at $0.00140/sec
- H100 at $0.001525/sec (highest performance)
- Pay only for execution time (per second)
- Default 10 predictions/sec; can be raised to 100 on paid
- 'Other endpoints: 60 req/sec'
- Public model library with thousands of models
- Cog framework for packaging your own models
- Deployments for low-latency inference (charges idle time)
- Webhooks for prediction completion
- OAuth 2.0 and API tokens
- Streaming output for LLM models
- Files input via signed URLs
- Training service for fine-tuning
- Trainings billed at hardware rate
finops:
- has_sources: true
  method: derived
  name: Replicate Finops
  primary_unit: hour
  service_category: ''
  slug: replicate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/replicate.png
json_schemas:
- name: Replicate Model
  property_count: 14
  slug: replicate-model
- name: Replicate Prediction
  property_count: 16
  slug: replicate-prediction
- name: schemas_collection_response
  property_count: 5
  slug: replicate-schemas-collection-response
- name: schemas_file_response
  property_count: 8
  slug: replicate-schemas-file-response
- name: schemas_model_response
  property_count: 13
  slug: replicate-schemas-model-response
- name: schemas_paginated_collection_response
  property_count: 3
  slug: replicate-schemas-paginated-collection-response
- name: schemas_prediction_request
  property_count: 4
  slug: replicate-schemas-prediction-request
- name: schemas_prediction_response
  property_count: 17
  slug: replicate-schemas-prediction-response
- name: schemas_search_response
  property_count: 4
  slug: replicate-schemas-search-response
- name: schemas_training_request
  property_count: 4
  slug: replicate-schemas-training-request
- name: schemas_training_response
  property_count: 14
  slug: replicate-schemas-training-response
- name: schemas_version_prediction_request
  property_count: 5
  slug: replicate-schemas-version-prediction-request
- name: schemas_version_response
  property_count: 4
  slug: replicate-schemas-version-response
json_structures:
- name: Replicate Prediction Structure
  property_count: 0
  slug: replicate-prediction-structure
- name: Replicate Structure
  property_count: 0
  slug: replicate-structure
jsonld:
- class_count: 2
  name: Replicate Context
  property_count: 32
  slug: replicate-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.replicate.com over HTTP requiring an API key.
  name: Replicate MCP Server
  slug: replicate
modified: '2026-05-29'
name: Replicate
nav: Providers
network: true
overview: 'Replicate publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Collections API, Deployments API, Hardware API, and 7 more. Tagged areas include Artificial Intelligence, Machine Learning, Image Generation, Language Models, and Model Deployment.


  The Replicate catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Replicate''s developer surface includes CLI, changelog, support, getting-started guide, authentication, documentation, pricing, and 63 more developer resources.'
plans:
- name: Replicate Plans Pricing
  plan_count: 23
  slug: replicate-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Replicate Rate Limits
  slug: replicate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Replicate — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: replicate-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Replicate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: replicate-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Replicate API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 6
  slug: replicate-rules
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.91
  coverage:
    artifact_dirs: 50
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 80.5
    developer_ergonomics: 79.5
    discoverability: 76.7
    operational_transparency: 61.9
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/replicate/replicate-2026-06-20T192926.png
security:
- kind: authentication
  name: Replicate Authentication
  slug: replicate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Replicate Domain Security
  slug: replicate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 7
skills:
- name: build-models
  slug: build-models
- name: compare-models
  slug: compare-models
- name: find-models
  slug: find-models
- name: prompt-images
  slug: prompt-images
- name: prompt-videos
  slug: prompt-videos
- name: publish-models
  slug: publish-models
- name: run-models
  slug: run-models
slug: replicate
tags:
- Artificial Intelligence
- Machine Learning
- Image Generation
- Language Models
- Model Deployment
- Inference
website: https://replicate.com
---
