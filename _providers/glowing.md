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
  href: https://artifacts.apis.io/glowing/security/glowing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glowing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glowing.com
- group: operate
  title: ''
  type: Support
  url: https://support.glowing.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://glowing.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://glowing.com/premium
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glowing.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glowing.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/glowing/terms/glowing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glowing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glowing/privacy/glowing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glowing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glowing/eligibility/glowing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glowing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glowing/ai-preferences/glowing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glowing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glowing/data-license/glowing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glowing-data-license.yml
created: '2026-07-17'
description: 'Glow (glowing.com) is a women''s health and reproductive-health technology company whose consumer mobile apps track periods, ovulation, fertility, pregnancy, and early baby development for a community of more than 25 million members. Its app suite spans Glow (ovulation and fertility), Eve by Glow (period tracking), Glow Nurture (pregnancy), and Glow Baby (infant development), and it layers AI-powered health insights through GlowGPT along with a Glow Premium subscription and a companion Glow Shop for hardware such as basal thermometers, test strips, and a smart breast pump. Surfaced as a portfolio company of Slow Ventures and added to the API Evangelist network, Glow is a consumer app business with no public developer program: no API portal, developer documentation, SDKs, or OpenAPI surface could be located during enrichment.'
image: https://glowing.com/wp-content/uploads/2023/05/cropped-glow-favicon-300x300.png
layout: provider
modified: '2026-07-19'
name: Glow
nav: Providers
network: true
overview: 'Glow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Women''s Health, Reproductive Health, and Fertility.


  Glow''s developer surface includes support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.66
  coverage:
    artifact_dirs: 11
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
  previous_composite: 13.7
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
screenshot: https://apis.io/screenshots/glowing/glowing-2026-07-25T215930.png
security:
- kind: domain-security
  name: Glow Domain Security
  slug: glowing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: glowing
tags:
- Company
- Health
- Women's Health
- Reproductive Health
- Fertility
- Pregnancy
- Period Tracking
- Consumer App
- Mobile
- Femtech
website: https://glowing.com
---
