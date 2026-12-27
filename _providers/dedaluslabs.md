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
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Dedalus Labs Agentic Access
  operation_count: 52
  slug: dedaluslabs-agentic-access
  summary_line: 52 operations · 27 acting
api_count: 2
apis:
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Dedalus API API from Dedalus Labs — 1 operation(s) for dedalus api.
  name: Dedalus Labs Dedalus API
  phrasing_intents:
  - id: root__get
    intent: Get the API root
    question: What is the root of the Dedalus API?
  phrasing_ops: 1
  slug: dedaluslabs-dedalus-api-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Health API from Dedalus Labs — 1 operation(s) for health.
  name: Dedalus Labs Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check service health
    question: Is the Dedalus service up right now?
  phrasing_ops: 1
  slug: dedaluslabs-health-api
- baseURL: https://dcs.dedaluslabs.ai
  baseurl_source: contract
  description: The Machine Lifecycle API from Dedalus Labs — 18 operation(s) for machine lifecycle.
  name: Dedalus Labs Machine Lifecycle API
  phrasing_intents:
  - id: listMachines
    intent: List machines in an organization
    question: Which machines exist in my organization?
  - id: createMachine
    intent: Create a machine
    question: How do I spin up a new machine with a given memory, storage and vCPU count?
  - id: deleteMachine
    intent: Destroy a machine
    question: How do I permanently destroy a machine?
  - id: getMachine
    intent: Get a machine
    question: What are the current settings of a specific machine?
  - id: patchMachine
    intent: Update a machine's resources
    question: Can I resize an existing machine's memory or storage?
  - id: listMachineArtifacts
    intent: List a machine's artifacts
    question: What artifacts are attached to a machine?
  - id: deleteMachineArtifact
    intent: Delete a machine artifact
    question: How do I remove an artifact from a machine?
  - id: getMachineArtifact
    intent: Get a machine artifact
    question: Can I fetch one artifact from a machine?
  phrasing_ops: 30
  slug: dedaluslabs-machine-lifecycle-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Marketplace API from Dedalus Labs — 6 operation(s) for marketplace.
  name: Dedalus Labs Marketplace API
  phrasing_intents:
  - id: start_onboarding_marketplace_connect_onboard_post
    intent: Start Stripe Express onboarding
    question: How do I create a Stripe Express account for my marketplace seller?
  - id: get_status_marketplace_connect_status_get
    intent: Check Stripe Connect onboarding status
    question: Is my Stripe Connect account ready?
  - id: get_dashboard_marketplace_connect_dashboard_post
    intent: Get the Stripe Express dashboard link
    question: Where do I log in to my Stripe Express account?
  - id: get_payout_balance_marketplace_payouts_balance_get
    intent: Check my payout balance and eligibility
    question: How much can I payout right now?
  - id: request_payout_marketplace_payouts_request_post
    intent: Request an on-demand payout
    question: Can I payout my matured earnings immediately?
  - id: get_stripe_balance_marketplace_stripe_balance_get
    intent: Get the real-time Stripe balance
    question: What does Stripe actually hold in my connected account?
  phrasing_ops: 6
  slug: dedaluslabs-marketplace-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The private API from Dedalus Labs — 1 operation(s) for private.
  name: Dedalus Labs Private API
  phrasing_intents:
  - id: favicon_favicon_ico_get
    intent: Get the browser favicon
    question: Where is the browser favicon served from?
  phrasing_ops: 1
  slug: dedaluslabs-private-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Webhooks API from Dedalus Labs — 1 operation(s) for webhooks.
  name: Dedalus Labs Webhooks API
  phrasing_intents:
  - id: handle_stripe_connect_webhook_v1_webhooks_stripe_connect_post
    intent: Handle Stripe Connect webhooks
    question: How do I verify and process Stripe Connect webhook events?
  phrasing_ops: 1
  slug: dedaluslabs-webhooks-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Audio API from Dedalus Labs — 3 operation(s) for audio.
  name: Dedalus Labs Audio API
  phrasing_intents:
  - id: create_speech_v1_audio_speech_post
    intent: Generate speech from text
    question: How do I turn text into spoken audio?
  - id: create_transcription_v1_audio_transcriptions_post
    intent: Transcribe audio to text
    question: How do I turn an audio recording into text?
  - id: create_translation_v1_audio_translations_post
    intent: Translate audio into English
    question: How do I translate a non-English audio recording into English text?
  phrasing_ops: 3
  slug: dedaluslabs-audio-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Embeddings API from Dedalus Labs — 1 operation(s) for embeddings.
  name: Dedalus Labs Embeddings API
  phrasing_intents:
  - id: create_embeddings_v1_embeddings_post
    intent: Create text embeddings
    question: How do I turn a sentence into vector embeddings?
  phrasing_ops: 1
  slug: dedaluslabs-embeddings-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Images API from Dedalus Labs — 3 operation(s) for images.
  name: Dedalus Labs Images API
  phrasing_intents:
  - id: create_image_v1_images_generations_post
    intent: Generate images from text prompts
    question: How do I generate an image from a text prompt?
  - id: edit_image_v1_images_edits_post
    intent: Edit an image with inpainting
    question: How do I change part of an image with a prompt?
  - id: create_variation_v1_images_variations_post
    intent: Create variations of an image
    question: How do I generate new versions of an existing image?
  phrasing_ops: 3
  slug: dedaluslabs-images-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Models API from Dedalus Labs — 2 operation(s) for models.
  name: Dedalus Labs Models API
  phrasing_intents:
  - id: list_models_v1_models_get
    intent: List available models
    question: Which models from OpenAI, Anthropic, Google and Mistral can my organization use?
  - id: retrieve_model_v1_models__model_id__get
    intent: Get a model's details
    question: What capabilities does a specific model have?
  phrasing_ops: 2
  slug: dedaluslabs-models-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The OCR API from Dedalus Labs — 1 operation(s) for ocr.
  name: Dedalus Labs OCR API
  phrasing_intents:
  - id: process_ocr_v1_ocr_post
    intent: Extract text from a PDF or image
    question: How do I turn a scanned PDF into searchable text?
  phrasing_ops: 1
  slug: dedaluslabs-ocr-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Responses API from Dedalus Labs — 1 operation(s) for responses.
  name: Dedalus Labs Responses API
  phrasing_intents:
  - id: create_response_v1_responses_post
    intent: Create a chat response with MCP tools
    question: How do I send a chat message to a model that can use MCP tools?
  phrasing_ops: 1
  slug: dedaluslabs-responses-api
- baseURL: https://api.dedaluslabs.ai
  baseurl_source: declared
  description: The Chat Completions API from Dedalus Labs — 1 operation(s) for chat completions.
  name: Dedalus Labs Chat Completions API
  phrasing_intents:
  - id: create_chat_completion_v1_chat_completions_post
    intent: Send a chat completion request with tools
    question: How do I send a chat message to an agent and get it to call a tool?
  phrasing_ops: 1
  slug: dedaluslabs-chat-completions-api
arazzos:
- description: Provision a persistent Linux VM, execute a command, read the output, then sleep it to pause billing.
  name: Create a Dedalus Machine, run a command, and sleep it
  slug: dedaluslabs-machine-run-and-sleep
artifact_total: 41
asyncapis:
- description: ''
  name: Dedaluslabs Events
  slug: dedaluslabs-events
collections:
- collection_type: open
  name: Dedalus Audio API
  slug: open-dedaluslabs-audio-api
- collection_type: open
  name: Dedalus Audio Chat API
  slug: open-dedaluslabs-chat-api
- collection_type: open
  name: Dedalus Audio Dedalus API API
  slug: open-dedaluslabs-dedalus-api-api
- collection_type: open
  name: Dedalus Audio Health API
  slug: open-dedaluslabs-health-api
- collection_type: open
  name: Dedalus Audio Images API
  slug: open-dedaluslabs-images-api
- collection_type: open
  name: Dedalus Audio Machine Artifacts API
  slug: open-dedaluslabs-machine-artifacts-api
- collection_type: open
  name: Dedalus Audio Machine Executions API
  slug: open-dedaluslabs-machine-executions-api
- collection_type: open
  name: Dedalus Audio Machine Lifecycle API
  slug: open-dedaluslabs-machine-lifecycle-api
- collection_type: open
  name: Dedalus Audio Machine SSH API
  slug: open-dedaluslabs-machine-ssh-api
- collection_type: open
  name: Dedalus Audio Machine Terminals API
  slug: open-dedaluslabs-machine-terminals-api
- collection_type: open
  name: Dedalus Audio Marketplace API
  slug: open-dedaluslabs-marketplace-api
- collection_type: open
  name: Dedalus Audio OCR API
  slug: open-dedaluslabs-ocr-api
- collection_type: open
  name: Dedalus Audio private API
  slug: open-dedaluslabs-private-api
- collection_type: open
  name: Dedalus Audio V1 API
  slug: open-dedaluslabs-v1-api
- collection_type: open
  name: Dedalus Audio Webhooks API
  slug: open-dedaluslabs-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/dedaluslabs/plans/dedaluslabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dedaluslabs-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dedaluslabs/capabilities/dedaluslabs-capability-edges.yml
  title: Dedalus Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/dedaluslabs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dedaluslabs/overlays/dedaluslabs-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dedaluslabs-agents-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://dedaluslabs.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dedaluslabs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dedaluslabs.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dedaluslabs.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dedaluslabs.ai/dcs/dm/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.dedaluslabs.ai/community/support
- group: company
  title: ''
  type: Blog
  url: https://dedaluslabs.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dedalus-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://dedaluslabs.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dedaluslabs.ai/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dedaluslabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dedaluslabs.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dedaluslabs.ai
- group: operate
  href: https://artifacts.apis.io/dedaluslabs/changelog/dedaluslabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dedaluslabs-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.dedaluslabs.ai/changelog
- group: design
  href: https://artifacts.apis.io/dedaluslabs/lifecycle/dedaluslabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dedaluslabs-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dedaluslabs/authentication/dedaluslabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dedaluslabs-authentication.yml
- group: build
  href: https://artifacts.apis.io/dedaluslabs/packages/dedaluslabs-packages.yml
  title: ''
  type: Packages
  url: packages/dedaluslabs-packages.yml
- group: build
  href: https://artifacts.apis.io/dedaluslabs/packages/dedaluslabs-packages.yml
  title: ''
  type: SDKs
  url: packages/dedaluslabs-packages.yml
- group: build
  href: https://artifacts.apis.io/dedaluslabs/cli/dedaluslabs-cli.yml
  title: ''
  type: CLI
  url: cli/dedaluslabs-cli.yml
- group: agent
  href: https://artifacts.apis.io/dedaluslabs/mcp/dedaluslabs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dedaluslabs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dedaluslabs/llms/dedaluslabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dedaluslabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/dedaluslabs/well-known/dedaluslabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dedaluslabs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dedaluslabs/well-known/dedaluslabs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dedaluslabs-security.txt
- group: design
  href: https://artifacts.apis.io/dedaluslabs/conformance/dedaluslabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dedaluslabs-conformance.yml
- group: design
  href: https://artifacts.apis.io/dedaluslabs/errors/dedaluslabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dedaluslabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dedaluslabs/conventions/dedaluslabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dedaluslabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/dedaluslabs/conventions/dedaluslabs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dedaluslabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/dedaluslabs/data-model/dedaluslabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dedaluslabs-data-model.yml
- group: design
  href: https://artifacts.apis.io/dedaluslabs/asyncapi/dedaluslabs-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/dedaluslabs-events.yml
- group: agent
  href: https://artifacts.apis.io/dedaluslabs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dedaluslabs/arazzo/dedaluslabs-machine-run-and-sleep.yml
  title: Create a Dedalus Machine, run a command, and sleep it
  type: Arazzo
  url: arazzo/dedaluslabs-machine-run-and-sleep.yml
- group: agent
  href: https://artifacts.apis.io/dedaluslabs/agentic-access/dedaluslabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dedaluslabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dedaluslabs/security/dedaluslabs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dedaluslabs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dedaluslabs/security/dedaluslabs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dedaluslabs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dedaluslabs/security/dedaluslabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dedaluslabs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dedaluslabs/terms/dedaluslabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dedaluslabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dedaluslabs/privacy/dedaluslabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dedaluslabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dedaluslabs/eligibility/dedaluslabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dedaluslabs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dedaluslabs/data-license/dedaluslabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dedaluslabs-data-license.yml
created: '2026-07-17'
description: 'Dedalus Labs builds infrastructure for AI agents. It runs two production APIs: the Dedalus Agents API, an OpenAI-compatible MCP gateway that lets you mix and match any model from any provider with tools drawn from the Dedalus MCP marketplace (chat completions, embeddings, audio, images, and OCR through one endpoint); and Dedalus Cloud Services (Dedalus Machines), persistent Linux VMs for agents that start in under a second, preserve their filesystem and memory across sleep/wake, and bill per second with no idle tax. Both APIs authenticate with a Dedalus API key (Bearer or x-api-key), support idempotent mutations, and ship official SDKs in TypeScript, Python, and Go plus a CLI and Terraform provider. Dedalus is a portfolio company of Kindred Ventures.'
finops:
- has_sources: true
  method: derived
  name: Dedalus Labs Finops
  primary_unit: vcpu (per hour)
  service_category: ''
  slug: dedaluslabs-finops
  template: false
image: https://avatars.githubusercontent.com/u/201873775?v=4
layout: provider
mcp_servers:
- description: ''
  name: Dedalus Labs MCP Server
  slug: dedaluslabs-mcp-yml
modified: '2026-09-16'
name: Dedalus Labs
nav: Providers
network: true
overview: 'Dedalus Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Dedalus API, Health API, Machine Lifecycle API, and 10 more. Tagged areas include Company, Artificial Intelligence, Agents, MCP, and LLM.


  The Dedalus Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dedalus Labs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Dedalus Labs Plans Pricing
  plan_count: 6
  slug: dedaluslabs-plans-pricing
- name: Dedalus Labs Price Estimates
  plan_count: 0
  slug: dedaluslabs-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Dedalus Labs API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 9
  slug: dedaluslabs-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.19
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 75.5
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dedaluslabs/dedaluslabs-2026-07-25T211533.png
security:
- kind: authentication
  name: Dedalus Labs Authentication
  slug: dedaluslabs-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Dedalus Labs Domain Security
  slug: dedaluslabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dedalus Labs Vulnerability Disclosure
  slug: dedaluslabs-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Run a chat completion with MCP tools (Dedalus Agents API)
  slug: dedaluslabs-chat-with-mcp-tools
  url: https://artifacts.apis.io/dedaluslabs/skills/dedaluslabs-chat-with-mcp-tools.md
- name: Create a Dedalus Machine and run a command
  slug: dedaluslabs-run-command-on-machine
  url: https://artifacts.apis.io/dedaluslabs/skills/dedaluslabs-run-command-on-machine.md
slug: dedaluslabs
tags:
- Company
- Artificial Intelligence
- Agents
- MCP
- LLM
- Inference
- Gateways
- Compute
- Sandbox
- Developer Tools
website: https://dedaluslabs.ai/
---
