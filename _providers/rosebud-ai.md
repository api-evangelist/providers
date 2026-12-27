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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rosebud-ai/security/rosebud-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rosebud-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rosebud.ai/
- group: company
  title: ''
  type: Blog
  url: https://lab.rosebud.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rosebud.ai/pricing
- group: company
  title: ''
  type: About
  url: https://lab.rosebud.ai/company
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/rosebud-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lab.rosebud.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lab.rosebud.ai/privacy-policy
- group: other
  title: ''
  type: Engineering
  url: https://rosebud.ai/engineering
- group: commercial
  href: https://artifacts.apis.io/rosebud-ai/terms/rosebud-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rosebud-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rosebud-ai/privacy/rosebud-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rosebud-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rosebud-ai/eligibility/rosebud-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rosebud-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rosebud-ai/ai-preferences/rosebud-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rosebud-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rosebud-ai/data-license/rosebud-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rosebud-ai-data-license.yml
created: '2026-07-17'
description: Rosebud AI is an AI-powered game creation platform that lets anyone build and deploy playable 3D games and interactive worlds from natural-language prompts, a workflow the company calls "Vibe Coding" — you describe scenes, rules, and behaviors and an AI assistant named "Rosie" writes and applies the underlying JavaScript. The platform runs on a custom engine designed for AI-era game development, featuring deterministic WASM-based physics, native real-time multiplayer, instant link-based sharing, and a built-in "Juice API" for camera effects, particle systems, and spatial audio. Founded in 2019 in San Francisco by CEO Lisha Li (Ph.D. in machine learning, UC Berkeley), Rosebud AI is backed by a16z. As of this enrichment pass the company ships a hosted consumer product and publishes no public developer API, OpenAPI/AsyncAPI specification, SDK packages, MCP server, or developer portal.
image: https://rosebud.ai/_next/static/media/rosebud-og-img.1yqlqo5pvhv8-.jpg
layout: provider
modified: '2026-07-21'
name: Rosebud AI
nav: Providers
network: true
overview: 'Rosebud AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Game Development, Game Creation, and No-Code.


  Rosebud AI''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.7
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
screenshot: https://apis.io/screenshots/rosebud-ai/rosebud-ai-2026-09-02T154126.png
security:
- kind: domain-security
  name: Rosebud AI Domain Security
  slug: rosebud-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rosebud-ai
tags:
- Company
- Artificial Intelligence
- Game Development
- Game Creation
- No-Code
- Vibe Coding
- Generative AI
- Multiplayer
- Consumer
website: https://rosebud.ai/
---
