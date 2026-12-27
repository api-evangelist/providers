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
  - '{''url'': ''https://blackforestlabs.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://bfl.ai/ — a different registrable domain (blackforestlabs.ai -> bfl.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Black Forest Labs Agentic Access
  operation_count: 39
  slug: black-forest-labs-agentic-access
  summary_line: 39 operations · 34 acting
api_count: 2
apis:
- description: REST API for asynchronous image generation across the Flux model family. Submit a generation request, then poll the returned polling_url for the result. Global endpoint at https://api.bfl.ai with regi
  name: Flux Image Generation API
  slug: flux
- baseURL: https://api.bfl.ai
  baseurl_source: declared
  description: Result polling, credits, fine-tune management.
  name: Black Forest Labs Utility API
  phrasing_intents:
  - id: finetune_details_v1_finetune_details_get
    intent: Get a finetune's training details
    question: What training parameters were used for a finetune I created?
  - id: my_finetunes_v1_my_finetunes_get
    intent: List my finetunes
    question: Which finetunes have I created?
  - id: delete_finetune_v1_delete_finetune_post
    intent: Delete a finetune
    question: How do I delete a finetune I no longer need?
  - id: get_result_v1_get_result_get
    intent: Get a generation task's result
    question: Where do I fetch the output of a generation task?
  phrasing_ops: 4
  slug: black-forest-labs-utility-api
- baseURL: https://api.bfl.ai
  baseurl_source: declared
  description: The Credits API from Black Forest Labs — 1 operation(s) for credits.
  name: Black Forest Labs Credits API
  phrasing_intents:
  - id: get_credits_v1_credits_get
    intent: Check my remaining credits
    question: How many BFL credits do I have left?
  phrasing_ops: 1
  slug: black-forest-labs-credits-api
- baseURL: https://api.bfl.ai
  baseurl_source: declared
  description: Generation task endpoints. These endpoints allow you to submit generation tasks.
  name: Black Forest Labs Models API
  phrasing_intents:
  - id: flux_pro_1_1_v1_flux_pro_1_1_post
    intent: Generate an image with FLUX1.1 [pro]
    question: How do I generate an image with FLUX1.1 [pro] using a text prompt?
  - id: flux_dev_v1_flux_dev_post
    intent: Generate an image with FLUX.1 [dev]
    question: How do I generate an image with FLUX.1 [dev]?
  - id: generate_flux_1_1_ultra_v1_flux_pro_1_1_ultra_post
    intent: Generate an image with FLUX1.1 [pro] ultra mode
    question: How do I generate an image with FLUX1.1 [pro] in ultra mode?
  - id: fill_v1_flux_pro_1_0_fill_post
    intent: Inpaint an image with FLUX.1 Fill
    question: How do I inpaint a region of an image with FLUX.1 Fill?
  - id: expand_v1_flux_pro_1_0_expand_post
    intent: Expand an image with FLUX.1 Expand
    question: How do I expand an image by adding pixels to its sides with FLUX.1 Expand?
  - id: generate_bigblue_finetuned_v1_flux_pro_1_1_ultra_finetuned_post
    intent: Generate an image with a FLUX1.1 [pro] finetune
    question: How do I generate an image with a LoRA finetuned on FLUX1.1 [pro]?
  - id: generate_flux_2_flex_v1_flux_2_flex_post
    intent: Generate or edit an image with FLUX.2 [flex]
    question: How do I generate an image with FLUX.2 [flex], specialized for text rendering?
  - id: generate_flux_2_klein_9b_v1_flux_2_klein_9b_post
    intent: Generate an image with FLUX.2 [klein] 9B
    question: How do I generate an image with FLUX.2 [klein] 9B?
  phrasing_ops: 25
  slug: black-forest-labs-models-api
- baseURL: https://api.bfl.ai
  baseurl_source: declared
  description: Image editing tools (fill, expand, erase).
  name: Black Forest Labs Editing API
  slug: black-forest-labs-editing-api
- baseURL: https://api.bfl.ai
  baseurl_source: declared
  description: Image generation endpoints.
  name: Black Forest Labs Generation API
  slug: black-forest-labs-generation-api
artifact_total: 18
collections:
- collection_type: open
  name: Black Forest Labs FLUX Editing API
  slug: open-black-forest-labs-editing-api
- collection_type: open
  name: Black Forest Labs FLUX Editing Generation API
  slug: open-black-forest-labs-generation-api
- collection_type: open
  name: Black Forest Labs FLUX Editing Utility API
  slug: open-black-forest-labs-utility-api
- collection_type: open
  name: Black Forest Labs FLUX API
  slug: open-black-forest-labs
common:
- group: other
  href: https://artifacts.apis.io/black-forest-labs/capabilities/black-forest-labs-capability-edges.yml
  title: Black Forest Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/black-forest-labs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/black-forest-labs/agentic-access/black-forest-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/black-forest-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/black-forest-labs/security/black-forest-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/black-forest-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/black-forest-labs/authentication/black-forest-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/black-forest-labs-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bflai
- group: company
  title: ''
  type: Website
  url: https://blackforestlabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bfl.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/black-forest-labs
- group: commercial
  href: https://artifacts.apis.io/black-forest-labs/plans/black-forest-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/black-forest-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/black-forest-labs/rate-limits/black-forest-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/black-forest-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/black-forest-labs/finops/black-forest-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/black-forest-labs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://bfl.ai/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/black-forest-labs/skills
created: '2026-05-08'
description: Black Forest Labs is the company behind the Flux family of image generation models. The Flux API exposes asynchronous image generation endpoints via global and regional base URLs with model-named paths (e.g. /v1/flux-2-pro). Models include FLUX.2 (flex/pro/max/klein), FLUX.1 Kontext, FLUX1.1 [pro] Ultra, FLUX1.1 [pro], FLUX.1 Fill, and FLUX Schnell. Auth via BFL_API_KEY bearer token.
finops:
- has_sources: true
  method: generated
  name: Black Forest Labs Finops
  primary_unit: ''
  service_category: AI
  slug: black-forest-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/black-forest-labs.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.bfl.ai over HTTP.
  name: Black Forest Labs MCP Server
  slug: black-forest-labs
modified: '2026-05-08'
name: Black Forest Labs
nav: Providers
network: true
overview: 'Black Forest Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Utility API, Credits API, Models API, and 3 more. Tagged areas include Artificial Intelligence, Image Generation, Flux, Open Weights, and BFL.


  The Black Forest Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Black Forest Labs'' developer surface includes authentication, documentation, GitHub presence, engineering blog, and 9 more developer resources.'
plans:
- name: Black Forest Labs Plans Pricing
  plan_count: 2
  slug: black-forest-labs-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Black Forest Labs Rate Limits
  slug: black-forest-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Black Forest Labs API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 8
  slug: black-forest-labs-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 17.9
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.18
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 61.5
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/black-forest-labs/black-forest-labs-2026-06-20T173409.png
security:
- kind: authentication
  name: Black Forest Labs Authentication
  slug: black-forest-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Black Forest Labs Domain Security
  slug: black-forest-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: black-forest-labs
tags:
- Artificial Intelligence
- Image Generation
- Flux
- Open Weights
- BFL
website: https://blackforestlabs.ai/
---
