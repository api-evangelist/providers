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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Pruna AI Agentic Access
  operation_count: 4
  slug: pruna-ai-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.pruna.ai
  baseurl_source: declared
  description: Download generated content files
  name: Pruna AI Content Delivery API
  phrasing_intents:
  - id: downloadContent
    intent: Download generated content
    question: How do I download the image or video a generation created?
  phrasing_ops: 1
  slug: pruna-ai-content-delivery-api
- baseURL: https://api.pruna.ai
  baseurl_source: declared
  description: Upload files to be used as input for predictions
  name: Pruna AI File Management API
  phrasing_intents:
  - id: uploadFile
    intent: Upload an image or video for predictions
    question: How do I upload a photo or video so I can generate an image from it?
  phrasing_ops: 1
  slug: pruna-ai-file-management-api
- baseURL: https://api.pruna.ai
  baseurl_source: declared
  description: Core prediction workflow operations
  name: Pruna AI Predictions API
  phrasing_intents:
  - id: createPrediction
    intent: Submit a content generation request
    question: How do I generate an image or video with one of the AI models?
  - id: getPredictionStatus
    intent: Check a generation request's status
    question: Has my image or video generation finished yet?
  phrasing_ops: 2
  slug: pruna-ai-predictions-api
artifact_total: 16
collections:
- collection_type: open
  name: P Content Delivery API
  slug: open-pruna-ai-content-delivery-api
- collection_type: open
  name: P Content Delivery File Management API
  slug: open-pruna-ai-file-management-api
- collection_type: open
  name: P Content Delivery Predictions API
  slug: open-pruna-ai-predictions-api
common:
- group: other
  href: https://artifacts.apis.io/pruna-ai/capabilities/pruna-ai-capability-edges.yml
  title: Pruna AI Business Capability Map
  type: CapabilityMap
  url: capabilities/pruna-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pruna-ai/plans/pruna-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pruna-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pruna-ai/overlays/pruna-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pruna-ai-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.pruna.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pruna.ai/en/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.pruna.ai/apis/models-api-0/versions/d086a242-3813-4148-a087-e724d4b333f8
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.pruna.ai/guides/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.pruna.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pruna.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.pruna.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/JFQmtFKCjd
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrunaAI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.api.pruna.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pruna.ai/privacy-notice
- group: start
  title: ''
  type: Sandbox
  url: https://demo.pruna.ai/
- group: auth
  href: https://artifacts.apis.io/pruna-ai/authentication/pruna-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pruna-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pruna-ai/conventions/pruna-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pruna-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/pruna-ai/errors/pruna-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pruna-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pruna-ai/lifecycle/pruna-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pruna-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pruna-ai/conformance/pruna-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pruna-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/pruna-ai/data-model/pruna-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pruna-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pruna-ai/rate-limits/pruna-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pruna-ai-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/pruna-ai/packages/pruna-ai-packages.yml
  title: ''
  type: Packages
  url: packages/pruna-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/pruna-ai/packages/pruna-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/pruna-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/pruna-ai/mcp/pruna-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pruna-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pruna-ai/llms/pruna-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pruna-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pruna-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/pruna-ai/agentic-access/pruna-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pruna-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pruna-ai/security/pruna-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pruna-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pruna.ai/
- group: commercial
  href: https://artifacts.apis.io/pruna-ai/terms/pruna-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pruna-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pruna-ai/privacy/pruna-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pruna-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pruna-ai/eligibility/pruna-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pruna-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pruna-ai/ai-preferences/pruna-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pruna-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pruna-ai/data-license/pruna-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pruna-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/prunaai/pruna-skills
created: '2026-07-17'
description: 'Pruna AI builds Performance Models (P-Series) — optimized image and video generation models engineered to be faster, cheaper, and smaller than standard alternatives while keeping quality high. It ships three ways: a hosted HTTP API (P-API) that exposes ~20 models (text-to-image, image editing, upscaling, virtual try-on, text/image-to-video, avatar, animation and replacement, plus LoRA trainers) behind a single endpoint selected via a request header; an open-source Python optimization framework (pruna / pruna-pro) for caching, quantization, pruning, distillation and compilation of your own models; and hosted demos. The P-API uses apikey-header auth with an async submit/poll/download workflow and an optional synchronous mode. Pruna AI is a portfolio company of EQT Ventures.'
finops:
- has_sources: true
  method: derived
  name: Pruna AI Finops
  primary_unit: second
  service_category: ''
  slug: pruna-ai-finops
  template: false
image: https://framerusercontent.com/images/tM3dYw39zvWf45dsZXfTkZm0jNc.png
layout: provider
modified: '2026-07-20'
name: Pruna AI
nav: Providers
network: true
overview: 'Pruna AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Content Delivery API, File Management API, and Predictions API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Image Generation, and Video Generation.


  The Pruna AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Pruna AI''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 29 more developer resources.'
plans:
- name: Pruna AI Plans Pricing
  plan_count: 14
  slug: pruna-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Pruna AI Rate Limits
  slug: pruna-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Pruna AI API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: pruna-ai-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.25
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pruna-ai/pruna-ai-2026-08-17T081359.png
security:
- kind: authentication
  name: Pruna AI Authentication
  slug: pruna-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pruna AI Domain Security
  slug: pruna-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Edit images with Pruna P-API
  slug: pruna-ai-edit-image
  url: https://artifacts.apis.io/pruna-ai/skills/pruna-ai-edit-image.md
- name: Generate an image with Pruna P-API
  slug: pruna-ai-generate-image
  url: https://artifacts.apis.io/pruna-ai/skills/pruna-ai-generate-image.md
- name: Generate a video with Pruna P-API
  slug: pruna-ai-generate-video
  url: https://artifacts.apis.io/pruna-ai/skills/pruna-ai-generate-video.md
slug: pruna-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Image Generation
- Video Generation
- Generative AI
- Model Optimization
- Inference
- Developer Tools
website: https://www.pruna.ai/
---
