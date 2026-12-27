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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://backend.blockadelabs.com/api/v1
  baseurl_source: declared
  description: The Skybox Exports API from Blockade Games — 2 operation(s) for skybox exports.
  name: Blockade Games Skybox Exports API
  phrasing_intents:
  - id: getExportTypes
    intent: List available Skybox export types
    question: Which export types can I download a completed Skybox as?
  - id: requestExport
    intent: Export a completed Skybox
    question: How do I download a finished Skybox as a file?
  - id: getExportRequest
    intent: Check a Skybox export's status
    question: Has my Skybox export finished yet?
  - id: cancelExportRequest
    intent: Cancel a Skybox export
    question: Can I cancel a Skybox export I no longer need?
  phrasing_ops: 4
  slug: blockade-games-skybox-exports-api
- baseURL: https://backend.blockadelabs.com/api/v1
  baseurl_source: declared
  description: The Skyboxes API from Blockade Games — 8 operation(s) for skyboxes.
  name: Blockade Games Skyboxes API
  phrasing_intents:
  - id: generateSkybox
    intent: Generate a skybox from a prompt
    question: How do I generate a skybox of a floating city over a neon ocean?
  - id: getSkyboxStyles
    intent: List skybox styles
    question: What predefined styles are available for skybox generation?
  - id: getSkyboxStyleFamilies
    intent: List skybox styles grouped by family
    question: How are the skybox styles grouped into families?
  - id: getSkyboxById
    intent: Get a skybox by its ID
    question: How do I check the status of a skybox generation I started?
  - id: cancelGeneration
    intent: Cancel a skybox generation
    question: How do I stop a skybox generation that is still pending?
  - id: getSkyboxByObfuscatedId
    intent: Get an image request by its obfuscated ID
    question: How do I fetch an image generation request using its obfuscated ID?
  - id: getHistory
    intent: List my skybox generations
    question: Which skybox generations have I started recently?
  - id: cancelAllPendingGenerations
    intent: Cancel all pending skybox generations
    question: How do I cancel every skybox generation that is still pending?
  phrasing_ops: 9
  slug: blockade-games-skyboxes-api
artifact_total: 13
asyncapis:
- description: ''
  name: Blockade Games Webhooks
  slug: blockade-games-webhooks
collections:
- collection_type: open
  name: Blockade Labs API Documentation Skybox Exports API
  slug: open-blockade-games-skybox-exports-api
- collection_type: open
  name: Blockade Labs API Documentation Skybox Exports Skyboxes API
  slug: open-blockade-games-skyboxes-api
common:
- group: other
  href: https://artifacts.apis.io/blockade-games/capabilities/blockade-games-capability-edges.yml
  title: Blockade Games Business Capability Map
  type: CapabilityMap
  url: capabilities/blockade-games-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/blockade-games/plans/blockade-games-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockade-games-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.blockadelabs.com/blog-feed.xml
- group: other
  href: https://artifacts.apis.io/blockade-games/overlays/blockade-games-skybox-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blockade-games-skybox-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.blockadelabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-documentation.blockadelabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-documentation.blockadelabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-documentation.blockadelabs.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-documentation.blockadelabs.com/api/
- group: company
  title: ''
  type: Blog
  url: https://www.blockadelabs.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.blockadelabs.com/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blockade-Games
- group: commercial
  title: ''
  type: Pricing
  url: https://skybox.blockadelabs.com/membership
- group: start
  title: ''
  type: SignUp
  url: https://skybox.blockadelabs.com/signup
- group: start
  title: ''
  type: Login
  url: https://skybox.blockadelabs.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blockadelabs.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blockadelabs.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://ed7hj152vhk.typeform.com/to/PHuboGPh
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/blockadelabs/workspace/public-workspace
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blockadelabs.com/
- group: auth
  href: https://artifacts.apis.io/blockade-games/authentication/blockade-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockade-games-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blockade-games/security/blockade-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockade-games-domain-security.yml
- group: design
  href: https://artifacts.apis.io/blockade-games/lifecycle/blockade-games-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blockade-games-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blockade-games/conventions/blockade-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blockade-games-conventions.yml
- group: design
  href: https://artifacts.apis.io/blockade-games/errors/blockade-games-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blockade-games-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blockade-games/conformance/blockade-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockade-games-conformance.yml
- group: design
  href: https://artifacts.apis.io/blockade-games/data-model/blockade-games-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blockade-games-data-model.yml
- group: design
  href: https://artifacts.apis.io/blockade-games/asyncapi/blockade-games-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blockade-games-webhooks.yml
- group: build
  href: https://artifacts.apis.io/blockade-games/packages/blockade-games-packages.yml
  title: ''
  type: Packages
  url: packages/blockade-games-packages.yml
- group: build
  href: https://artifacts.apis.io/blockade-games/packages/blockade-games-packages.yml
  title: ''
  type: SDKs
  url: packages/blockade-games-packages.yml
- group: agent
  href: https://artifacts.apis.io/blockade-games/mcp/blockade-games-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/blockade-games-mcp.yml
- group: agent
  href: https://artifacts.apis.io/blockade-games/llms/blockade-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockade-games-llms.txt
- group: agent
  href: https://artifacts.apis.io/blockade-games/well-known/blockade-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockade-games-well-known.yml
- group: agent
  href: https://artifacts.apis.io/blockade-games/skills/blockade-games-generate-skybox.md
  title: ''
  type: AgentSkill
  url: skills/blockade-games-generate-skybox.md
- group: agent
  href: https://artifacts.apis.io/blockade-games/skills/blockade-games-export-skybox.md
  title: ''
  type: AgentSkill
  url: skills/blockade-games-export-skybox.md
- group: commercial
  href: https://artifacts.apis.io/blockade-games/terms/blockade-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blockade-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blockade-games/privacy/blockade-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blockade-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blockade-games/eligibility/blockade-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blockade-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blockade-games/ai-preferences/blockade-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blockade-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blockade-games/data-license/blockade-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blockade-games-data-license.yml
created: '2026-07-17'
description: Blockade Games (operating as Blockade Labs) is the maker of Skybox AI, an AI-powered platform that generates production-ready 360 equirectangular panoramas and skyboxes from text prompts, along with depth maps for 3D scenes. It offers a public REST API for asynchronous skybox generation, style selection, remixing, history, and multi-format exports, with delivery via webhooks and Pusher realtime events. First-party SDKs ship for JavaScript/TypeScript (npm), PHP/Laravel (Packagist), and Unity (C#), plus engine and tool integrations for Blender, Unreal, Godot, Roblox, SketchUp, and Figma. The product serves game, VR/AR, film, e-commerce, and education teams.
finops:
- has_sources: true
  method: derived
  name: Blockade Games Finops
  primary_unit: seat
  service_category: ''
  slug: blockade-games-finops
  template: false
image: https://static.wixstatic.com/media/8d6639_b2ee76a88e224659804c1ef09c7bc5da~mv2.jpg/v1/fit/w_2500,h_1330,al_c/8d6639_b2ee76a88e224659804c1ef09c7bc5da~mv2.jpg
layout: provider
modified: '2026-10-06'
name: Blockade Games
nav: Providers
network: true
overview: 'Blockade Games publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Skybox Exports API and Skyboxes API. Tagged areas include Company, Artificial Intelligence, Image Generation, 3D, and Gaming.


  The Blockade Games catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Blockade Games'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 33 more developer resources.'
plans:
- name: Blockade Games Plans Pricing
  plan_count: 7
  slug: blockade-games-plans-pricing
- name: Blockade Games Price Estimates
  plan_count: 0
  slug: blockade-games-price-estimates
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Blockade Games API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: blockade-games-rules
score:
  band: strong
  composite: 55.0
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
    base: 55.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.0
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 51.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 55.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/blockade-games/blockade-games-2026-07-25T203333.png
security:
- kind: authentication
  name: Blockade Games Authentication
  slug: blockade-games-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Blockade Games Domain Security
  slug: blockade-games-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Export a completed Skybox
  slug: blockade-games-export-skybox
  url: https://artifacts.apis.io/blockade-games/skills/blockade-games-export-skybox.md
- name: Generate and retrieve a Skybox
  slug: blockade-games-generate-skybox
  url: https://artifacts.apis.io/blockade-games/skills/blockade-games-generate-skybox.md
slug: blockade-games
tags:
- Company
- Artificial Intelligence
- Image Generation
- 3D
- Gaming
- Virtual Reality
- Content Generation
- Skybox
website: https://www.blockadelabs.com/
---
