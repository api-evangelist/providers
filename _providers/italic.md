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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://italic.com/
- group: company
  title: ''
  type: Blog
  url: https://www.italic.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://app.commslayer.com/hc/italic-help-center/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.italic.com/pages/membership
- group: start
  title: ''
  type: SignUp
  url: https://www.italic.com/account/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.italic.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.italic.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/italic/security/italic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/italic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/italic/terms/italic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/italic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/italic/privacy/italic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/italic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/italic/eligibility/italic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/italic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/italic/ai-preferences/italic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/italic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/italic/data-license/italic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/italic-data-license.yml
created: '2026-07-17'
description: Italic is a direct-to-consumer home goods brand founded in 2018, bringing Mediterranean-inspired beauty to everyday living. The company sells premium bedding, bath towels and robes, beach cabana towels, cashmere throws, decor, and kitchenware (chef knives and flatware), organized into themed collections such as Havana, Amalfi, and Riviera. Italic operates a membership program, "Italic Bold," and runs a Shopify-based storefront with a customer help center, wholesale and trade programs, and an active blog. Backed by venture investors including Canaan Partners and Kindred Ventures, Italic is a consumer e-commerce retailer with no public developer API surface; this API Evangelist profile captures its company identity, website properties, and domain security posture.
image: https://italic.com/static/icons/italic-2026-logo.svg
layout: provider
modified: '2026-07-19'
name: Italic
nav: Providers
network: true
overview: 'Italic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Consumer, and Home Goods.


  Italic''s developer surface includes engineering blog, support, pricing, signup flow, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/italic/italic-2026-07-25T223003.png
security:
- kind: domain-security
  name: Italic Domain Security
  slug: italic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: italic
tags:
- Company
- E-Commerce
- Retail
- Consumer
- Home Goods
- Direct to Consumer
- Marketplace
- Membership
website: https://italic.com/
---
