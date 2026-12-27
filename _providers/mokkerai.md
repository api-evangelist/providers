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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Early-access v2 REST API that replaces product-photo backgrounds with AI-generated scenes and upscales images — the same functionality as the Mokker web app. Documented with a POST /v2/replace-backgro
  name: Mokker API
  slug: mokker-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mokkerai/plans/mokkerai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mokkerai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mokkerai/security/mokkerai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mokkerai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mokker.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mokker.ai/api
- group: commercial
  title: ''
  type: Pricing
  url: https://mokker.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://mokker.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.mokker.ai/login
- group: operate
  title: ''
  type: Support
  url: https://support.soona.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mokker.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mokker.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/mokkerai/terms/mokkerai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mokkerai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mokkerai/privacy/mokkerai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mokkerai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mokkerai/eligibility/mokkerai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mokkerai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mokkerai/ai-preferences/mokkerai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mokkerai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mokkerai/data-license/mokkerai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mokkerai-data-license.yml
created: '2026-07-17'
description: Mokker AI is an AI product-photography tool that replaces the background of a product photo with a realistic, AI-generated scene and upscales images, turning a plain product shot into studio-quality marketing imagery without Photoshop. It serves e-commerce sellers and marketers across categories like cosmetics, electronics, furniture, and jewellery. Mokker is now part of soona (soona.co/mokker) and exposes a v2 REST API in early access that offers the same background-replacement and upscale capabilities as its web app, with free API credits for developers building integrations. Mokker is backed by Point Nine and was added to the API Evangelist network as a portfolio lead.
image: https://framerusercontent.com/assets/xdLOSfokuQlszbASX5TOpMKlZw.jpg
layout: provider
modified: '2026-07-20'
name: Mokker.ai
nav: Providers
network: true
overview: 'Mokker.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Processing, Product Photography, and E-Commerce.


  Mokker.ai''s developer surface includes pricing, engineering blog, signup flow, support, and 11 more developer resources.'
plans:
- name: Mokker.ai Plans Pricing
  plan_count: 4
  slug: mokkerai-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 25.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mokkerai/mokkerai-2026-08-07T184055.png
security:
- kind: domain-security
  name: Mokker.ai Domain Security
  slug: mokkerai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mokkerai
tags:
- Company
- Artificial Intelligence
- Image Processing
- Product Photography
- E-Commerce
- Background Removal
- Computer Vision
- Generative AI
website: https://mokker.ai
---
