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
  href: https://artifacts.apis.io/petfolk/security/petfolk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petfolk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://petfolk.com/
- group: start
  title: ''
  type: Login
  url: https://petfolk.com/login
- group: start
  title: ''
  type: SignUp
  url: https://petfolk.com/book
- group: operate
  title: ''
  type: Support
  url: https://petfolk.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://petfolk.com/faq
- group: company
  title: ''
  type: Blog
  url: https://petfolk.com/petfolklore
- group: commercial
  title: ''
  type: Pricing
  url: https://petfolk.com/services/pricing
- group: company
  title: ''
  type: PressRoom
  url: https://petfolk.com/pressroom
- group: company
  title: ''
  type: Careers
  url: https://petfolk.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://petfolk.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://petfolk.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/petfolk/llms/petfolk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petfolk-llms.txt
- group: agent
  href: https://artifacts.apis.io/petfolk/well-known/petfolk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/petfolk-well-known.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/petfolk_stock/
- group: commercial
  href: https://artifacts.apis.io/petfolk/terms/petfolk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/petfolk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/petfolk/privacy/petfolk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/petfolk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/petfolk/eligibility/petfolk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/petfolk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/petfolk/ai-preferences/petfolk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/petfolk-ai-preferences.yml
created: '2026-08-02'
description: 'Petfolk is a Charlotte, North Carolina based veterinary care company that operates a network of modern, company-owned pet care centers across the US Southeast and Texas, paired with a consumer mobile app. Founded and led by veterinarian Dr. Audrey Wystrach, Petfolk provides primary and wellness care, sick and urgent care, dentistry, surgery, spay and neuter, vaccinations and diagnostics for dogs and cats, delivered under a "gentle handling" clinical model with seven-day-a-week hours and published, transparent pricing. The Petfolk iOS and Android app lets pet parents book in-person or virtual appointments, message their care team around the clock, request medications and access their pet''s medical records; a paid PetfolkCare membership layers on 24/7 veterinary support and per-visit savings. The company raised a $40M Series B in October 2023 led by Movendo Capital, with White Star Capital and Idea Farm Ventures participating. Petfolk is a consumer veterinary services operator,
  not an API provider: as of this profiling pass it publishes no public developer portal, API documentation, OpenAPI/GraphQL contract, SDKs or MCP server. It does publish a hand-authored llms.txt at the site root, which is the company''s only machine-readable, agent-facing surface.'
image: https://images.ctfassets.net/hivti1x80euy/69WzFpgg5SgRxcyeM6VeRP/5d82cdb7cf00e502733318a0125f3816/social_og_72369bd6-c9fe-4947-bb69-891c1daf2cb5.webp
layout: provider
modified: '2026-08-02'
name: Petfolk
nav: Providers
network: true
overview: 'Petfolk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Veterinary, Veterinary Care, Animal Health, Pet Care, and Pet Health.


  Petfolk''s developer surface includes signup flow, support, FAQ, engineering blog, pricing, and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/petfolk/petfolk-2026-09-02T151114.png
security:
- kind: domain-security
  name: Petfolk Domain Security
  slug: petfolk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: petfolk
tags:
- Veterinary
- Veterinary Care
- Animal Health
- Pet Care
- Pet Health
- Healthcare
- Telehealth
- Virtual Care
- Urgent Care
- Clinics
- Membership
- Consumer Health
- Mobile App
- North Carolina
website: https://petfolk.com/
---
