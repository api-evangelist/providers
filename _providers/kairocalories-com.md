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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Kairo calorie tracking app, providing endpoints for food photo analysis and user data.
  name: Kairo API
  slug: kairo
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kairocalories-com/plans/kairocalories-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kairocalories-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/kairocalories-com/security/kairocalories-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kairocalories-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/kairocalories-com/llms/kairocalories-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kairocalories-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kairocalories-com/well-known/kairocalories-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kairocalories-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kairocalories-com/well-known/kairocalories-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kairocalories-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kairocalories-com/hosts/kairocalories-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kairocalories-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kairocalories-com/vendors/kairocalories-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kairocalories-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kairocalories.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://kairocalories.com/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kairocalories.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kairocalories.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://kairocalories.com/en/blog
- group: auth
  href: https://artifacts.apis.io/kairocalories-com/security/kairocalories-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kairocalories-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kairocalories-com/security/kairocalories-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kairocalories-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kairocalories.com/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found on api.kairocalories.com despite probing known paths.
  evidence:
  - status: 403
    url: https://api.kairocalories.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kairo offers an AI-powered calorie and macro tracking app that lets users snap a photo of their meals to instantly receive nutritional information. The app provides tools such as calorie, BMI, and macro calculators, integrates with Apple Health, and includes social features for motivation. Available on iOS with a subscription model, Kairo emphasizes privacy and GDPR compliance, and is built in Germany.
image: https://kairocalories.com/og-image.png
layout: provider
modified: '2026-11-13'
name: Kairo
nav: Providers
network: true
overview: 'Kairo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Nutrition, Artificial Intelligence, Mobile App, and Fitness.


  Kairo''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Kairo Plans Pricing
  plan_count: 2
  slug: kairocalories-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kairocalories-com/kairocalories-com-2026-12-08T222334.png
security:
- kind: domain-security
  name: Kairo Domain Security
  slug: kairocalories-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kairo Vulnerability Disclosure
  slug: kairocalories-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kairocalories-com
tags:
- Health
- Nutrition
- Artificial Intelligence
- Mobile App
- Fitness
website: https://kairocalories.com/
---
