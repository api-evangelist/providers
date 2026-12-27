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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Decart Agentic Access
  operation_count: 20
  slug: decart-agentic-access
  summary_line: 20 operations · 14 acting
api_count: 1
apis:
- description: A gRPC session protocol for Oasis 3 Preview, Decart's promptable real-time world model. A client initializes a session, sets a scene with a text prompt, then loops Infer calls that submit four driving
  name: Decart Oasis Action-to-Video (gRPC)
  slug: decart-oasis-a2v
- description: 'A hosted, unauthenticated Model Context Protocol server at docs.platform.decart.ai/mcp that exposes the Decart API Platform documentation to agents. Three tools: full-text search across the knowledge '
  name: Decart Documentation MCP Server
  slug: decart-docs-mcp
- baseURL: https://api.decart.ai
  baseurl_source: declared
  description: The Client API from Decart — 1 operation(s) for client.
  name: Decart Client API
  phrasing_intents:
  - id: create_client_token_v1_client_tokens_post
    intent: Create a client session token
    question: How does a client get an ephemeral token for a session?
  phrasing_ops: 1
  slug: decart-client-api
- baseURL: https://api.decart.ai
  baseurl_source: declared
  description: The Files API from Decart — 2 operation(s) for files.
  name: Decart Files API
  phrasing_intents:
  - id: list_files_v1_files_get
    intent: List uploaded files
    question: Which files have I uploaded to Decart?
  - id: upload_file_v1_files_post
    intent: Upload a file
    question: How do I upload an image so I can reuse it across generations?
  - id: get_file_metadata_v1_files__file_id__get
    intent: Get an uploaded file's metadata
    question: What metadata is stored for an uploaded file?
  - id: delete_file_v1_files__file_id__delete
    intent: Delete an uploaded file
    question: How do I delete a file I uploaded early?
  - id: get_file_by_md5_v1_files_by_md5__md5__get
    intent: Find a file by its MD5 hash
    question: Can I find an uploaded file when I only know its MD5 hash?
  phrasing_ops: 5
  slug: decart-files-api
- baseURL: https://api.decart.ai
  baseurl_source: declared
  description: The Generate API from Decart — 4 operation(s) for generate.
  name: Decart Generate API
  phrasing_intents:
  - id: lucy_image_2_generate
    intent: Edit an image with Lucy Image 2
    question: Can I edit an existing image with the Lucy Image 2 model?
  - id: lucy_image_latest_generate
    intent: Edit an image with the latest Lucy Image model
    question: Can I edit an image with the newest Lucy Image model?
  phrasing_ops: 2
  slug: decart-generate-api
- baseURL: https://api.decart.ai
  baseurl_source: declared
  description: The Jobs API from Decart — 43 operation(s) for jobs.
  name: Decart Jobs API
  phrasing_intents:
  - id: lucy_restyle_2_job
    intent: Restyle a video with Lucy Restyle 2
    question: Can I restyle a video with Lucy Restyle 2 using a reference image?
  - id: lucy_2_5_job
    intent: Edit a video with Lucy 2.5
    question: Can I turn off self-anchoring when editing a video with Lucy 2.5?
  - id: lucy_2_1_job
    intent: Edit a video with Lucy 2.1
    question: What does Lucy 2.1 need to edit a video?
  - id: lucy_vton_3_5_job
    intent: Edit a video with Lucy VTON 3.5
    question: Can I try on clothes in a video with Lucy VTON 3.5?
  - id: lucy_vton_3_6_job
    intent: Run a video virtual try-on with Lucy VTON 3.6
    question: How do I put clothing on a person in a video with Lucy VTON 3.6?
  - id: get_job_v1_jobs__job_id__get
    intent: Check a video editing job's status
    question: Has my video editing job finished?
  - id: get_job_content_v1_jobs__job_id__content_get
    intent: Download a completed video editing job's result
    question: How do I download the finished video from a job?
  - id: lucy_latest_job
    intent: Edit a video with the latest Lucy model
    question: Can I edit a video with the newest Lucy model?
  phrasing_ops: 10
  slug: decart-jobs-api
- baseURL: https://api.decart.ai
  baseurl_source: declared
  description: The Models API from Decart — 1 operation(s) for models.
  name: Decart Models API
  phrasing_intents:
  - id: resolve_model_aliases
    intent: Resolve public model aliases to IDs
    question: How do I turn a public model name like gpt-3.5 into its canonical model ID?
  phrasing_ops: 1
  slug: decart-models-api
- baseURL: https://api.decart.ai
  baseurl_source: declared
  description: The realtime video transformation surface. A client opens a WebRTC session (LiveKit-managed transport) against a Lucy realtime model and streams camera or video frames in; the model returns transforme
  name: Decart Realtime API
  phrasing_intents:
  - id: get_realtime_quota_v1_realtime_quota_get
    intent: Check realtime session quota
    question: How many concurrent realtime sessions can my account have?
  phrasing_ops: 1
  slug: decart-realtime-api
artifact_total: 24
collections:
- collection_type: open
  name: Decart API
  slug: open-decart-api-openapi-original
- collection_type: open
  name: Decart API
  slug: open-decart-platform-openapi-original
common:
- group: other
  href: https://artifacts.apis.io/decart/capabilities/decart-capability-edges.yml
  title: Decart Business Capability Map
  type: CapabilityMap
  url: capabilities/decart-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/decart/agentic-access/decart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/decart/security/decart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decart.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.decart.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.platform.decart.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.platform.decart.ai/api-reference/lucy-25
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.platform.decart.ai/getting-started/quickstart
- group: start
  title: ''
  type: Quickstart
  url: https://docs.platform.decart.ai/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://decart.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DecartAI
- group: operate
  title: ''
  type: Support
  url: mailto:contact@decart.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.platform.decart.ai/getting-started/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.decart.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.platform.decart.ai/resources/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.platform.decart.ai/resources/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.platform.decart.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.decart.ai/
- group: agent
  href: https://artifacts.apis.io/decart/llms/decart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decart-llms.txt
- group: other
  href: https://artifacts.apis.io/decart/a2a/decart-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/decart-a2a.yml
- group: agent
  href: https://artifacts.apis.io/decart/mcp/decart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/decart-mcp.yml
- group: build
  href: https://artifacts.apis.io/decart/mcp/decart-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/decart-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/decart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/decart/packages/decart-packages.yml
  title: ''
  type: Packages
  url: packages/decart-packages.yml
- group: build
  href: https://artifacts.apis.io/decart/packages/decart-packages.yml
  title: ''
  type: SDKs
  url: packages/decart-packages.yml
- group: auth
  href: https://artifacts.apis.io/decart/authentication/decart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decart-authentication.yml
- group: design
  href: https://artifacts.apis.io/decart/conventions/decart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decart-conventions.yml
- group: design
  href: https://artifacts.apis.io/decart/errors/decart-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/decart-problem-types.yml
- group: design
  href: https://artifacts.apis.io/decart/lifecycle/decart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/decart-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/decart/changelog/decart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/decart-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/decart/plans/decart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/decart/rate-limits/decart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decart-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/decart/sandbox/decart-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/decart-sandbox.yml
- group: other
  title: ''
  type: Playground
  url: https://oasis3-preview.decart.ai/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://docs.platform.decart.ai/resources/aup
- group: other
  title: ''
  type: DPA
  url: https://docs.platform.decart.ai/resources/dpa
- group: operate
  title: ''
  type: FAQ
  url: https://docs.platform.decart.ai/resources/faq
- group: build
  href: https://artifacts.apis.io/decart/examples/decart-examples.yml
  title: ''
  type: Examples
  url: examples/decart-examples.yml
- group: build
  title: ''
  type: Examples
  url: https://docs.platform.decart.ai/examples/overview
- group: design
  href: https://artifacts.apis.io/decart/conformance/decart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decart-conformance.yml
- group: design
  href: https://artifacts.apis.io/decart/data-model/decart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decart-data-model.yml
- group: agent
  href: https://artifacts.apis.io/decart/well-known/decart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decart-well-known.yml
- group: other
  href: https://artifacts.apis.io/decart/overlays/decart-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/decart-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/decart/grpc/decart-a2v.proto
  title: ''
  type: Protobuf
  url: grpc/decart-a2v.proto
- group: commercial
  href: https://artifacts.apis.io/decart/terms/decart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/decart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/decart/privacy/decart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/decart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/decart/eligibility/decart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/decart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/decart/ai-preferences/decart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/decart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/decart/data-license/decart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/decart-data-license.yml
created: '2026-08-01'
description: 'Decart is an AI research lab and API platform building real-time world models — foundation models that generate and transform video frame-by-frame as they are watched. Its Decart API Platform (platform.decart.ai) exposes the Lucy family of realtime and batch video/image models plus the Oasis promptable world model through three surfaces: a Realtime API that edits a live WebRTC camera or video stream with text prompts and reference images, a Queue API that submits asynchronous video jobs and polls them to completion, and a Process API for synchronous image editing. The platform ships first-party JavaScript, Python, Swift and Android SDKs, ephemeral client tokens for browser and mobile apps, a Files API for reusable reference images, and a gRPC action-to-video session protocol for Oasis 3 Preview. Pricing is pay-as-you-go and metered per generated second (video and realtime) or per generation (images).'
finops:
- has_sources: true
  method: derived
  name: Decart Finops
  primary_unit: second of active generation
  service_category: ''
  slug: decart-finops
  template: false
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: 'Decart publishes a hosted, remote MCP server on its documentation host. It is a documentation-knowledge server, not a wrapper over the Decart REST API: its three tools search and query the Decart API '
  name: Decart MCP Server
  slug: decart-api-platform-docs
modified: '2026-08-01'
name: Decart
nav: Providers
network: true
overview: 'Decart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Client API, Files API, Generate API, and 5 more. Tagged areas include Artificial Intelligence, Machine Learning, Video, Video Generation, and Video Editing.


  The Decart catalog on APIs.io includes 1 Spectral governance ruleset.


  Decart''s developer surface includes documentation, API reference, getting-started guide, quickstart, engineering blog, support, pricing, and 42 more developer resources.'
plans:
- name: Decart Plans Pricing
  plan_count: 6
  slug: decart-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Decart Rate Limits
  slug: decart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Decart API Rules
  rule_count: 47
  severity_counts:
    error: 30
    hint: 0
    info: 4
    warn: 13
  slug: decart-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.58
  coverage:
    artifact_dirs: 42
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 76.7
    discoverability: 71.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/decart/decart-2026-08-07T164225.png
security:
- kind: authentication
  name: Decart Authentication
  slug: decart-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Decart Domain Security
  slug: decart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: Edit an image synchronously with the Decart Process API
  slug: decart-edit-image-process
  url: https://artifacts.apis.io/decart/skills/decart-edit-image-process.md
- name: Edit a video with the Decart Queue API
  slug: decart-edit-video-queue
  url: https://artifacts.apis.io/decart/skills/decart-edit-video-queue.md
- name: Upload and reuse a Decart reference image by file id
  slug: decart-manage-reference-files
  url: https://artifacts.apis.io/decart/skills/decart-manage-reference-files.md
- name: Mint a scoped client token for a Decart realtime session
  slug: decart-mint-client-token
  url: https://artifacts.apis.io/decart/skills/decart-mint-client-token.md
- name: decart
  slug: decart-provider-skill
  url: https://artifacts.apis.io/decart/skills/decart-provider-skill.md
- name: Run a virtual try-on job with Decart Lucy VTON
  slug: decart-virtual-try-on
  url: https://artifacts.apis.io/decart/skills/decart-virtual-try-on.md
slug: decart
tags:
- Artificial Intelligence
- Machine Learning
- Video
- Video Generation
- Video Editing
- Image Editing
- Real-Time
- Generative AI
- World Models
- Streaming
- WebRTC
- Media
- Developer Tools
- Company
- A2A
website: https://decart.ai/
---
