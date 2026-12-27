---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WebSocket API for AI image inference powered by the RunWare / DiffusionMaster platform. Supports text-to-image and image-to-image generation, model / LoRA selection, ControlNet, inpainting, outpaintin
  name: PicFinder Image Inference API
  slug: picfinder-image-inference-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.picfinder.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://picfinder.ai/support
- group: docs
  title: ''
  type: Documentation
  url: https://picfinder.ai/support
- group: docs
  title: ''
  type: APIReference
  url: https://www.npmjs.com/package/picfinder-sdk
- group: start
  title: ''
  type: SignUp
  url: https://picfinder.ai/sign-up-account-details
- group: start
  title: ''
  type: Login
  url: https://picfinder.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picfinder.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picfinder.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://picfinder.ai/support
- group: build
  href: https://artifacts.apis.io/picfinder/packages/picfinder-packages.yml
  title: ''
  type: Packages
  url: packages/picfinder-packages.yml
- group: build
  href: https://artifacts.apis.io/picfinder/packages/picfinder-packages.yml
  title: ''
  type: SDKs
  url: packages/picfinder-packages.yml
- group: auth
  href: https://artifacts.apis.io/picfinder/authentication/picfinder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picfinder-authentication.yml
- group: design
  href: https://artifacts.apis.io/picfinder/conventions/picfinder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/picfinder-conventions.yml
- group: agent
  href: https://artifacts.apis.io/picfinder/mcp/picfinder-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/picfinder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/picfinder/well-known/picfinder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/picfinder-well-known.yml
- group: auth
  href: https://artifacts.apis.io/picfinder/security/picfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picfinder-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/picfinder/llms/picfinder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picfinder-llms.txt
created: '2026-07-17'
description: PicFinder (PicFinder.ai) is an AI-powered image generation platform that turns text prompts into unlimited realistic, artistic, and abstract images in near real time. Beyond the consumer web app and Figma plugin, PicFinder exposes a developer API for programmatic image inference powered by the RunWare / DiffusionMaster inference platform. The API is delivered over a WebSocket connection and authenticated with an API key, and supports text-to-image and image-to-image generation, model and LoRA selection (including CivitAI models), ControlNet guidance, inpainting and outpainting, background removal, GAN upscaling, image-to-text interrogation, prompt enhancement, and similar-image retrieval. A first-party JavaScript / TypeScript SDK (picfinder-sdk) wraps the WebSocket protocol for both browser and Node.js environments. PicFinder was surfaced as an a16z portfolio company and profiled into the API Evangelist network.
image: https://picfinder.ai/favicon.ico
layout: provider
modified: '2026-07-20'
name: PicFinder
nav: Providers
network: true
overview: 'PicFinder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Image Generation, and Generative AI.


  PicFinder''s developer surface includes documentation, API reference, signup flow, support, authentication, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 17.9
      score: 14.7
      weight: 0.15
    base: 22.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 22.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/picfinder/picfinder-2026-09-02T151219.png
security:
- kind: authentication
  name: PicFinder Authentication
  slug: picfinder-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PicFinder Domain Security
  slug: picfinder-domain-security
  summary_line: TLSv1.3 · DMARC
slug: picfinder
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Image Generation
- Generative AI
- Image to Image
- Developer Tools
- SDK
- WebSocket
website: https://www.picfinder.ai/
---
