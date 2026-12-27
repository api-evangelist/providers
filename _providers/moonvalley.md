---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/moonvalley/security/moonvalley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonvalley-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/moonvalley/llms/moonvalley-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonvalley-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.moonvalley.com/
- group: start
  title: Public API (waitlist)
  type: DeveloperPortal
  url: https://www.moonvalley.com/api
- group: company
  title: Beyond The Frame
  type: Blog
  url: https://www.moonvalley.com/beyondtheframe
- group: operate
  title: Discord Community
  type: Support
  url: https://discord.gg/JxQhZD7yHP
- group: start
  title: ''
  type: SignUp
  url: https://app.moonvalley.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moonvalley.com/legal-trust-safety/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moonvalley.com/legal-trust-safety/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/moonvalley/terms/moonvalley-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moonvalley-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moonvalley/privacy/moonvalley-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moonvalley-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moonvalley/eligibility/moonvalley-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moonvalley-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moonvalley/ai-preferences/moonvalley-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moonvalley-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moonvalley/data-license/moonvalley-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moonvalley-data-license.yml
created: '2026-07-17'
description: Moonvalley is an AI research lab building Marey, a studio-grade generative video model for filmmakers. Marey generates cinematic image-to-video and text-to-video with precise creative controls — pose transfer, camera control, motion transfer, and trajectory control — and is trained exclusively on licensed data, which Moonvalley markets as a "commercially safe" model for professional production. Marey launched publicly in July 2025. A first-party public API is announced but currently waitlist-only; developers can run Marey today through inference partners fal.ai and ComfyUI. Backed by Bessemer Venture Partners and General Catalyst.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moonvalley.png
layout: provider
modified: '2026-07-20'
name: Moonvalley
nav: Providers
network: true
overview: 'Moonvalley is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Video.


  Moonvalley''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.0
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
screenshot: https://apis.io/screenshots/moonvalley/moonvalley-2026-08-07T184246.png
security:
- kind: domain-security
  name: Moonvalley Domain Security
  slug: moonvalley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moonvalley
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Video
- Media
- Filmmaking
- Machine Learning
website: https://www.moonvalley.com/
---
