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
  href: https://artifacts.apis.io/lenskart/security/lenskart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenskart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lenskart.com/
- group: company
  title: ''
  type: About
  url: https://www.lenskart.com/en-us/us_about_us
- group: company
  title: ''
  type: Blog
  url: https://blog.lenskart.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.lenskart.com/en-us/customer/account
- group: operate
  title: WhatsApp support
  type: Support
  url: https://api.whatsapp.com/send/?phone=918929853854
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lenskart.com/en-us/us_terms_conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lenskart.com/en-us/us_privacy_policy
- group: other
  title: ''
  type: ReturnPolicy
  url: https://www.lenskart.com/en-us/us_return_exchange
- group: other
  title: ''
  type: MobileApp
  url: https://www.lenskart.com/en-us/us_mobile_app
- group: agent
  href: https://artifacts.apis.io/lenskart/llms/lenskart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lenskart-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lenskart/terms/lenskart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lenskart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lenskart/privacy/lenskart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lenskart-privacy-policy.yml
created: '2026-07-17'
description: Lenskart is a direct-to-consumer eyewear company operating an omnichannel retail business across prescription eyeglasses, sunglasses, contact lenses and eye-care services. It sells through localized storefronts (India, United States, Singapore and other markets) and mobile apps, and merchandises its own house brands including Vincent Chase, John Jacobs, Lenskart Studio and Lenskart Boost alongside third-party labels. The digital experience layer includes 3D/AR virtual try-on and look comparison, a saved-prescription and prescription-history profile, order tracking and a loyalty program. Lenskart is backed by SoftBank Vision Fund. As of this enrichment pass Lenskart publishes no public developer portal, API reference, OpenAPI definition or client SDKs; the developer- and docs-named subdomains that resolve are gated behind Cloudflare and return 403 to unauthenticated clients, so no API surface could be verified.
image: https://static.lenskart.com/media/mobile/images/lenskart_icon_512X512.png
layout: provider
modified: '2026-07-19'
name: Lenskart
nav: Providers
network: true
overview: 'Lenskart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Eyewear.


  Lenskart''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lenskart/lenskart-2026-10-11T190425.png
security:
- kind: domain-security
  name: Lenskart Domain Security
  slug: lenskart-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: lenskart
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Eyewear
- Direct to Consumer
- Optical
- Omnichannel
website: https://www.lenskart.com/
---
