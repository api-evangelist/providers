---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.wingstop.com/blog/
- group: auth
  href: https://artifacts.apis.io/wingstop/security/wingstop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wingstop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wingstop.com
- group: other
  title: ''
  type: Corporate
  url: https://ir.wingstop.com
- group: other
  title: ''
  type: Ordering
  url: https://www.wingstop.com/order
- group: other
  title: ''
  type: Loyalty
  url: https://www.wingstop.com/rewards
- group: start
  title: ''
  type: Signup
  url: https://www.wingstop.com/account/sign-up
- group: company
  title: ''
  type: Careers
  url: https://www.wingstop.com/careers
- group: operate
  title: ''
  type: Support
  url: https://www.wingstop.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wingstop.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wingstop.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wingstop-restaurants-inc-
- group: other
  title: ''
  type: X
  url: https://x.com/wingstop
- group: commercial
  href: https://artifacts.apis.io/wingstop/plans/wingstop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wingstop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wingstop/rate-limits/wingstop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wingstop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wingstop/finops/wingstop-finops.yml
  title: ''
  type: FinOps
  url: finops/wingstop-finops.yml
- group: commercial
  href: https://artifacts.apis.io/wingstop/terms/wingstop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wingstop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wingstop/privacy/wingstop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wingstop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wingstop/eligibility/wingstop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wingstop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wingstop/ai-preferences/wingstop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wingstop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wingstop/data-license/wingstop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wingstop-data-license.yml
created: '2026-04-19'
description: 'Wingstop Inc. (NASDAQ: WING) is a US-based quick-service restaurant chain specializing in cooked-to-order chicken wings, tenders, and sides across thousands of franchised and company-owned locations. Wingstop is digital-first - digital transactions account for the large majority of systemwide sales - built on its proprietary MyWingstop ordering platform and the Club Wingstop loyalty program, with consumer ordering via wingstop.com, native iOS and Android apps, and third-party delivery marketplaces (DoorDash, Uber Eats, Grubhub). Wingstop does not operate a public developer program or publish open API documentation. There is no developer.wingstop.com (the host does not resolve), and ordering, loyalty, menu, and POS integrations flow through bilateral corporate and franchisee technology programs rather than open developer endpoints.'
finops:
- has_sources: true
  method: generated
  name: Wingstop Finops
  primary_unit: ''
  service_category: Restaurants
  slug: wingstop-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wingstop.png
layout: provider
modified: '2026-10-06'
name: Wingstop
nav: Providers
network: true
overview: 'Wingstop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Quick Service Restaurant, Fast Food, Online Ordering, and Mobile Ordering.


  Wingstop''s developer surface includes engineering blog, signup flow, support, and 18 more developer resources.'
plans:
- name: Wingstop Plans Pricing
  plan_count: 1
  slug: wingstop-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Wingstop Rate Limits
  slug: wingstop-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wingstop/wingstop-2026-06-20T201518.png
security:
- kind: domain-security
  name: Wingstop Domain Security
  slug: wingstop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wingstop
tags:
- Restaurant
- Quick Service Restaurant
- Fast Food
- Online Ordering
- Mobile Ordering
- Loyalty
- Delivery
website: https://www.wingstop.com
---
