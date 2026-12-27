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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Tenstorrent Agentic Access
  operation_count: 20
  slug: tenstorrent-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: OpenAI-compatible chat completion endpoints
  name: Tenstorrent Chat Completions API
  slug: tenstorrent-chat-completions-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: OpenAI-compatible text embedding endpoints
  name: Tenstorrent Embeddings API
  slug: tenstorrent-embeddings-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: Server health and liveness endpoints
  name: Tenstorrent Health API
  slug: tenstorrent-health-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: OpenAI-compatible image generation, image-to-image, and edit endpoints. Only the route matching the active runner_type is registered at runtime.
  name: Tenstorrent Images API
  slug: tenstorrent-images-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: Prometheus metrics scrape endpoint
  name: Tenstorrent Monitoring API
  slug: tenstorrent-monitoring-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: Text-to-speech audio generation endpoints. Only registered when MODEL_SERVICE=tts.
  name: Tenstorrent Text to speech processing API
  slug: tenstorrent-text-to-speech-processing-api
- baseURL: http://localhost:8000
  baseurl_source: declared
  description: Text-to-video jobs (Wan2.2). Only registered when MODEL_SERVICE=video. POST returns a job id; poll it, download the mp4, cancel or delete it.
  name: Tenstorrent Video API
  slug: tenstorrent-video-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/tenstorrent/agentic-access/tenstorrent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenstorrent-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tenstorrent/plans/tenstorrent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tenstorrent-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tenstorrent/rules/tenstorrent-rules.yml
  title: ''
  type: Spectral
  url: rules/tenstorrent-rules.yml
- group: design
  href: https://artifacts.apis.io/tenstorrent/json-ld/tenstorrent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenstorrent-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenstorrent/vocabulary/tenstorrent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenstorrent-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tenstorrent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenstorrent/data-model/tenstorrent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenstorrent-data-model.yml
- group: build
  href: https://artifacts.apis.io/tenstorrent/cli/tenstorrent-cli.yml
  title: ''
  type: CLI
  url: cli/tenstorrent-cli.yml
- group: operate
  href: https://artifacts.apis.io/tenstorrent/changelog/tenstorrent-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tenstorrent-changelog.yml
- group: design
  href: https://artifacts.apis.io/tenstorrent/conventions/tenstorrent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tenstorrent-conventions.yml
- group: design
  href: https://artifacts.apis.io/tenstorrent/lifecycle/tenstorrent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tenstorrent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tenstorrent/errors/tenstorrent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tenstorrent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tenstorrent/conformance/tenstorrent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenstorrent-conformance.yml
- group: other
  href: https://artifacts.apis.io/tenstorrent/overlays/tenstorrent-tt-media-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tenstorrent-tt-media-server-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tenstorrent/llms/tenstorrent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenstorrent-llms.txt
- group: build
  href: https://artifacts.apis.io/tenstorrent/mcp/tenstorrent-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tenstorrent-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tenstorrent/mcp/tenstorrent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tenstorrent-mcp.yml
- group: other
  href: https://artifacts.apis.io/tenstorrent/hosts/tenstorrent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenstorrent-hosts.yml
- group: build
  href: https://artifacts.apis.io/tenstorrent/integrations/tenstorrent-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tenstorrent-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tenstorrent/vendors/tenstorrent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenstorrent-vendors.yml
- group: build
  href: https://artifacts.apis.io/tenstorrent/packages/tenstorrent-packages.yml
  title: ''
  type: Packages
  url: packages/tenstorrent-packages.yml
- group: auth
  href: https://artifacts.apis.io/tenstorrent/authentication/tenstorrent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenstorrent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tenstorrent/security/tenstorrent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenstorrent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenstorrent.com
- group: other
  title: ''
  type: Hardware
  url: https://tenstorrent.com/hardware/cards
- group: other
  title: ''
  type: Hardware
  url: https://tenstorrent.com/hardware/galaxy
- group: other
  title: ''
  type: Hardware
  url: https://tenstorrent.com/hardware/tt-quietbox
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tenstorrent.com/developers
- group: other
  title: ''
  type: Models
  url: https://tenstorrent.com/developers/models
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tenstorrent.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tenstorrent.com/getting-started/README.html
- group: start
  title: ''
  type: Login
  url: https://console.tenstorrent.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tenstorrent.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tenstorrent.com/
- group: operate
  title: ''
  type: Support
  url: https://tenstorrent.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://tenstorrent.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenstorrent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenstorrent.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://tenstorrent.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://tenstorrent.com/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tenstorrent
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tenstorrent/tt-metal
- group: other
  title: ''
  type: Compiler
  url: https://github.com/tenstorrent/tt-forge
- group: other
  title: ''
  type: Compiler
  url: https://github.com/tenstorrent/tt-mlir
- group: other
  title: ''
  type: Compiler
  url: https://github.com/tenstorrent/tt-xla
- group: other
  title: ''
  type: InferenceServer
  url: https://github.com/tenstorrent/tt-inference-server
- group: other
  title: ''
  type: Debugger
  url: https://github.com/tenstorrent/tt-exalens
- group: other
  title: ''
  type: Simulator
  url: https://github.com/tenstorrent/polaris
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/tenstorrent
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@tenstorrentinc
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/tenstorrent-inc./
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tenstorrent
- group: other
  title: ''
  type: Email
  url: mailto:ospo@tenstorrent.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/tt-studio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/tt-llama.cpp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/tt-awesome
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/tt-model-manager
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/tt-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/tt-operator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/tt-eltwise-accuracy-report
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tenstorrent/harbor
created: '2026-05-23'
description: Tenstorrent (Tenstorrent AI ULC) is an AI computing company that designs RISC-V based AI accelerators and licenses its IP, selling Blackhole and Wormhole PCIe cards, the TT-QuietBox workstation and the Tenstorrent Galaxy scalable AI-compute server. It ships an open-source software stack - TT-Metalium and TT-NN for low-level kernels and operators, the TT-Forge, TT-MLIR and TT-XLA compilers for PyTorch, JAX and ONNX models, and the TT-Inference-Server and TT-Studio tools for serving models. Tenstorrent also operates Tenstorrent Cloud, with a Cloud Console (GitHub or Google sign-in) and a Cloud API for hosted model inference whose availability is reported on a public status page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenstorrent.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 13
  slug: tenstorrent-chat-completion-request
- name: ImageGenerateRequest
  property_count: 19
  slug: tenstorrent-image-generate-request
- name: ReadyResponse
  property_count: 6
  slug: tenstorrent-ready-response
- name: VideoGenerateRequest
  property_count: 11
  slug: tenstorrent-video-generate-request
- name: VideoI2VGenerateRequest
  property_count: 12
  slug: tenstorrent-video-i2-vgenerate-request
- name: VideoJob
  property_count: 8
  slug: tenstorrent-video-job
jsonld:
- class_count: 27
  name: Tenstorrent Context
  property_count: 84
  slug: tenstorrent-context
layout: provider
mcp_servers:
- description: 'Official Tenstorrent MCP server (Apache-2.0, in the tenstorrent GitHub org) that shares a single Tenstorrent device between developers and AI agents: a broker queues jobs and runs them one at a time, '
  name: Tenstorrent MCP Server
  slug: tt-device-mcp
modified: '2026-12-10'
name: Tenstorrent
nav: Providers
network: true
overview: 'Tenstorrent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Chat Completions API, Embeddings API, Health API, and 4 more. Tagged areas include AI Hardware, RISC-V, Accelerator, Open Source, and Compilers.


  The Tenstorrent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tenstorrent''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, FAQ, and 55 more developer resources.'
plans:
- name: Tenstorrent Plans Pricing
  plan_count: 7
  slug: tenstorrent-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Tenstorrent Rate Limits
  slug: tenstorrent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Tenstorrent API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 5
  slug: tenstorrent-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.72
  coverage:
    artifact_dirs: 34
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 66.9
    discoverability: 63.3
    operational_transparency: 33.3
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tenstorrent/tenstorrent-2026-06-20T195122.png
security:
- kind: authentication
  name: Tenstorrent Authentication
  slug: tenstorrent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tenstorrent Domain Security
  slug: tenstorrent-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: tenstorrent-chat-completion
  slug: tenstorrent-chat-completion
  url: https://artifacts.apis.io/tenstorrent/skills/tenstorrent-chat-completion.md
- name: tenstorrent-embeddings-and-speech
  slug: tenstorrent-embeddings-and-speech
  url: https://artifacts.apis.io/tenstorrent/skills/tenstorrent-embeddings-and-speech.md
- name: tenstorrent-generate-image
  slug: tenstorrent-generate-image
  url: https://artifacts.apis.io/tenstorrent/skills/tenstorrent-generate-image.md
- name: tenstorrent-generate-video
  slug: tenstorrent-generate-video
  url: https://artifacts.apis.io/tenstorrent/skills/tenstorrent-generate-video.md
- name: tenstorrent-operate-server
  slug: tenstorrent-operate-server
  url: https://artifacts.apis.io/tenstorrent/skills/tenstorrent-operate-server.md
slug: tenstorrent
tags:
- AI Hardware
- RISC-V
- Accelerator
- Open Source
- Compilers
- MLIR
- PyTorch
- JAX
- SDK
- Data Center
- Analog
- Signal Processing
- Data Converters
- ASIC
website: https://tenstorrent.com
---
