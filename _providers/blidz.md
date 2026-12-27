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
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.blidz.com/rss/
- group: auth
  href: https://artifacts.apis.io/blidz/security/blidz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blidz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blidz.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/blidz/en/collections/3847845-blidz-membership
- group: company
  title: ''
  type: Blog
  url: https://blog.blidz.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blidz.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blidz.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://blidz.com
- group: commercial
  href: https://artifacts.apis.io/blidz/terms/blidz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blidz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blidz/privacy/blidz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blidz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blidz/eligibility/blidz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blidz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blidz/ai-preferences/blidz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blidz-ai-preferences.yml
created: '2026-07-17'
description: Blidz is a membership-based social and gamified e-commerce platform ("Make Money, Save Money, Have Fun") offering deeply discounted deals across grocery, electronics, home goods, and other consumer categories through its iOS and Android shopping apps. Backed by General Catalyst, Blidz operates a consumer mobile marketplace rather than a public developer platform; as of this profile it publishes no developer portal, API documentation, or public API surface. This APIs.json profile captures the company identity and the security posture of its public web domain.
image: https://blidz.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Blidz
nav: Providers
network: true
overview: 'Blidz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Shopping, and Marketplace.


  Blidz''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 10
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blidz/blidz-2026-07-25T203312.png
security:
- kind: domain-security
  name: Blidz Domain Security
  slug: blidz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blidz
tags:
- Company
- Consumer
- E-Commerce
- Shopping
- Marketplace
- Mobile
- Retail
website: https://blidz.com
---
