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
  href: https://artifacts.apis.io/codewisp/security/codewisp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codewisp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codewisp.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://codewisp.ai/documentation
- group: company
  title: ''
  type: Blog
  url: https://codewisp.ai/blog
- group: operate
  title: ''
  type: FAQ
  url: https://codewisp.ai/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://codewisp.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://codewisp.ai/sign-in
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/QwYHZFpzpz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codewisp.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codewisp.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/codewisp/terms/codewisp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codewisp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codewisp/privacy/codewisp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codewisp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codewisp/eligibility/codewisp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codewisp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codewisp/ai-preferences/codewisp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codewisp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codewisp/data-license/codewisp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codewisp-data-license.yml
created: '2026-07-17'
description: Codewisp is an AI-powered game creation platform that lets anyone build and publish real web games from natural-language prompts, with no coding or game-development tools required. Users describe the game they want and the platform generates the code, structure, and assets automatically, supporting 2D, 3D, and multiplayer browser games with instant, prompt-driven refinement. Founded by game developer Elvin Fu and part of Y Combinator's Winter 2026 batch, Codewisp reports 2,000+ weekly active creators and 17,000+ games created, offering a browser-based block editor, a community explore and marketplace surface, and shareable instant-play links. Codewisp is a consumer creation product and does not currently publish a public developer API.
image: https://codewisp.ai/assets/og-image-homepage.png
layout: provider
modified: '2026-07-18'
name: Codewisp
nav: Providers
network: true
overview: 'Codewisp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Game Development, Artificial Intelligence, Generative AI, and No-Code.


  Codewisp''s developer surface includes documentation, engineering blog, FAQ, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 17.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.2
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
screenshot: https://apis.io/screenshots/codewisp/codewisp-2026-07-25T205932.png
security:
- kind: domain-security
  name: Codewisp Domain Security
  slug: codewisp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codewisp
tags:
- Company
- Game Development
- Artificial Intelligence
- Generative AI
- No-Code
- Games
- Developer Tools
- Y Combinator
website: https://codewisp.ai/
---
