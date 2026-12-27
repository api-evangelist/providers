---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
- group: agent
  href: https://artifacts.apis.io/bandsaas-com/llms/bandsaas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bandsaas-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bandsaas-com/hosts/bandsaas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bandsaas-com-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://bandsaas.com/editorial/team
- group: auth
  href: https://artifacts.apis.io/bandsaas-com/security/bandsaas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bandsaas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bandsaas.com/
- group: company
  title: ''
  type: Blog
  url: https://bandsaas.com/features/blog-news
- group: commercial
  title: ''
  type: Pricing
  url: https://bandsaas.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://bandsaas.com/user/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bandsaas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bandsaas.com/privacy
- group: commercial
  href: https://artifacts.apis.io/bandsaas-com/terms/bandsaas-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bandsaas-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bandsaas-com/privacy/bandsaas-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bandsaas-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bandsaas-com/eligibility/bandsaas-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bandsaas-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bandsaas-com/ai-preferences/bandsaas-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bandsaas-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bandsaas-com/data-license/bandsaas-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bandsaas-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No public developer program or API documentation was found on the provider's site or API host.
  evidence:
  - status: 404
    url: https://api.bandsaas.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: BandSaaS is an all‑in‑one artist platform that lets musicians license their music to AI companies on a per‑use basis, register tracks by ISRC, and maintain a provable audit trail of who accessed their work. It also provides direct‑to‑fan tools such as music sales, merch, ticketing, fan subscriptions, crowdfunding, and integrates with Spotify, Apple Music, YouTube, Instagram, TikTok, and SoundCloud. The platform charges a 1.5% fee and offers custom domain support with automatic SSL.
image: https://prodmedia.tyga.host/public/tyga.cloud/landing/bandsaas.com/bandsaas-black-words.svg
layout: provider
modified: '2026-11-02'
name: BandSaaS
nav: Providers
network: true
overview: 'BandSaaS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Music, Licensing, Artists, and Platform.


  BandSaaS''s developer surface includes engineering blog, pricing, signup flow, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BandSaaS Authentication
  slug: bandsaas-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BandSaaS Domain Security
  slug: bandsaas-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bandsaas-com
tags:
- Artificial Intelligence
- Music
- Licensing
- Artists
- Platform
website: https://bandsaas.com/
---
