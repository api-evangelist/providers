---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.styleframe.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/glyf/plans/glyf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glyf-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.styleframe.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.styleframe.ai/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/glyf/security/glyf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glyf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.styleframe.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.styleframe.ai/signin
- group: operate
  title: ''
  type: Support
  url: https://www.styleframe.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.styleframe.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.styleframe.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glyfspace
- group: commercial
  href: https://artifacts.apis.io/glyf/terms/glyf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glyf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glyf/privacy/glyf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glyf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glyf/eligibility/glyf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glyf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glyf/ai-preferences/glyf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glyf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glyf/data-license/glyf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glyf-data-license.yml
created: '2026-07-17'
description: Glyf is an AI-powered creative tool for motion designers, studios, and creative teams, backed by Andreessen Horowitz (a16z Speedrun). It transforms 2D animations into stylized 3D with custom textures and effects, enhances live-action footage, and lets creators train bespoke AI models to match their own artistic direction, with exports into After Effects, Nuke, and other compositing pipelines. The product has since been rebranded and now ships as StyleFrame (www.styleframe.ai), a timeline-based, keyframe-driven video-generation platform where creators place keyframes and prompt tracks to control every frame of an animation. As of this enrichment pass, Glyf/StyleFrame is a consumer-facing creative application with no public API, developer documentation, OpenAPI definition, SDK, or machine-readable discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glyf.png
layout: provider
modified: '2026-10-06'
name: Glyf
nav: Providers
network: true
overview: 'Glyf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Creative Tools, Motion Graphics, and Video Generation.


  Glyf''s developer surface includes pricing, engineering blog, signup flow, support, and 12 more developer resources.'
plans:
- name: Glyf Plans Pricing
  plan_count: 8
  slug: glyf-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 21.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 20.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glyf/glyf-2026-07-25T215940.png
security:
- kind: domain-security
  name: Glyf Domain Security
  slug: glyf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glyf
tags:
- Company
- Artificial Intelligence
- Creative Tools
- Motion Graphics
- Video Generation
- Generative AI
- Design
website: https://www.styleframe.ai/
---
