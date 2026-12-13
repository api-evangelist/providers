---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-21'
api_count: 0
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/magnific-ai/security/magnific-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnific-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magnific.ai
- group: company
  title: ''
  type: Website
  url: https://www.magnific.com
- group: start
  title: ''
  type: Login
  url: https://magnific.ai/login
- group: start
  title: ''
  type: Signup
  url: https://magnific.ai/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://magnific.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.magnific.ai
- group: company
  title: ''
  type: Blog
  url: https://magnific.ai/blog
- group: other
  title: ''
  type: Parent
  url: https://www.freepik.com
- group: other
  title: ''
  type: ParentAPI
  url: https://www.freepik.com/api
- group: other
  title: ''
  type: Acquisition
  url: https://techcrunch.com/2024/08/06/freepik-acquires-magnific-the-spanish-creator-of-an-ai-image-upscaling-tool/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/javilopen
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/emilioniko
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/magnific_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magnific-ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magnific-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://magnific.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://magnific.ai/privacy
coverage:
  checked: '2026-12-10'
  detail: Provider only offers a web app and no public API spec; attempts to fetch OpenAPI files returned 200 but were HTML shells without spec.
  evidence:
  - status: 200
    url: https://docs.magnific.com/openapi/magnific-api-v2-openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Magnific is a Spanish AI image enhancement startup, founded in 2023 by Javi Lopez and Emilio Nicolas, best known for its AI image upscaler and enhancer that hallucinates believable new detail at higher resolutions. The product line expanded from the original Upscaler into Relight (AI-driven scene relighting), Structure (compose-from-sketch), Style Transfer, Mystic (text-to-image), and Fluffy (consistent characters). Magnific was acquired by Freepik in May 2024 and continues to operate under the Magnific brand while powering Freepik's image enhancement surface. There is no publicly documented developer API for Magnific itself; access is via the web application at magnific.ai (now magnific.com) and through the Freepik AI suite, where related image generation and upscaling capabilities are exposed via the Freepik API. Customer support is handled through an Intercom-backed help center and the founders maintain a high-visibility presence on X/Twitter.
features:
- Upscaler — AI image upscaler that hallucinates believable new detail at higher resolutions (the original Magnific product).
- Relight — re-lights any image with AI, driven by text prompts, reference images, or 3D lighting setups.
- Structure — generates new images that respect the composition of a sketch, edge map, or reference image.
- Style Transfer — transfers the visual style of one image onto another while preserving structure.
- Mystic — Magnific's text-to-image generation model focused on photographic realism and creative control.
- Fluffy — character consistency model for keeping subjects recognizable across multiple generations.
- Creativity, HDR, and Resemblance sliders for fine-grained control over upscaling output.
- Web application with credit-based pricing tiers; no public developer API for Magnific itself.
- Freepik integration — Magnific capabilities are accessible through Freepik's broader AI creative suite following the 2024 acquisition.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/magnific-ai.png
layout: provider
modified: '2026-05-25'
name: Magnific
nav: Providers
network: true
overview: 'Magnific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Upscaling, Image Enhancement, Generative AI, and Image Generation.


  Magnific''s developer surface includes signup flow, pricing, support, engineering blog, and 14 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 9.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.06
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 7.1
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.28.1
  scored_at: '2026-11-21'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magnific-ai/magnific-ai-2026-06-20T184848.png
security:
- kind: domain-security
  name: Magnific Domain Security
  slug: magnific-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: magnific-ai
tags:
- Artificial Intelligence
- Image Upscaling
- Image Enhancement
- Generative AI
- Image Generation
- Computer Vision
- Creative Tools
- Relight
- Style Transfer
- Freepik
- Spain
website: https://magnific.ai
---
