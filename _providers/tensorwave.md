---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://gpt-oss.cray-lm.com
  baseurl_source: declared
  description: Queue-backed batch inference and worker coordination.
  name: TensorWave Generate API
  phrasing_intents:
  - id: generate
    intent: Submit prompts to the inference queue
    question: How do I send a batch of prompts to the inference queue?
  - id: getResults
    intent: Fetch results for queued requests
    question: How do I get the outputs for inference requests I queued?
  - id: getWork
    intent: Pull inference work from the queue
    question: How do I claim inference work from the queue?
  - id: finishWork
    intent: Return completed inference work
    question: How do I report finished inference requests back to the queue?
  - id: uploadGenerateData
    intent: Upload inference payload data
    question: How do I upload inference payload data?
  - id: downloadGenerateData
    intent: Download the payload for a request
    question: How do I download the payload for an inference request?
  - id: clearQueue
    intent: Clear the inference work queue
    question: How do I clear the inference queue?
  - id: getAdaptors
    intent: List newer adaptors in the queue
    question: Which adaptor versions are newer than the ones I have loaded?
  phrasing_ops: 12
  slug: tensorwave-generate-api
- baseURL: https://gpt-oss.cray-lm.com
  baseurl_source: declared
  description: Health checks, service logs and metrics.
  name: TensorWave Health API
  phrasing_intents:
  - id: checkHealth
    intent: Check the service health
    question: Is the service up and responding?
  - id: keepalive
    intent: Send a liveness probe
    question: How do I check that the service is alive?
  - id: getServiceLogs
    intent: Tail a service's logs
    question: How do I tail the logs of one service?
  - id: listHealthEndpoints
    intent: List health routes
    question: Which routes does the health router register?
  - id: getPrometheusMetrics
    intent: Expose Prometheus metrics
    question: Where do I scrape Prometheus metrics from?
  phrasing_ops: 5
  slug: tensorwave-health-api
- baseURL: https://gpt-oss.cray-lm.com
  baseurl_source: declared
  description: OpenAI-compatible inference endpoints proxied to vLLM.
  name: TensorWave Open AI API
  phrasing_intents:
  - id: listModels
    intent: List available vLLM models
    question: Which language models can I call through the vLLM server?
  - id: createCompletion
    intent: Generate a text completion
    question: How do I get a model to continue a prompt with a simple completion?
  - id: createChatCompletion
    intent: Send a chat completion request
    question: How do I send a chat message to a model and get a streamed reply?
  phrasing_ops: 3
  slug: tensorwave-openai-api
- baseURL: https://gpt-oss.cray-lm.com
  baseurl_source: declared
  description: Slurm scheduler status and job control.
  name: TensorWave Slurm API
  phrasing_intents:
  - id: getSlurmStatus
    intent: Get Slurm cluster status
    question: How many GPUs and nodes does the Slurm cluster have?
  - id: getSlurmSqueue
    intent: List Slurm jobs in the queue
    question: Which jobs are running or pending on Slurm?
  - id: cancelSlurmJob
    intent: Cancel a Slurm job
    question: How do I cancel a job that's running on Slurm?
  - id: listSlurmEndpoints
    intent: List Slurm router endpoints
    question: Which routes does the Slurm router register?
  phrasing_ops: 4
  slug: tensorwave-slurm-api
- baseURL: https://gpt-oss.cray-lm.com
  baseurl_source: declared
  description: Megatron-LM training jobs, chunked dataset upload, checkpoints and Hugging Face publishing.
  name: TensorWave Training API
  phrasing_intents:
  - id: submitTrainingJob
    intent: Launch a Megatron training job
    question: How do I start a Megatron training job from my own data?
  - id: initChunkedUpload
    intent: Start a chunked training-data upload
    question: How do I begin uploading training data in chunks?
  - id: uploadChunk
    intent: Upload one chunk of training data
    question: How do I upload a single chunk of training data?
  - id: finalizeChunkedUpload
    intent: Finalize a chunked upload and launch training
    question: How do I finish a chunked upload and start training?
  - id: getTrainingJob
    intent: Get a training job's status
    question: Is my training job running, finished or failed?
  - id: getTrainingDataset
    intent: Page through a training job's dataset
    question: Can I search through the training data a job saw?
  - id: downloadTrainingDataset
    intent: Download a training job's dataset
    question: Can I download the training data a job used as a file?
  - id: listCheckpoints
    intent: List checkpoints a training job wrote
    question: Which checkpoints did my training job produce?
  phrasing_ops: 21
  slug: tensorwave-training-api
artifact_total: 18
collections:
- collection_type: open
  name: ScalarLM Generate API
  slug: open-tensorwave-generate-api
- collection_type: open
  name: ScalarLM Health API
  slug: open-tensorwave-health-api
- collection_type: open
  name: ScalarLM Open AI API
  slug: open-tensorwave-openai-api
- collection_type: open
  name: ScalarLM Slurm API
  slug: open-tensorwave-slurm-api
- collection_type: open
  name: ScalarLM Training API
  slug: open-tensorwave-training-api
common:
- group: other
  href: https://artifacts.apis.io/tensorwave/capabilities/tensorwave-capability-edges.yml
  title: TensorWave Business Capability Map
  type: CapabilityMap
  url: capabilities/tensorwave-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tensorwavecloud/ScalarLM/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tensorwavecloud/ScalarLM/releases
- group: agent
  href: https://artifacts.apis.io/tensorwave/skills/tensorwave-batch-inference.md
  title: ''
  type: AgentSkill
  url: skills/tensorwave-batch-inference.md
- group: agent
  href: https://artifacts.apis.io/tensorwave/mcp/tensorwave-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tensorwave-mcp.yml
- group: other
  href: https://artifacts.apis.io/tensorwave/overlays/tensorwave-scalarlm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tensorwave-scalarlm-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tensorwave/security/tensorwave-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tensorwave-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://tensorwave.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tensorwave.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tensorwave.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tensorwave.com/welcome-to-tensorwave/bare-metal-quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.tensorwave.com/support/filing-support-tickets
- group: company
  title: ''
  type: Blog
  url: https://tensorwave.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tensorwavecloud
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tensorwave.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tensorwave.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://security.tensorwave.com/
- group: auth
  title: ''
  type: Security
  url: https://security.tensorwave.com/
- group: operate
  title: ''
  type: Contact
  url: https://tensorwave.com/connect
- group: agent
  href: https://artifacts.apis.io/tensorwave/llms/tensorwave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tensorwave-llms.txt
- group: build
  href: https://artifacts.apis.io/tensorwave/packages/tensorwave-packages.yml
  title: ''
  type: Packages
  url: packages/tensorwave-packages.yml
- group: build
  href: https://artifacts.apis.io/tensorwave/packages/tensorwave-packages.yml
  title: ''
  type: SDKs
  url: packages/tensorwave-packages.yml
- group: build
  href: https://artifacts.apis.io/tensorwave/cli/tensorwave-cli.yml
  title: ''
  type: CLI
  url: cli/tensorwave-cli.yml
- group: agent
  href: https://artifacts.apis.io/tensorwave/well-known/tensorwave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tensorwave-well-known.yml
- group: design
  href: https://artifacts.apis.io/tensorwave/conformance/tensorwave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tensorwave-conformance.yml
- group: design
  href: https://artifacts.apis.io/tensorwave/lifecycle/tensorwave-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tensorwave-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tensorwave/changelog/tensorwave-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tensorwave-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tensorwave/security/tensorwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tensorwave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tensorwave/security/tensorwave-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tensorwave-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/tensorwave/terms/tensorwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tensorwave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tensorwave/privacy/tensorwave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tensorwave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tensorwave/compliance/tensorwave-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tensorwave-compliance.yml
- group: other
  href: https://artifacts.apis.io/tensorwave/eligibility/tensorwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tensorwave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tensorwave/ai-preferences/tensorwave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tensorwave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tensorwave/data-license/tensorwave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tensorwave-data-license.yml
created: '2026-08-02'
description: TensorWave is a Las Vegas-headquartered AI cloud provider that builds and operates bare-metal GPU infrastructure exclusively on AMD Instinct accelerators (MI300X, MI325X, MI355X and MI455X) with AMD's open ROCm software stack. The company sells dedicated GPU nodes, high-speed network storage, and managed Slurm and Kubernetes clusters for AI model training, fine-tuning and inference, with observability, job scheduling, alerting and expert support layered on top. Access to the compute platform itself is delivered over SSH, Slurm and Kubernetes rather than a public REST control-plane API. TensorWave's public API surface is ScalarLM, the CC0-licensed unified training-and-inference stack it maintains and sponsors alongside RelationalAI, which exposes an OpenAI-compatible inference endpoint backed by vLLM together with a Megatron-LM training surface from a single deployment.
image: https://cdn.builder.io/api/v1/image/assets%2Ff941d509b8ea45f8972dd215996c7055%2Fdb1d4443bf134999962dbc3ab17eb3e6
layout: provider
modified: '2026-08-02'
name: TensorWave
nav: Providers
network: true
overview: 'TensorWave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Generate API, Health API, Open AI API, and 2 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Cloud Computing, and GPU.


  The TensorWave catalog on APIs.io includes 1 Spectral governance ruleset.


  TensorWave''s developer surface includes documentation, getting-started guide, support, engineering blog, CLI, changelog, and 29 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: TensorWave API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: tensorwave-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.56
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 49.3
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tensorwave/tensorwave-2026-08-17T082314.png
security:
- kind: authentication
  name: TensorWave Authentication
  slug: tensorwave-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: TensorWave Domain Security
  slug: tensorwave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TensorWave Vulnerability Disclosure
  slug: tensorwave-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: TensorWave Trust Center
  slug: tensorwave-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 3
skills:
- name: Run batch inference on a ScalarLM deployment
  slug: tensorwave-batch-inference
  url: https://artifacts.apis.io/tensorwave/skills/tensorwave-batch-inference.md
- name: Fine-tune a model on ScalarLM and publish it to Hugging Face
  slug: tensorwave-fine-tune-and-publish
  url: https://artifacts.apis.io/tensorwave/skills/tensorwave-fine-tune-and-publish.md
- name: Call ScalarLM as an OpenAI-compatible endpoint
  slug: tensorwave-openai-compatible-chat
  url: https://artifacts.apis.io/tensorwave/skills/tensorwave-openai-compatible-chat.md
slug: tensorwave
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Cloud Computing
- GPU
- Infrastructure
- Inference
- Model Training
- High Performance Computing
- Data Center
website: https://tensorwave.com/
---
