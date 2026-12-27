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
api_count: 1
apis:
- description: 'Property Capsule''s Developer API, announced live on 2020-06-18 in the company''s public release notes: "Our robust API is now live! Now your developers can access PropertyCapsule data outside of our pl'
  name: Property Capsule Developer API
  slug: property-capsule-developer-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/property-capsule/security/property-capsule-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/property-capsule-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://propertycapsule.com/
- group: docs
  title: Product Details
  type: Documentation
  url: https://propertycapsule.com/details
- group: operate
  title: Support
  type: Support
  url: http://support.propertycapsule.com/
- group: operate
  title: Contact
  type: Contact
  url: https://propertycapsule.com/contact
- group: operate
  title: Help Center
  type: HelpCenter
  url: https://propertycapsule.zendesk.com/hc/en-us
- group: operate
  href: https://artifacts.apis.io/property-capsule/changelog/property-capsule-changelog.yml
  title: Release Notes
  type: ChangeLog
  url: changelog/property-capsule-changelog.yml
- group: design
  href: https://artifacts.apis.io/property-capsule/lifecycle/property-capsule-lifecycle.yml
  title: Lifecycle
  type: Lifecycle
  url: lifecycle/property-capsule-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/property-capsule/plans/property-capsule-plans-pricing.yml
  title: Plans and Pricing
  type: Plans
  url: plans/property-capsule-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/property-capsule/rate-limits/property-capsule-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/property-capsule-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/property-capsule/llms/property-capsule-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/property-capsule-llms.txt
- group: start
  title: Enterprise Login
  type: Login
  url: https://admin.propertycapsule.com
- group: start
  title: Retail Marketplace Sign Up
  type: SignUp
  url: https://maps.propertycapsule.com/map/sign-up
coverage:
  checked: '2026-08-13'
  detail: Property Capsule announced a Developer API live on 2020-06-18 and told developers to "contact our support team" for it, and api.propertycapsule.com is up and serving two path-versioned majors — but every path on that host answers with the plain-text body "You must authenticate.", and the 62-article public help center has no developer section at all, so the reference only exists for signed customers.
  evidence:
  - status: 200
    url: https://api.propertycapsule.com/api/v1/
  - status: 200
    url: https://api.propertycapsule.com/api
  - status: 200
    url: https://propertycapsule.zendesk.com/hc/en-us/articles/360050724134-Release-Notes-June-18th-2020
  - status: 200
    url: https://propertycapsule.com/openapi.json
  - status: 301
    url: https://propertycapsule.com/pricing
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Property Capsule (PropertyCapsule) is a retail and commercial real estate marketing automation and prospecting platform for landlords and brokers. It centralizes property, tenant, and availability data in one place and automatically publishes it as flyers, tourbooks, interactive site plans, aerials, demographics, and competition maps across web and iPad leasing apps. Founded around 2014, the company was acquired by VTS in October 2019 and its capabilities were folded into the VTS Market product. This profile was surfaced as a portfolio company of trinity-ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/property-capsule.png
layout: provider
modified: '2026-08-13'
name: Property Capsule
nav: Providers
network: true
overview: 'Property Capsule is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Commercial Real Estate, and Retail.


  Property Capsule''s developer surface includes documentation, support, changelog, signup flow, and 9 more developer resources.'
plans:
- name: Property Capsule Plans Pricing
  plan_count: 0
  slug: property-capsule-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Property Capsule Rate Limits
  slug: property-capsule-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 13.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/property-capsule/property-capsule-2026-09-02T152153.png
security:
- kind: domain-security
  name: Property Capsule Domain Security
  slug: property-capsule-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: property-capsule
tags:
- Company
- Real Estate
- PropTech
- Commercial Real Estate
- Retail
- Marketing Automation
- Leasing
website: https://propertycapsule.com/
---
