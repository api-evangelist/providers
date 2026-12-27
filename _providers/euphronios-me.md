---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    cli: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Euphronios AI offers a programmatic API for its AI generation tools, currently gated behind authentication.
  name: Euphronios AI API
  slug: euphronios-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/euphronios-me/plans/euphronios-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/euphronios-me-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/euphronios-me/well-known/euphronios-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/euphronios-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/euphronios-me/hosts/euphronios-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/euphronios-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/euphronios-me/vendors/euphronios-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/euphronios-me-vendors.yml
- group: auth
  href: https://artifacts.apis.io/euphronios-me/security/euphronios-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/euphronios-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.euphronios.me/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.euphronios.me/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.euphronios.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.euphronios.me/privacy
- group: company
  title: ''
  type: About
  url: https://www.euphronios.me/about
- group: operate
  title: ''
  type: Contact
  url: https://www.euphronios.me/contact
- group: commercial
  href: https://artifacts.apis.io/euphronios-me/terms/euphronios-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/euphronios-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/euphronios-me/privacy/euphronios-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/euphronios-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/euphronios-me/eligibility/euphronios-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/euphronios-me-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/euphronios-me/data-license/euphronios-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/euphronios-me-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: The MCP endpoint https://www.euphronios.me/api/mcp returns 401 Unauthorized, indicating the API requires authentication.
  evidence:
  - status: 401
    url: https://www.euphronios.me/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Euphronios AI is an AI-powered creative studio that lets users generate high-quality images, videos, and voice content. Leveraging models such as OpenAI’s GPT-4 image generation, MiniMax video tools, and third-party providers, the platform offers editing, 3-D model creation, and lip-sync capabilities. Users can purchase credits or subscribe to plans, with transparent pricing and a secure checkout via Stripe. The service emphasizes user privacy, data security, and compliance with applicable regulations.
image: https://www.euphronios.me/AiImages/gpt-image-25-rain-ramen.jpg
layout: provider
modified: '2026-11-07'
name: Euphronios AI
nav: Providers
network: true
overview: 'Euphronios AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Voice Synthesis, and Creative Studio.


  Euphronios AI''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Euphronios AI Plans Pricing
  plan_count: 4
  slug: euphronios-me-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Euphronios AI Rate Limits
  slug: euphronios-me-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.9
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Euphronios AI Authentication
  slug: euphronios-me-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Euphronios AI Domain Security
  slug: euphronios-me-domain-security
  summary_line: TLSv1.3 · HSTS
slug: euphronios-me
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Voice Synthesis
- Creative Studio
website: https://www.euphronios.me/
---
