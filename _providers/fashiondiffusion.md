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
  band: agent-aware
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for asynchronous AI fashion generation tasks. Authenticates with a single long-lived bearer API key (Authorization: Bearer fd_live_xxx); the secret is shown only once at creation and a key ma'
  name: Fashion Diffusion Public API
  slug: fashion-diffusion-public-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/fashiondiffusion/plans/fashiondiffusion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fashiondiffusion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fashiondiffusion/rate-limits/fashiondiffusion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fashiondiffusion-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.fashiondiffusion.ai/
- group: auth
  href: https://artifacts.apis.io/fashiondiffusion/security/fashiondiffusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fashiondiffusion-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fashiondiffusion.ai/playground/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fashiondiffusion.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.fashiondiffusion.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fashiondiffusion.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fashiondiffusion.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.fashiondiffusion.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FashionDiffusion
- group: operate
  title: ''
  type: Support
  url: mailto:support@fashiondiffusion.ai
- group: design
  href: https://artifacts.apis.io/fashiondiffusion/conformance/fashiondiffusion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fashiondiffusion-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fashiondiffusion/conformance/fashiondiffusion-conformance.yml
  title: ''
  type: Compliance
  url: conformance/fashiondiffusion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fashiondiffusion/llms/fashiondiffusion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fashiondiffusion-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fashiondiffusion/terms/fashiondiffusion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fashiondiffusion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fashiondiffusion/privacy/fashiondiffusion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fashiondiffusion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fashiondiffusion/eligibility/fashiondiffusion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fashiondiffusion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fashiondiffusion/ai-preferences/fashiondiffusion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fashiondiffusion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fashiondiffusion/data-license/fashiondiffusion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fashiondiffusion-data-license.yml
created: '2026-08-31'
description: 'AI fashion design and commercial photography platform for brands and creators, offering a generative AI fashion suite — virtual try-on, AI model and outfit generation, flat lay production, background change and removal, garment recolor, face swap and fashion video. Fashion Diffusion exposes a bearer-key REST Public API at https://www.fashiondiffusion.ai/api/public/v1/ built on a submit-and-poll task model: a generation request returns HTTP 202 with a task id, and the caller polls until the task reaches SUCCEEDED or FAILED. The published reference documents four operations across two capabilities — Virtual Try-On and AI Inpainting submission plus task query and cursor-paginated task list — while marketing advertises more than 18 endpoints. There is no OpenAPI, GraphQL schema, Postman collection, MCP server, agent card, SDK, webhook surface, status page or changelog, and the reference states plainly that this version carries no idempotency protection.'
image: https://zhiyi-image.oss-cn-hangzhou.aliyuncs.com/devops/comfyui/input/demo/web-assets/fd-web/v20260806/images/product-hero/home.webp
layout: provider
modified: '2026-08-31'
name: Fashion Diffusion
nav: Providers
network: true
overview: 'Fashion Diffusion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fashion, E-Commerce, Retail, Generative AI, and Image Generation.


  Fashion Diffusion''s developer surface includes pricing, signup flow, engineering blog, support, and 16 more developer resources.'
plans:
- name: Fashion Diffusion Plans Pricing
  plan_count: 4
  slug: fashiondiffusion-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Fashion Diffusion Rate Limits
  slug: fashiondiffusion-rate-limits
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    base: 34.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fashiondiffusion/fashiondiffusion-2026-09-02T145503.png
security:
- kind: authentication
  name: Fashion Diffusion Authentication
  slug: fashiondiffusion-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fashion Diffusion Domain Security
  slug: fashiondiffusion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fashiondiffusion
tags:
- Fashion
- E-Commerce
- Retail
- Generative AI
- Image Generation
- Virtual Try-On
- Computer Vision
- Video Generation
- Product Photography
- Creative / Design Tools
website: https://www.fashiondiffusion.ai/
---
