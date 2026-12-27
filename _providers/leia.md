---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Leia Agentic Access
  operation_count: 12
  slug: leia-agentic-access
  summary_line: 12 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.immersity.ai
  baseurl_source: declared
  description: The Media Transformation API from Leia — 9 operation(s) for media transformation.
  name: Leia Media Transformation API
  phrasing_intents:
  - id: TransactionController_estimateMonoDepth
    intent: Generate a disparity map from a 2D image
    question: How do I turn a single 2D photo into a depth map?
  - id: TransactionController_generateAnimation
    intent: Animate a 2D image with a disparity map
    question: Can I turn a 2D image and its disparity map into a 3D animation?
  - id: TransactionController_transactionCallback
    intent: Handle a transaction callback
    question: What does the transaction callback endpoint receive when a processing job finishes?
  - id: TransactionController_generateStereoSbs
    intent: Create side-by-side stereo images
    question: How do I turn a 2D image and disparity map into a side-by-side stereo image?
  - id: TransactionController_generateStereoTopBottom
    intent: Create top-and-bottom stereo images
    question: Can I generate a top-and-bottom stereo image from a 2D photo and its disparity map?
  - id: TransactionController_decodeLif
    intent: Decode a LIF file into a 2D image
    question: How do I turn a LIF file back into a 2D image?
  - id: TransactionController_encodeLif
    intent: Encode a 2D image into a LIF file
    question: Can I encode a single 2D image into a LIF file?
  - id: TransactionController_generateVideoConversion
    intent: Convert a 2D video to 3D
    question: How do I convert a 2D video into a 3D stereo video?
  phrasing_ops: 9
  slug: leia-media-transformation-api
- baseURL: https://api.immersity.ai
  baseurl_source: declared
  description: The Product Pricing API from Leia — 1 operation(s) for product pricing.
  name: Leia Product Pricing API
  phrasing_intents:
  - id: ProductPricingController_getPrices
    intent: Get prices for all products
    question: What are the current prices for every product?
  phrasing_ops: 1
  slug: leia-product-pricing-api
- baseURL: https://auth.immersity.ai/auth/realms/immersity
  baseurl_source: contract
  description: The Protocol API from Leia — 1 operation(s) for protocol.
  name: Leia Protocol API
  phrasing_intents:
  - id: get-access-token-1
    intent: Get an access token for the protocol
    question: How do I get an access token to call the protocol endpoints?
  phrasing_ops: 1
  slug: leia-protocol-api
- baseURL: https://api.immersity.ai
  baseurl_source: declared
  description: The Storage API from Leia — 1 operation(s) for storage.
  name: Leia Storage API
  phrasing_intents:
  - id: StorageController_getStoragePresignedUrl
    intent: Get a presigned upload URL
    question: How do I upload a file to Leia Storage with a presigned URL?
  phrasing_ops: 1
  slug: leia-storage-api
artifact_total: 17
asyncapis:
- description: ''
  name: Leia Callbacks
  slug: leia-callbacks
collections:
- collection_type: open
  name: immersity-ai-authentication
  slug: open-leia-immersity-authentication
- collection_type: open
  name: Immersity Cloud API
  slug: open-leia-immersity-cloud-api
common:
- group: other
  href: https://artifacts.apis.io/leia/capabilities/leia-capability-edges.yml
  title: Leia Business Capability Map
  type: CapabilityMap
  url: capabilities/leia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/leia/overlays/leia-immersity-cloud-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leia-immersity-cloud-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/leia/agentic-access/leia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/leia/security/leia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immersity.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://immersity.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs-api.immersity.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs-api.immersity.ai/reference/transactioncontroller_estimatemonodepth-1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-api.immersity.ai/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/immersityai
- group: company
  title: ''
  type: Blog
  url: https://immersity.ai/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeiaInc
- group: commercial
  title: ''
  type: Pricing
  url: https://immersity.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.immersity.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://immersity.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immersity.ai/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://immersity.ai/faqs
- group: operate
  href: https://artifacts.apis.io/leia/changelog/leia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leia-changelog.yml
- group: build
  href: https://artifacts.apis.io/leia/packages/leia-packages.yml
  title: ''
  type: Packages
  url: packages/leia-packages.yml
- group: build
  href: https://artifacts.apis.io/leia/packages/leia-packages.yml
  title: ''
  type: SDKs
  url: packages/leia-packages.yml
- group: agent
  href: https://artifacts.apis.io/leia/well-known/leia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leia-well-known.yml
- group: agent
  href: https://artifacts.apis.io/leia/llms/leia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leia-llms.txt
- group: auth
  href: https://artifacts.apis.io/leia/authentication/leia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leia/scopes/leia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leia-scopes.yml
- group: design
  href: https://artifacts.apis.io/leia/conventions/leia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leia-conventions.yml
- group: design
  href: https://artifacts.apis.io/leia/lifecycle/leia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leia/conformance/leia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leia-conformance.yml
- group: design
  href: https://artifacts.apis.io/leia/errors/leia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leia/data-model/leia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leia-data-model.yml
- group: design
  href: https://artifacts.apis.io/leia/asyncapi/leia-callbacks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leia-callbacks.yml
- group: agent
  href: https://artifacts.apis.io/leia/mcp/leia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/leia/plans/leia-plans.yml
  title: ''
  type: Plans
  url: plans/leia-plans.yml
- group: build
  href: https://artifacts.apis.io/leia/examples/leia-immersity-cloud-api-examples.yml
  title: ''
  type: Examples
  url: examples/leia-immersity-cloud-api-examples.yml
- group: commercial
  href: https://artifacts.apis.io/leia/terms/leia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leia/privacy/leia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leia/eligibility/leia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leia/ai-preferences/leia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leia/data-license/leia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leia-data-license.yml
created: '2026-08-01'
description: Leia Inc. is the Silicon Valley company behind Immersity, a platform for immersive 3D experiences on everyday devices. Spun out of HP Labs in 2014 by physicist David Fattal, Leia pairs a Switchable-Display hardware stack (nano-optics, liquid-crystal switchable layer, per-pixel panel calibration, shipped in Lume Pad, Acer SpatialLabs, Samsung Odyssey 3D, ASUS, Nubia and zSpace devices) with Spatial AI software that converts flat 2D photos and video into stereo, top-bottom, LIF and Apple Vision spatial output in real time. Developers reach that Spatial AI through the Immersity Cloud API — a credit-metered REST API at api.immersity.ai with OAuth 2.0 client-credentials auth via a Keycloak realm, covering disparity-map estimation, animation generation, stereo SBS and top-bottom rendering, LIF encode/decode, 2D-to-3D video conversion and presigned Leia Storage uploads. Formerly known as LeiaPix; the company acquired Dimenco and the Philips 3D patent portfolio in 2023 and holds 2,000+
  patents.
finops:
- has_sources: true
  method: derived
  name: Leia Finops
  primary_unit: ''
  service_category: ''
  slug: leia-finops
  template: true
image: https://cdn.prod.website-files.com/684b15b38863077bd3c46420/6895344cc46838641181605c_OpenGraph_V1.png
layout: provider
modified: '2026-08-01'
name: Leia
nav: Providers
network: true
overview: 'Leia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Media Transformation API, Product Pricing API, Protocol API, and 1 more. Tagged areas include 3D, Spatial Computing, Computer Vision, Depth Estimation, and Image Processing.


  The Leia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Leia''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Leia Plans
  plan_count: 6
  slug: leia-plans
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Leia API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 6
  slug: leia-rules
scopes:
- name: Leia Scopes
  scope_count: 20
  slug: leia-scopes
  summary_line: 20 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 17.9
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.94
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: first-party
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leia/leia-2026-08-07T171526.png
security:
- kind: authentication
  name: Leia Authentication
  slug: leia-authentication
  summary_line: oauth2/http/apiKey · 2 schemes
- kind: domain-security
  name: Leia Domain Security
  slug: leia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Convert a 2D video to 3D or Apple Vision spatial video
  slug: leia-convert-video-to-3d
  url: https://artifacts.apis.io/leia/skills/leia-convert-video-to-3d.md
- name: Turn a 2D image into a 3D animation with Immersity
  slug: leia-image-to-3d-animation
  url: https://artifacts.apis.io/leia/skills/leia-image-to-3d-animation.md
- name: Render stereo pairs and package them as LIF
  slug: leia-render-stereo-and-lif
  url: https://artifacts.apis.io/leia/skills/leia-render-stereo-and-lif.md
slug: leia
tags:
- 3D
- Spatial Computing
- Computer Vision
- Depth Estimation
- Image Processing
- Video Processing
- Generative AI
- Displays
- Media Transformation
- Immersive Experiences
website: https://immersity.ai/
---
