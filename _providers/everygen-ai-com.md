---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Developer documentation for EveryGen AI API (no public contract available).
  name: EveryGen AI API
  slug: everygen-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/everygen-ai-com/plans/everygen-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everygen-ai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/everygen-ai-com/llms/everygen-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everygen-ai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/everygen-ai-com/well-known/everygen-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everygen-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/hosts/everygen-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everygen-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/vendors/everygen-ai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everygen-ai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everygen-ai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everygen-ai.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/everygen-ai-com/security/everygen-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everygen-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everygen-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://everygen-ai.com/docs
- group: company
  title: ''
  type: Blog
  url: https://everygen-ai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://everygen-ai.com/pricing
- group: commercial
  href: https://artifacts.apis.io/everygen-ai-com/terms/everygen-ai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everygen-ai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/privacy/everygen-ai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everygen-ai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/eligibility/everygen-ai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everygen-ai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everygen-ai-com/ai-preferences/everygen-ai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everygen-ai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everygen-ai-com/data-license/everygen-ai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everygen-ai-com-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation is served as a JavaScript-rendered SPA, with no machine‑readable OpenAPI or other contract published.
  evidence:
  - status: 200
    url: https://everygen-ai.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: EveryGen AI provides a creative studio platform that leverages generative AI to produce videos, images, audio, and motion graphics. Users can generate AI-driven video content from text, images, or reference footage, edit existing media, and apply AI tools for branding, advertising, and storytelling. The service offers multiple AI models such as Veo, Wan, Kling, and Seedance, each optimized for quality, speed, and control, supporting features like text‑to‑video, image‑to‑video, audio generation, and motion control. The platform includes a developer portal with APIs for integration, pricing plans, and a community of creators.
image: https://everygen-ai.com/logo.png
layout: provider
modified: '2026-11-07'
name: EveryGen AI
nav: Providers
network: true
overview: 'EveryGen AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Generation, Image Generation, Audio Generation, and Creative Studio.


  EveryGen AI''s developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: EveryGen AI Plans Pricing
  plan_count: 3
  slug: everygen-ai-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 17.9
      score: 7.9
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.45
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EveryGen AI Domain Security
  slug: everygen-ai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: everygen-ai-com
tags:
- Artificial Intelligence
- Video Generation
- Image Generation
- Audio Generation
- Creative Studio
- Machine Learning
website: https://everygen-ai.com/
---
