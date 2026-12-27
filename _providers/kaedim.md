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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.kaedim3d.com/api/v1
  baseurl_source: declared
  description: Fetch generated assets and projects
  name: Kaedim Assets API
  phrasing_intents:
  - id: fetchRequest
    intent: Check a generation request's status
    question: Has my 2D-to-3D generation request finished?
  - id: fetchAll
    intent: List generated assets
    question: Which generated assets did I create last month?
  - id: fetchProjects
    intent: List a developer's projects
    question: What projects does my developer account have?
  phrasing_ops: 3
  slug: kaedim-assets-api
- baseURL: https://api.kaedim3d.com/api/v1
  baseurl_source: declared
  description: Token refresh
  name: Kaedim Auth API
  phrasing_intents:
  - id: refreshJWT
    intent: Get a new JWT with a refresh token
    question: How do I get a fresh access token when my JWT expires?
  phrasing_ops: 1
  slug: kaedim-auth-api
- baseURL: https://api.kaedim3d.com/api/v1
  baseurl_source: declared
  description: Submit images for 3D asset generation
  name: Kaedim Generation API
  phrasing_intents:
  - id: processImage
    intent: Generate a 3D model from images
    question: How do I turn a photo or sketch into a 3D model?
  phrasing_ops: 1
  slug: kaedim-generation-api
- baseURL: https://api.kaedim3d.com/api/v1
  baseurl_source: declared
  description: Register a webhook endpoint and obtain a JWT
  name: Kaedim Webhooks API
  phrasing_intents:
  - id: registerHook
    intent: Register a webhook endpoint
    question: How do I get Kaedim to send generation results to my own server?
  phrasing_ops: 1
  slug: kaedim-webhooks-api
artifact_total: 16
asyncapis:
- description: Event surface for Kaedim 3D asset generation. After registering an HTTPS endpoint via the Web API (/registerHook), Kaedim POSTs a signed webhook to that endpoint whenever a generation stage changes st
  name: Kaedim Webhooks
  slug: kaedim-webhooks-asyncapi
collections:
- collection_type: open
  name: Kaedim Web Assets API
  slug: open-kaedim-assets-api
- collection_type: open
  name: Kaedim Web Assets Auth API
  slug: open-kaedim-auth-api
- collection_type: open
  name: Kaedim Web Assets Generation API
  slug: open-kaedim-generation-api
- collection_type: open
  name: Kaedim Web Assets Webhooks API
  slug: open-kaedim-webhooks-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kaedim3d.com/plans
- group: commercial
  href: https://artifacts.apis.io/kaedim/plans/kaedim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaedim-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/kaedim/security/kaedim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaedim-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kaedim/authentication/kaedim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaedim-authentication.yml
- group: design
  href: https://artifacts.apis.io/kaedim/conventions/kaedim-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaedim-conventions.yml
- group: docs
  href: https://artifacts.apis.io/kaedim/asyncapi/kaedim-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/kaedim-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/kaedim/asyncapi/kaedim-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/kaedim-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/kaedim/errors/kaedim-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaedim-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaedim/lifecycle/kaedim-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kaedim-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://github.com/Kaedim/kaedim_status
- group: operate
  href: https://artifacts.apis.io/kaedim/changelog/kaedim-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kaedim-changelog.yml
- group: agent
  href: https://artifacts.apis.io/kaedim/mcp/kaedim-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kaedim-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kaedim/llms/kaedim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaedim-llms.txt
- group: build
  href: https://artifacts.apis.io/kaedim/packages/kaedim-packages.yml
  title: ''
  type: Packages
  url: packages/kaedim-packages.yml
- group: build
  href: https://artifacts.apis.io/kaedim/packages/kaedim-packages.yml
  title: ''
  type: SDKs
  url: packages/kaedim-packages.yml
- group: design
  href: https://artifacts.apis.io/kaedim/data-model/kaedim-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaedim-data-model.yml
- group: start
  href: https://artifacts.apis.io/kaedim/sandbox/kaedim-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kaedim-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kaedim/conformance/kaedim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaedim-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.kaedim3d.com/privacy
- group: agent
  href: https://artifacts.apis.io/kaedim/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/kaedim/overlays/kaedim-web-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kaedim-web-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kaedim3d.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaedim3d.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kaedim3d.com/enterprise-features/custom-integrations/apis/web-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kaedim3d.com/welcome/get-started/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kaedim
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaedim3d.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://docs.kaedim3d.com/welcome/get-started/sign-up
- group: company
  title: ''
  type: Website
  url: https://www.kaedim3d.com
- group: other
  href: https://artifacts.apis.io/kaedim/privacy/kaedim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaedim-privacy-policy.yml
created: '2026-07-17'
description: 'Kaedim is an AI 3D asset generation company (backed by a16z) that turns 2D images — photos, sketches and concept art — into production-ready 3D models for games, e-commerce and simulation. The Enterprise Web API lets developers integrate Kaedim''s 2D-to-3D pipeline into internal modelling workflows and user-generated-content products: submit up to six images at a chosen level of quality, track generation by requestID, receive results via signed webhooks, and download models in obj, fbx, glb, gltf, mtl and usd formats. Kaedim also ships first-party plugins for Unity, Unreal, Blender, Cinema 4D and NVIDIA Omniverse. Authentication uses an X-API-Key header plus a 12-hour JWT bearer token; generation is asynchronous and completes in roughly 10-15 minutes.'
finops:
- has_sources: true
  method: derived
  name: Kaedim Finops
  primary_unit: 7 day trial
  service_category: ''
  slug: kaedim-finops
  template: false
image: https://www.kaedim3d.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Kaedim
nav: Providers
network: true
overview: 'Kaedim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assets API, Auth API, Generation API, and 1 more. Tagged areas include Company, 3D, Artificial Intelligence, Generative AI, and Gaming.


  The Kaedim catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kaedim''s developer surface includes pricing, authentication, changelog, sandbox, documentation, API reference, getting-started guide, and 23 more developer resources.'
plans:
- name: Kaedim Plans Pricing
  plan_count: 4
  slug: kaedim-plans-pricing
- name: Kaedim Price Estimates
  plan_count: 0
  slug: kaedim-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Kaedim API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: kaedim-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 17.9
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.4
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 31.8
    contract_quality: 22.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 49.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kaedim/kaedim-2026-07-25T223407.png
security:
- kind: authentication
  name: Kaedim Authentication
  slug: kaedim-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kaedim Domain Security
  slug: kaedim-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Generate a 3D asset from images with Kaedim
  slug: kaedim-generate-3d-asset
  url: https://artifacts.apis.io/kaedim/skills/kaedim-generate-3d-asset.md
slug: kaedim
tags:
- Company
- 3D
- Artificial Intelligence
- Generative AI
- Gaming
- 3D Models
- Asset Generation
- Content Generation
- Machine Learning
website: https://www.kaedim3d.com
---
