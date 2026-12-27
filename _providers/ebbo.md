---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ebbo/plans/ebbo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ebbo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ebbo/rate-limits/ebbo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ebbo-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/ebbo/security/ebbo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebbo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ebbo.com
- group: company
  title: ''
  type: Blog
  url: https://www.ebbo.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.ebbo.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ebbo.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ebbo.com/terms-of-use/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ebbo.com/feed/
- group: agent
  href: https://artifacts.apis.io/ebbo/llms/ebbo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ebbo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ebbo/terms/ebbo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ebbo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ebbo/privacy/ebbo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ebbo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ebbo/eligibility/ebbo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ebbo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ebbo/data-license/ebbo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ebbo-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Ebbo's Integration Management page markets "an advanced API framework" and lists "API documentation", "Permission-based access" and "Permission Throttling" as API resources, but links none of them — api., docs. and developer.ebbo.com do not resolve, every spec path 404s on www.ebbo.com, and the only route to the reference is the "Get in touch" contact form.
  evidence:
  - status: 200
    url: https://www.ebbo.com/solutions/technology/integration/
  - status: 404
    url: https://www.ebbo.com/openapi.json
  - status: 404
    url: https://www.ebbo.com/.well-known/api-catalog
  - status: 404
    url: https://www.ebbo.com/pricing/
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Ebbo is an enterprise loyalty and promotional marketing technology company that helps brands build lasting customer relationships and grow revenue through engagement. Its platform powers paid, tiered, and engagement-based loyalty programs alongside promotional overlays such as sweepstakes, instant wins, contests, and user-generated-content campaigns, supported by real-time performance dashboards, purchase validation, and advanced privacy and security controls. Ebbo pairs this technology with full-service program design, creative, program management, data analytics, rewards sourcing, and customer service for brands including T-Mobile, Lowe's, and FULLBEAUTY Brands. Backed by Norwest Venture Partners.
image: https://www.ebbo.com/wp-content/themes/_ws/logo.svg
layout: provider
modified: '2026-08-13'
name: Ebbo
nav: Providers
network: true
overview: 'Ebbo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loyalty, Marketing Technology, Promotions, and Customer Engagement.


  Ebbo''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Ebbo Plans Pricing
  plan_count: 0
  slug: ebbo-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Ebbo Rate Limits
  slug: ebbo-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/ebbo/ebbo-2026-07-25T212725.png
security:
- kind: domain-security
  name: Ebbo Domain Security
  slug: ebbo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ebbo
tags:
- Company
- Loyalty
- Marketing Technology
- Promotions
- Customer Engagement
- Rewards
- Sweepstakes
- Loyalty & Incentives
website: https://ebbo.com
---
