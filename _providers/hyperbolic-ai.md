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
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Hyperbolic Agentic Access
  operation_count: 5
  slug: hyperbolic-ai-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 5
apis:
- description: Decentralized on-demand GPU compute marketplace renting idle H100, H200, A100, and RTX 4090 capacity from third-party suppliers. Pricing starts at $0.50/GPU/hr (RTX 4090), $1.39-$1.49/hr (H100), up to
  name: Hyperbolic GPU Marketplace API
  slug: hyperbolic-marketplace-api
- baseURL: https://api.hyperbolic.xyz/v1
  baseurl_source: spec
  description: Text-to-speech audio endpoint
  name: Hyperbolic Audio Generation API
  phrasing_intents:
  - id: generateAudio
    intent: Generate speech from text
    question: How do I turn a script into natural-sounding speech?
  phrasing_ops: 1
  slug: hyperbolic-ai-audio-generation-api
- baseURL: https://api.hyperbolic.xyz/v1
  baseurl_source: spec
  description: Generate chat-style completions from open-source LLMs
  name: Hyperbolic Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Generate a chat completion with an open-source LLM
    question: How do I get a chat reply from Llama 3.1 or Qwen 2.5 over Hyperbolic?
  phrasing_ops: 1
  slug: hyperbolic-ai-chat-completions-api
- baseURL: https://api.hyperbolic.xyz/v1
  baseurl_source: spec
  description: Legacy base-model text completion endpoint
  name: Hyperbolic Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text completion from a base model
    question: How do I get a base model to continue a prompt without an instruction?
  phrasing_ops: 1
  slug: hyperbolic-ai-completions-api
- baseURL: https://api.hyperbolic.xyz/v1
  baseurl_source: spec
  description: Text-to-image diffusion endpoint
  name: Hyperbolic Image Generation API
  phrasing_intents:
  - id: generateImage
    intent: Generate an image from a text prompt
    question: How do I turn a text prompt into a picture with Hyperbolic?
  phrasing_ops: 1
  slug: hyperbolic-ai-image-generation-api
- baseURL: https://api.hyperbolic.xyz/v1
  baseurl_source: spec
  description: List available inference models
  name: Hyperbolic Models API
  phrasing_intents:
  - id: listModels
    intent: List models available for inference
    question: Which models can I call for chat, completion, image, vision or audio right now?
  phrasing_ops: 1
  slug: hyperbolic-ai-models-api
- description: OpenAI-compatible inference API for 25+ open-source models. Surfaces include text chat, vision, image generation (FLUX, Stable Diffusion, LoRA adapters), and audio (Melo TTS). Pay-as-you-go from $0.00
  name: Hyperbolic Serverless Inference API
  slug: hyperbolic-ai-serverless-inference-api
- description: Bare-metal GPU rental with SSH access for full control. Hourly rates from $1.39-$1.99 with no long-term commitments. Reserved clusters available monthly/annually with up to 40% discount.
  name: Hyperbolic On-Demand GPU API
  slug: hyperbolic-ai-on-demand-gpu-api
arazzos:
- description: Use an LLM to craft a vivid image prompt, then render it with a diffusion model.
  name: Hyperbolic Chat To Image
  slug: hyperbolic-ai-chat-to-image-workflow
- description: Generate an assistant reply with an LLM, then narrate it with text-to-speech.
  name: Hyperbolic Chat To Speech
  slug: hyperbolic-ai-chat-to-speech-workflow
- description: List the live model catalog, pick a chat model, and run a chat completion against it.
  name: Hyperbolic Discover Model And Chat
  slug: hyperbolic-ai-discover-model-and-chat-workflow
- description: List the catalog and run a base-model text completion against a non-instruct model.
  name: Hyperbolic Discover Model And Complete
  slug: hyperbolic-ai-discover-model-and-complete-workflow
- description: Render an image with diffusion, then describe it with a vision LLM and narrate the caption.
  name: Hyperbolic Generate And Describe Image
  slug: hyperbolic-ai-generate-and-describe-image-workflow
- description: Render an image, judge it with a vision model, and re-render once if it fails QA.
  name: Hyperbolic Image Prompt QA Loop
  slug: hyperbolic-ai-image-prompt-qa-workflow
- description: List models, write a short story, illustrate it, and narrate it across four endpoints.
  name: Hyperbolic Multimodal Story
  slug: hyperbolic-ai-multimodal-story-workflow
- description: Confirm a reasoning model, summarize a topic with it, and narrate the summary.
  name: Hyperbolic Research Summarize And Narrate
  slug: hyperbolic-ai-research-summarize-narrate-workflow
- description: Run an OpenAI-compatible tool call and feed the tool result back for a final answer.
  name: Hyperbolic Tool Calling Roundtrip
  slug: hyperbolic-ai-tool-calling-roundtrip-workflow
artifact_total: 68
collections:
- collection_type: postman
  name: Hyperbolic Audio Generation API
  slug: postman-hyperbolic-audio-generation-api
- collection_type: postman
  name: Hyperbolic Chat Completions API
  slug: postman-hyperbolic-chat-completions-api
- collection_type: postman
  name: Hyperbolic Completions API
  slug: postman-hyperbolic-completions-api
- collection_type: postman
  name: Hyperbolic Image Generation API
  slug: postman-hyperbolic-image-generation-api
- collection_type: postman
  name: Hyperbolic Models API
  slug: postman-hyperbolic-models-api
- collection_type: open
  name: Hyperbolic Audio Generation API
  slug: open-hyperbolic-ai-audio-generation-api
- collection_type: open
  name: Hyperbolic Audio Generation Chat Completions API
  slug: open-hyperbolic-ai-chat-completions-api
- collection_type: open
  name: Hyperbolic Audio Generation Completions API
  slug: open-hyperbolic-ai-completions-api
- collection_type: open
  name: Hyperbolic Audio Generation Image Generation API
  slug: open-hyperbolic-ai-image-generation-api
- collection_type: open
  name: Hyperbolic Audio Generation Models API
  slug: open-hyperbolic-ai-models-api
- collection_type: open
  name: Hyperbolic Audio Generation API
  slug: open-hyperbolic-audio-generation-api
- collection_type: open
  name: Hyperbolic Chat Completions API
  slug: open-hyperbolic-chat-completions-api
- collection_type: open
  name: Hyperbolic Completions API
  slug: open-hyperbolic-completions-api
- collection_type: open
  name: Hyperbolic Image Generation API
  slug: open-hyperbolic-image-generation-api
- collection_type: open
  name: Hyperbolic Models API
  slug: open-hyperbolic-models-api
common:
- group: agent
  href: https://artifacts.apis.io/hyperbolic-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hyperbolic-ai/well-known/hyperbolic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperbolic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hyperbolic-ai/overlays/hyperbolic-ai-audio-generation-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hyperbolic-ai-audio-generation-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hyperbolic-ai/llms/hyperbolic-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperbolic-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hyperbolic-ai/a2a/hyperbolic-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hyperbolic-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/hyperbolic-ai/hosts/hyperbolic-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperbolic-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hyperbolic-ai/vendors/hyperbolic-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperbolic-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/hyperbolic-ai/packages/hyperbolic-ai-packages.yml
  title: ''
  type: Packages
  url: packages/hyperbolic-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hyperbolic.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hyperbolic.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.hyperbolic.ai/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hyperbolic.ai/docs/on-demand/pricing
- group: other
  href: https://artifacts.apis.io/hyperbolic-ai/capabilities/hyperbolic-ai-capability-edges.yml
  title: Hyperbolic Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperbolic-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/rules/hyperbolic-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperbolic-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/rules/hyperbolic-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperbolic-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/data-model/hyperbolic-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperbolic-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/errors/hyperbolic-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperbolic-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/conformance/hyperbolic-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperbolic-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/hyperbolic-ai/integrations/hyperbolic-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hyperbolic-ai-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.hyperbolic.ai/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/HyperbolicLabs/hyperbolic-cli/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/HyperbolicLabs/hyperbolic-cli/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/HyperbolicLabs/hyperbolic-cli/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/hyperbolic-ai/agentic-access/hyperbolic-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hyperbolic-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hyperbolic-ai/security/hyperbolic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperbolic-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hyperbolic-ai/authentication/hyperbolic-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperbolic-ai-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hyperbolic/overview
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-chat-to-image-workflow.yml
  title: Hyperbolic Chat To Image
  type: Arazzo
  url: arazzo/hyperbolic-ai-chat-to-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-chat-to-speech-workflow.yml
  title: Hyperbolic Chat To Speech
  type: Arazzo
  url: arazzo/hyperbolic-ai-chat-to-speech-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-discover-model-and-chat-workflow.yml
  title: Hyperbolic Discover Model And Chat
  type: Arazzo
  url: arazzo/hyperbolic-ai-discover-model-and-chat-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-discover-model-and-complete-workflow.yml
  title: Hyperbolic Discover Model And Complete
  type: Arazzo
  url: arazzo/hyperbolic-ai-discover-model-and-complete-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-generate-and-describe-image-workflow.yml
  title: Hyperbolic Generate And Describe Image
  type: Arazzo
  url: arazzo/hyperbolic-ai-generate-and-describe-image-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-image-prompt-qa-workflow.yml
  title: Hyperbolic Image Prompt QA Loop
  type: Arazzo
  url: arazzo/hyperbolic-ai-image-prompt-qa-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-multimodal-story-workflow.yml
  title: Hyperbolic Multimodal Story
  type: Arazzo
  url: arazzo/hyperbolic-ai-multimodal-story-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-research-summarize-narrate-workflow.yml
  title: Hyperbolic Research Summarize And Narrate
  type: Arazzo
  url: arazzo/hyperbolic-ai-research-summarize-narrate-workflow.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/arazzo/hyperbolic-ai-tool-calling-roundtrip-workflow.yml
  title: Hyperbolic Tool Calling Roundtrip
  type: Arazzo
  url: arazzo/hyperbolic-ai-tool-calling-roundtrip-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.hyperbolic.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hyperbolic.ai/
- group: docs
  title: Platform Overview
  type: Documentation
  url: https://docs.hyperbolic.ai/overview
- group: docs
  title: Platform Comparison
  type: Documentation
  url: https://docs.hyperbolic.ai/overview/platform-comparison
- group: docs
  title: Serverless Inference Overview
  type: Documentation
  url: https://docs.hyperbolic.ai/inference/overview
- group: start
  title: Serverless Inference Quick Start
  type: GettingStarted
  url: https://docs.hyperbolic.ai/inference/quickstart
- group: docs
  title: On-Demand GPU Overview
  type: Documentation
  url: https://docs.hyperbolic.ai/on-demand/overview
- group: start
  title: On-Demand GPU Quick Start
  type: GettingStarted
  url: https://docs.hyperbolic.ai/on-demand/quickstart
- group: docs
  title: Reserved Clusters Overview
  type: Documentation
  url: https://docs.hyperbolic.ai/reserved/overview
- group: start
  title: Hyperbolic Console
  type: Signup
  url: https://app.hyperbolic.ai/
- group: docs
  title: API Keys
  type: Documentation
  url: https://app.hyperbolic.ai/settings/api-keys
- group: start
  title: Inference Playground
  type: Sandbox
  url: https://app.hyperbolic.ai/models
- group: company
  title: ''
  type: Blog
  url: https://www.hyperbolic.ai/blog
- group: company
  title: ''
  type: AboutUs
  url: https://www.hyperbolic.ai/about
- group: company
  title: ''
  type: Careers
  url: https://www.hyperbolic.ai/careers
- group: company
  title: Hyperbolic Jobs
  type: Careers
  url: https://jobs.ashbyhq.com/hyperbolic
- group: company
  title: Media Kit
  type: PressKit
  url: https://www.hyperbolic.ai/media-kit
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hyperbolic.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hyperbolic.ai/terms-of-use
- group: operate
  title: Contact
  type: ContactForm
  url: mailto:contact@hyperbolic.ai
- group: operate
  title: Sales
  type: ContactForm
  url: mailto:sales@hyperbolic.ai
- group: operate
  title: Support
  type: Support
  url: mailto:support@hyperbolic.ai
- group: operate
  title: Sales Demo
  type: ContactForm
  url: https://calendly.com/d/cq79-jyv-jg4/hyperbolic-sales-demo
- group: company
  title: X / Twitter
  type: Twitter
  url: https://twitter.com/hyperbolic_labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperbolic-labs/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@hyperboliclabs
- group: build
  title: Hyperbolic Labs GitHub
  type: GitHubOrganization
  url: https://github.com/HyperbolicLabs
- group: other
  title: Hyper-dOS (Distributed Operating System)
  type: OpenSourceProject
  url: https://github.com/HyperbolicLabs/Hyper-dOS
- group: build
  title: Hyperbolic AgentKit
  type: SDKs
  url: https://github.com/HyperbolicLabs/Hyperbolic-AgentKit
- group: build
  title: Hyperbolic TypeScript Projects
  type: SDKs
  url: https://github.com/HyperbolicLabs/hyperbolic-ts
- group: build
  title: Hyperbolic MCP Server
  type: Tools
  url: https://github.com/HyperbolicLabs/hyperbolic-mcp
- group: build
  title: Hyperbolic CLI
  type: Tools
  url: https://github.com/HyperbolicLabs/hyperbolic-cli
- group: build
  title: Homebrew Tap for Hyperbolic CLI
  type: Tools
  url: https://github.com/HyperbolicLabs/homebrew-hyperbolic
- group: build
  title: Hyperbolic Gradio Integration
  type: SDKs
  url: https://github.com/HyperbolicLabs/hyperbolic-gradio
- group: build
  title: Hyperbolic x402 (Coinbase) Chat Completions
  type: Tools
  url: https://github.com/HyperbolicLabs/hyperbolic-x402
- group: build
  title: SkyPilot Fork
  type: Tools
  url: https://github.com/HyperbolicLabs/skypilot
- group: build
  title: SkyPilot Catalog
  type: Tools
  url: https://github.com/HyperbolicLabs/skypilot-catalog
- group: other
  title: Jungle Protocol
  type: OpenSourceProject
  url: https://github.com/HyperbolicLabs/jungle.proto
- group: build
  title: Inference Benchmarks
  type: CodeExamples
  url: https://github.com/HyperbolicLabs/inference-benchmarks
- group: operate
  title: Public Feature Requests
  type: Forums
  url: https://github.com/HyperbolicLabs/feature-requests
- group: docs
  title: Hyperbolic on Hugging Face Inference Providers
  type: Documentation
  url: https://huggingface.co/docs/inference-providers/en/providers/hyperbolic
- group: other
  title: API Base URL
  type: ApiBaseURL
  url: https://api.hyperbolic.xyz/v1
- group: commercial
  href: https://artifacts.apis.io/hyperbolic-ai/plans/hyperbolic-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperbolic-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hyperbolic-ai/rate-limits/hyperbolic-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperbolic-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperbolic-ai/finops/hyperbolic-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/hyperbolic-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/vocabulary/hyperbolic-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperbolic-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hyperbolic-ai/rules/hyperbolic-ai-rules.yml
  title: ''
  type: SpectralRules
  url: rules/hyperbolic-ai-rules.yml
- group: commercial
  href: https://artifacts.apis.io/hyperbolic-ai/data-license/hyperbolic-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hyperbolic-ai-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: Documentation is served as a JavaScript‑rendered SPA; raw markdown pages are not publicly reachable.
  evidence:
  - status: 404
    url: https://docs.hyperbolic.ai/overview/overview.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: Hyperbolic is an open-access AI cloud and decentralized GPU marketplace serving 200,000+ builders with affordable inference and bare-metal compute. The platform combines a serverless OpenAI-compatible inference API spanning 25+ open-source LLMs (including the only public Llama-3.1-405B-Base in BF16), image and audio models, with an on-demand GPU rental marketplace aggregating idle H100 / H200 / A100 / RTX 4090 capacity from third-party suppliers at 3-10x lower cost than hyperscalers. Reserved clusters, dedicated endpoints, an OpenAI-drop-in Python and TypeScript SDK, a Go CLI, an MCP server, the Hyperbolic AgentKit, the open-source Hyper-dOS distributed operating system, and Coinbase x402 crypto payments round out the stack.
examples:
- key_count: 2
  name: Hyperbolic Audio Generation Example
  slug: hyperbolic-audio-generation-example
- key_count: 2
  name: Hyperbolic Chat Completion Example
  slug: hyperbolic-chat-completion-example
- key_count: 2
  name: Hyperbolic Image Generation Example
  slug: hyperbolic-image-generation-example
- key_count: 2
  name: Hyperbolic Models List Example
  slug: hyperbolic-models-list-example
features:
- OpenAI-compatible REST API at https://api.hyperbolic.xyz/v1 — drop-in replacement requiring only api_key and base_url changes
- 25+ open-source inference models — Llama 3.1 8B/70B/405B, Qwen 2.5, DeepSeek V3, DeepSeek R1, Hermes 3, Mistral, Llama 3.2 Vision, Qwen2-VL
- Only public provider serving Llama-3.1-405B-Base in BF16 (high-throughput precision) and FP8 (low-latency)
- Image generation with Stable Diffusion XL, SD 3.5, FLUX.1 (sunset), ControlNet, custom LoRAs from $0.0025/image
- Audio generation (Melo TTS sunset, Whisper coming soon) from $0.001 per 1000 characters
- Decentralized GPU marketplace renting H100, H200, A100, RTX 4090 from third-party suppliers
- On-demand instances deploy in under 1 minute — up to 75% cheaper than AWS / Azure / GCP
- Reserved clusters with volume discounts up to 40% on 3-12 month commitments
- Dedicated single-tenant endpoints for high-throughput inference workloads
- Streaming, tool/function calling, structured JSON output, vision input on supported models
- Python SDK and TypeScript SDK fully OpenAI-compatible
- Hyperbolic CLI (Go) distributed via Homebrew tap
- Model Context Protocol (MCP) server for Claude integration
- Hyperbolic AgentKit — Python agent framework
- Hyper-dOS — open-source Distributed Operating System for GPU orchestration
- Coinbase x402 payment integration for crypto-native chat completions
- Crypto payment support (USDC, USDT, DAI) alongside credit cards
- Hugging Face Inference Providers integration
- Three usage tiers — Basic (60 RPM, free), Pro (600 RPM, $5+ deposit), Enterprise (unlimited, sales)
- 200,000+ builder community
- Marketplace platform fee of 10% on GPU rental income
finops:
- has_sources: true
  method: generated
  name: Hyperbolic Finops
  primary_unit: token
  service_category: AI and Machine Learning
  slug: hyperbolic-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hyperbolic-ai.png
json_schemas:
- name: Hyperbolic Chat Completion
  property_count: 0
  slug: hyperbolic-chat-completion
jsonld:
- class_count: 0
  name: Hyperbolic Ai Context
  property_count: 8
  slug: hyperbolic-ai-context
layout: provider
modified: '2026-05-25'
name: Hyperbolic
nav: Providers
network: true
overview: 'Hyperbolic publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Audio Generation API, Chat Completions API, Completions API, and 5 more. Tagged areas include Artificial Intelligence, Compute, Decentralized, DePIN, and GPU.


  The Hyperbolic catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Hyperbolic''s developer surface includes signup flow, pricing, authentication, developer portal, documentation, getting-started guide, sandbox, and 77 more developer resources.'
plans:
- name: Hyperbolic Plans Pricing
  plan_count: 16
  slug: hyperbolic-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Hyperbolic Rate Limits
  slug: hyperbolic-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Hyperbolic — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: hyperbolic-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Hyperbolic API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 7
  slug: hyperbolic-ai-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 17.9
      score: 21.7
      weight: 0.15
    - against: base
      contribution: -3.13
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.03
  coverage:
    artifact_dirs: 41
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 71.2
    developer_ergonomics: 63.4
    discoverability: 69.6
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 25.0
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hyperbolic-ai/hyperbolic-ai-2026-06-20T183118.png
security:
- kind: authentication
  name: Hyperbolic Authentication
  slug: hyperbolic-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hyperbolic Domain Security
  slug: hyperbolic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: chat-completion
  slug: hyperbolic-ai-chat-completion
  url: https://artifacts.apis.io/hyperbolic-ai/skills/hyperbolic-ai-chat-completion.md
slug: hyperbolic-ai
tags:
- Artificial Intelligence
- Compute
- Decentralized
- DePIN
- GPU
- Image Generation
- Inference
- LLM
- Marketplace
- Open Source
website: https://www.hyperbolic.ai/
---
