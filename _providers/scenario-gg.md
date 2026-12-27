---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: List, inspect, and manage custom and base AI models available to a Scenario account. Returns training status, training progress, model type (image, video, audio, 3D), and metadata for the 500+ base mo
  name: Scenario Models API
  slug: scenario-models-api
- description: Generate game-ready images, video, audio, and 3D assets from text prompts, reference images, or ControlNet guides. Supports text-to-image, image-to-image, ControlNet (txt2img and img2img), text-to-3D,
  name: Scenario Generation API
  slug: scenario-generation-api
- description: Inspect the status, progress, metadata, and output assets of an asynchronous generation or training job. Generation and training requests return a jobId immediately; clients poll the Jobs API (or rece
  name: Scenario Jobs API
  slug: scenario-jobs-api
- description: List, retrieve, upload, and manage the images, video, audio, and 3D assets stored in a team's Scenario workspace. Includes endpoints for project-private assets, public asset retrieval, and asset uploa
  name: Scenario Assets API
  slug: scenario-assets-api
- description: Retrieve unified compute-unit consumption for an account, filtered by date range, project, or model. Compute units match the metering used by the Scenario web application and are consumed by both gene
  name: Scenario Usage API
  slug: scenario-usage-api
artifact_total: 25
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scenario.com/
- group: commercial
  href: https://artifacts.apis.io/scenario-gg/plans/scenario-gg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scenario-gg-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.scenario.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.scenario.com/
- group: auth
  href: https://artifacts.apis.io/scenario-gg/security/scenario-gg-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scenario-gg-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scenario-gg/security/scenario-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scenario-gg-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.scenario.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scenario.com
- group: start
  title: Welcome to the Scenario API
  type: GettingStarted
  url: https://docs.scenario.com/docs/welcome-to-scenario-api
- group: auth
  title: API Key and Authentication
  type: Authentication
  url: https://docs.scenario.com/docs/api-key-and-authentication
- group: start
  title: Obtain Your API Key
  type: GettingStarted
  url: https://docs.scenario.com/docs/step-1-obtain-your-api-key
- group: docs
  title: Overviewing the API
  type: Documentation
  url: https://help.scenario.com/en/articles/overviewing-the-api/
- group: docs
  title: Creating an API Key
  type: Documentation
  url: https://help.scenario.com/en/articles/creating-an-api-key/
- group: docs
  title: Scenario REST API
  type: Documentation
  url: https://www.scenario.com/features/api
- group: docs
  title: Custom Model Training
  type: Documentation
  url: https://www.scenario.com/features/train
- group: docs
  title: Scenario OpenAPI Specification
  type: OpenAPI
  url: https://cdn.cloud.scenario.com/static/api/swagger.yaml
- group: start
  title: Scenario Web App
  type: Portal
  url: https://app.scenario.com
- group: start
  title: ''
  type: Signup
  url: https://app.scenario.com/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scenario-com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scenario-labs
- group: build
  title: Scenario Unity Plugin
  type: SDKs
  url: https://github.com/scenario-labs/Scenario-Unity
- group: build
  title: LTX-2 Audio-Video Generative Model
  type: SDKs
  url: https://github.com/scenario-labs/LTX-2
- group: build
  title: Diffusers (state-of-the-art diffusion models)
  type: SDKs
  url: https://github.com/scenario-labs/diffusers
- group: build
  title: PowerPaint Inpainting
  type: SDKs
  url: https://github.com/scenario-labs/PowerPaint
- group: build
  title: FastSAM (Fast Segment Anything)
  type: SDKs
  url: https://github.com/scenario-labs/FastSAM
- group: build
  title: AI Toolkit (Stable Diffusion utilities)
  type: SDKs
  url: https://github.com/scenario-labs/ai-toolkit
- group: build
  title: Model Police (model checkpoint validator)
  type: Tools
  url: https://github.com/scenario-labs/model-police
- group: build
  title: Awesome Blender Script
  type: CodeExamples
  url: https://github.com/scenario-labs/awesome-blender-script
- group: commercial
  title: Plans
  type: Plans
  url: https://www.scenario.com/pricing
- group: other
  href: https://artifacts.apis.io/scenario-gg/compliance/scenario-gg-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scenario-gg-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/blender-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/unity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/photoshop-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/godot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/unreal-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/maya-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scenario-labs/after-effects-plugin
created: '2026-05-25T00:00:00.000Z'
description: Scenario is a Paris- and San Francisco-headquartered AI platform for game asset generation founded in 2021 by Emmanuel de Maistre and Hervé Nivon. The Scenario REST API lets game studios and creative teams generate consistent, on-brand images, video, audio, and 3D assets, train custom LoRA models on their own reference art, automate batch asset pipelines, and integrate AI-generated visuals into production tools like Unity. Scenario aggregates 500+ AI models from 50+ providers behind a single workspace and API, with full commercial licensing for generated assets and enterprise SSO, SOC 2 Type II, and governance controls.
features:
- 500+ AI models across image, video, audio, and 3D from 50+ providers in a single workspace
- Custom LoRA model training on a team's reference art (10-50+ reference images, 30 min - 1 hr training)
- Text-to-image, image-to-image, ControlNet (txt2img and img2img), text-to-3D, image-to-3D generation
- Video and audio generation including the in-house LTX-2 audio-video model
- Asset editing: background removal, upscaling, vectorization, inpainting (PowerPaint), segmentation (FastSAM)
- Visual workflow builder for batch generation and asset-pipeline automation
- Pre-built apps for common creative tasks (character art, environments, UI, marketing creatives)
- REST API with Basic Auth (Base64-encoded API key:secret) for programmatic generation, training, and asset management
- Asynchronous job model with polling via /jobs and webhook callbacks
- dryRun parameter for cost estimation before executing generation jobs
- Unified compute-unit metering matching the web app pricing
- Official Unity plugin for in-engine generation
- Open-source companion projects: diffusers, LTX-2, PowerPaint, FastSAM, ai-toolkit, model-police
- Full commercial licensing for generated assets on all paid plans
- Enterprise SSO, SOC 2 Type II, governance, audit trail, custom integrations
- Studio customers including Ubisoft, Unity, Scopely, and many mobile game developers
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scenario-gg.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.scenario.com over HTTP.
  name: Scenario MCP Server
  slug: scenario-gg
modified: '2026-10-06'
name: Scenario
nav: Providers
network: true
overview: 'Scenario is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Game Assets, Game Development, Generative AI, and Image Generation.


  Scenario''s developer surface includes pricing, engineering blog, developer portal, documentation, getting-started guide, authentication, signup flow, and 31 more developer resources.'
plans:
- name: Scenario Plans Pricing
  plan_count: 4
  slug: scenario-gg-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 17.9
      score: 11.6
      weight: 0.15
    base: 33.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 66.7
    discoverability: 73.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scenario-gg/scenario-gg-2026-06-20T193511.png
security:
- kind: domain-security
  name: Scenario Domain Security
  slug: scenario-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Scenario Trust Center
  slug: scenario-gg-trust-center
  summary_line: SOC 2
slug: scenario-gg
tags:
- Artificial Intelligence
- Game Assets
- Game Development
- Generative AI
- Image Generation
- Video Generation
- Audio Generation
- 3D Assets
- Custom Model Training
- LoRA
- Control Net
- Creative AI
- Asset Pipeline
website: https://www.scenario.com/
---
