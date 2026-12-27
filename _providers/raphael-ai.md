---
access_model:
  confidence: low
  gated: private
  gated_source:
  - apis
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
api_count: 1
apis:
- description: Consumer AI image and video generation product. No public API is offered yet (stated as coming in the near future); the only machine-readable surface is an llms.txt product/marketing discovery index.
  name: Raphael AI
  provenance: unpublished
  slug: raphael-ai
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/raphael-ai/security/raphael-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raphael-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/raphael-ai/plans/raphael-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raphael-ai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://raphael.app
- group: commercial
  title: ''
  type: Pricing
  url: https://raphael.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raphael.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raphael.app/tos
- group: commercial
  href: https://artifacts.apis.io/raphael-ai/terms/raphael-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raphael-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raphael-ai/privacy/raphael-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raphael-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raphael-ai/eligibility/raphael-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raphael-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/raphael-ai/data-license/raphael-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raphael-ai-data-license.yml
coverage:
  checked: '2026-09-13'
  detail: Raphael AI is a consumer AI image/video web app; its own pricing FAQ states "we don't have a public API at the moment but will be offering one in the near future," and no API host exists (api.raphael.app is NXDOMAIN). The only machine-readable surface is a marketing llms.txt.
  evidence:
  - status: 200
    url: https://raphael.app/pricing
  - status: 404
    url: https://raphael.app/openapi.json
  - status: 404
    url: https://raphael.app/mcp
  - status: 404
    url: https://raphael.app/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-09-12'
description: A free, no-signup AI image and video generator (text-to-image, image-to-image, image editing, outpaint, background removal, text-to-video, image-to-video) that aggregates multiple underlying models (Nano Banana, Seedream, GPT Image, Veo, Kling and more). Currently exposes an llms.txt product/marketing index but no public API, MCP server, or agent skills; the provider states a public API is planned for the near future.
layout: provider
modified: '2026-09-13'
name: Raphael AI
nav: Providers
network: true
overview: 'Raphael AI publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Artificial Intelligence, Image Generation, Image to Image, Image Editing, and Video Generation.


  Raphael AI''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Raphael AI Plans Pricing
  plan_count: 4
  slug: raphael-ai-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 18.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raphael-ai/raphael-ai-2026-10-11T113124.png
security:
- kind: domain-security
  name: Raphael AI Domain Security
  slug: raphael-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raphael-ai
tags:
- Artificial Intelligence
- Image Generation
- Image to Image
- Image Editing
- Video Generation
- Generative Media
- Model Aggregator
website: https://raphael.app
---
