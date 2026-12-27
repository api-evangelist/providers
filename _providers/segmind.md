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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Segmind Agentic Access
  operation_count: 12
  slug: segmind-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- description: The Segmind AI Gateway — one REST surface in front of 200+ generative AI models for image, video, audio, 3D and text, authenticated with a single API key and metered against a prepaid credit balance.
  name: Segmind
  slug: segmind
- baseURL: https://api.segmind.com
  baseurl_source: declared
  description: Synchronous (v1) and asynchronous (v2) model inference. v2 is the current contract — submit a job, poll a lightweight status endpoint, fetch the result — and reports cost, remaining credits and timing
  name: Segmind Inference API
  phrasing_intents:
  - id: invokeModelSync
    intent: Run a model and wait for the output
    question: How do I call a model like fast-flux-schnell and get the result back in the same response?
  - id: invokeModelAsync
    intent: Queue a model request to run in the background
    question: How do I submit a long-running model job and get a request ID to check on later?
  - id: getRequestStatus
    intent: Check whether an async request has finished
    question: Is my queued model request still processing or has it completed?
  - id: getRequestResult
    intent: Get the full output of an async request
    question: Where do I fetch the generated output once my async model request completes?
  phrasing_ops: 4
  slug: segmind-inference-api
- baseURL: https://api.segmind.com
  baseurl_source: declared
  description: Read the account's spendable and free credit balance. Runs no model and costs nothing, and is the documented way to verify that an API key works.
  name: Segmind Account API
  phrasing_intents:
  - id: getUserCredits
    intent: Check my remaining credit balance
    question: How many Segmind credits do I have left on my account?
  phrasing_ops: 1
  slug: segmind-account-api
- baseURL: https://workflows-api.segmind.com
  baseurl_source: declared
  description: Upload a file to Segmind Storage and get a reusable URL to pass as an image input to any model, instead of re-uploading the same file. Served from the workflows host.
  name: Segmind Storage API
  phrasing_intents:
  - id: uploadAsset
    intent: Upload a file as a reusable asset
    question: How do I upload an image so I can reuse it as an input across model requests?
  phrasing_ops: 1
  slug: segmind-storage-api
- description: Call a published PixelFlow workflow over REST. Submit to POST /workflows/v2/{slug} with the key names given to the workflow's input nodes, poll the status URL, and fetch the result — the same async co
  name: Segmind PixelFlow Workflow API
  slug: segmind-workflow-api
- description: Manage dedicated GPU endpoints programmatically — list, add, update capacity and delete. Served from a separate control-plane host and authenticated with the same API key. Add, update and delete share
  name: Segmind Dedicated Endpoints API
  slug: segmind-endpoints-api
- baseURL: https://api.segmind.com
  baseurl_source: declared
  description: DEPRECATED. Fine-tuning request management and data handling. Segmind's fine-tuning service no longer accepts new training jobs; existing fine-tuned models remain available for inference until further
  name: Segmind Fine-tuning API
  phrasing_intents:
  - id: submitFinetune
    intent: Start a fine-tuning job
    question: How do I kick off fine-tuning a model on my own training data?
  - id: getFinetuneDetails
    intent: Get details of a fine-tuning request
    question: What is the progress and configuration of one specific fine-tune request?
  - id: listFinetuneRequests
    intent: List my fine-tuning requests
    question: Which fine-tuning jobs have I submitted so far?
  - id: updateFinetuneAccess
    intent: Make a fine-tuned model public or private
    question: How do I make my fine-tuned model public so others can use it?
  - id: getFinetuneUploadUrl
    intent: Get a pre-signed URL to upload training data
    question: Where do I upload my training images before starting a fine-tune?
  - id: downloadFinetuneFile
    intent: Download trained model weights
    question: How do I download the weights of a model I fine-tuned?
  phrasing_ops: 6
  slug: segmind-fine-tuning-api
artifact_total: 22
asyncapis:
- description: ''
  name: Segmind Webhooks
  slug: segmind-webhooks
collections:
- collection_type: open
  name: Segmind Account API
  slug: open-segmind-account-api
- collection_type: open
  name: Segmind Account Fine-tuning API
  slug: open-segmind-fine-tuning-api
- collection_type: open
  name: Segmind Account Inference API
  slug: open-segmind-inference-api
- collection_type: open
  name: Segmind Account Storage API
  slug: open-segmind-storage-api
- collection_type: open
  name: Segmind API
  slug: open-segmind
common:
- group: other
  href: https://artifacts.apis.io/segmind/capabilities/segmind-capability-edges.yml
  title: Segmind Business Capability Map
  type: CapabilityMap
  url: capabilities/segmind-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.segmind.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.segmind.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.segmind.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.segmind.com/docs/serverless-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.segmind.com/docs/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.segmind.com/docs/get-started/support
- group: start
  title: ''
  type: SignUp
  url: https://platform.segmind.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.segmind.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.segmind.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.segmind.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.segmind.com
- group: operate
  href: https://artifacts.apis.io/segmind/changelog/segmind-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/segmind-changelog.yml
- group: operate
  href: https://artifacts.apis.io/segmind/lifecycle/segmind-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/segmind-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/segmind/lifecycle/segmind-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/segmind-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/segmind/plans/segmind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/segmind-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/segmind/rate-limits/segmind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/segmind-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/segmind/finops/segmind-finops.yml
  title: ''
  type: FinOps
  url: finops/segmind-finops.yml
- group: agent
  href: https://artifacts.apis.io/segmind/agentic-access/segmind-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/segmind-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/segmind/security/segmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segmind-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/segmind/authentication/segmind-authentication.yml
  title: ''
  type: Authentication
  url: authentication/segmind-authentication.yml
- group: auth
  href: https://artifacts.apis.io/segmind/scopes/segmind-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/segmind-scopes.yml
- group: design
  href: https://artifacts.apis.io/segmind/conventions/segmind-conventions.yml
  title: ''
  type: Conventions
  url: conventions/segmind-conventions.yml
- group: design
  href: https://artifacts.apis.io/segmind/errors/segmind-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/segmind-error-codes.yml
- group: design
  href: https://artifacts.apis.io/segmind/conformance/segmind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/segmind-conformance.yml
- group: auth
  href: https://artifacts.apis.io/segmind/conformance/segmind-conformance.yml
  title: ''
  type: Compliance
  url: conformance/segmind-conformance.yml
- group: design
  href: https://artifacts.apis.io/segmind/data-model/segmind-data-model.yml
  title: ''
  type: DataModel
  url: data-model/segmind-data-model.yml
- group: build
  href: https://artifacts.apis.io/segmind/packages/segmind-packages.yml
  title: ''
  type: Packages
  url: packages/segmind-packages.yml
- group: build
  href: https://artifacts.apis.io/segmind/packages/segmind-packages.yml
  title: ''
  type: SDKs
  url: packages/segmind-packages.yml
- group: start
  href: https://artifacts.apis.io/segmind/sandbox/segmind-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/segmind-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/segmind/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/segmind/asyncapi/segmind-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/segmind-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/segmind/llms/segmind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/segmind-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://www.segmind.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/segmind
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/segmind
- group: company
  title: ''
  type: Blog
  url: https://blog.segmind.com/feed
- group: commercial
  href: https://artifacts.apis.io/segmind/terms/segmind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/segmind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/segmind/privacy/segmind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/segmind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/segmind/eligibility/segmind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/segmind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/segmind/ai-preferences/segmind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/segmind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/segmind/data-license/segmind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/segmind-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/segmind/segmind-media-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/segmind/antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/segmind/segmind-grok-plugin
created: '2025-03-01'
description: Segmind is a serverless GPU inference platform that puts 200+ generative AI models — image, video, audio, 3D and LLM — behind one REST gateway with a single API key. Calls are metered per GPU-second or per generation against a prepaid credit balance, with the cost of every request reported inline on the response. The v2 asynchronous API is a submit-poll-fetch job contract built for long-running video and upscaling work, while the v1 synchronous route remains for fast models. Alongside the gateway, PixelFlow is a visual workflow builder that chains models on a canvas and publishes any workflow as its own production REST API, and dedicated endpoints run a chosen model on reserved GPUs with autoscaling. A first-party Python SDK, a browser playground, media-editing endpoints and a weekly dated changelog round out the developer surface.
finops:
- has_sources: true
  method: derived
  name: Segmind Finops
  primary_unit: hour
  service_category: ''
  slug: segmind-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/segmind.png
layout: provider
modified: '2026-08-27'
name: Segmind
nav: Providers
network: true
overview: 'Segmind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Inference API, Account API, Storage API, and 4 more. Tagged areas include Artificial Intelligence, Machine Learning, Generative AI, Inference, and Image Generation.


  The Segmind catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Segmind''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, pricing, changelog, and 38 more developer resources.'
plans:
- name: Segmind Plans Pricing
  plan_count: 15
  slug: segmind-plans-pricing
- name: Segmind Price Estimates
  plan_count: 0
  slug: segmind-price-estimates
random_paper: 23
rate_limits:
- limit_count: 7
  name: Segmind Rate Limits
  slug: segmind-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Segmind API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: segmind-rules
score:
  band: exemplar
  composite: 68.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 17.9
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.92
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 54.6
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 73.8
  previous_composite: 68.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/segmind/segmind-2026-06-20T193634.png
security:
- kind: authentication
  name: Segmind Authentication
  slug: segmind-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Segmind Domain Security
  slug: segmind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: segmind-async-inference
  slug: segmind-async-inference
  url: https://artifacts.apis.io/segmind/skills/segmind-async-inference.md
slug: segmind
tags:
- Artificial Intelligence
- Machine Learning
- Generative AI
- Inference
- Image Generation
- Video Generation
- Serverless
- GPU
- Workflows
- Fine-Tuning
website: https://www.segmind.com/
---
