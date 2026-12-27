---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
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
- group: other
  title: Hootsuite
  type: ParentCompany
  url: https://apis.io/providers/hootsuite/
- group: company
  title: ''
  type: Website
  url: https://adespresso.com
- group: commercial
  title: ''
  type: Pricing
  url: https://adespresso.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://adespresso.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.adespresso.com/s/
- group: start
  title: ''
  type: SignUp
  url: https://adespresso.com/join/
- group: start
  title: ''
  type: Login
  url: https://app.adespresso.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adespresso.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adespresso.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adespresso
- group: auth
  href: https://artifacts.apis.io/adespresso/security/adespresso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adespresso-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/adespresso/plans/adespresso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adespresso-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adespresso/rate-limits/adespresso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adespresso-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/adespresso/packages/adespresso-packages.yml
  title: ''
  type: Packages
  url: packages/adespresso-packages.yml
- group: agent
  href: https://artifacts.apis.io/adespresso/well-known/adespresso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adespresso-well-known.yml
- group: agent
  href: https://artifacts.apis.io/adespresso/llms/adespresso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adespresso-llms.txt
- group: commercial
  href: https://artifacts.apis.io/adespresso/terms/adespresso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adespresso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adespresso/privacy/adespresso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adespresso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adespresso/eligibility/adespresso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adespresso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adespresso/ai-preferences/adespresso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adespresso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adespresso/data-license/adespresso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adespresso-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: AdEspresso's pricing page sells "API access" as an Enterprise-tier ($259/month) entitlement, but no reference, base URL or specification for it exists on any public host — the Help Centre that would carry it, support.adespresso.com, runs on Salesforce Experience Cloud and returns 401 to an anonymous visitor.
  evidence:
  - status: 200
    url: https://adespresso.com/pricing/
  - status: 401
    url: https://support.adespresso.com/hc/en-us
  - status: 404
    url: https://app.adespresso.com/api/v1
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: AdEspresso by Hootsuite is a self-service digital advertising optimization platform for creating, managing, analyzing, and collaborating on Facebook and Instagram (and Google) ad campaigns from a single dashboard. Its tagline is "Digital Advertising Made Easy, Fast & Effective." The product lets marketers, agencies, and e-commerce teams launch split-test campaigns at scale, generate performance analytics in web/PDF/email/Excel formats, run team and client approval workflows, and learn through AdEspresso University guides, webinars, and eBooks. Originally a standalone Facebook Marketing Partner, AdEspresso was acquired by Hootsuite in 2017. It is surfaced here as a portfolio company of 500 Global. AdEspresso publishes no developer portal, API reference, OpenAPI or AsyncAPI definition, GraphQL endpoint, Postman collection, MCP server or SDK on any public host; it builds on Facebook's Marketing API rather than exposing one of its own. Its only public statement about an API is a
  single line item on the pricing page, where "API access" is listed as an Enterprise-tier ($259/month and up) entitlement with no contract, base URL or documentation attached.
image: https://adespresso.com/wp-content/uploads/2018/09/final-graphics-fb-share-img.png
layout: provider
modified: '2026-08-12'
name: AdEspresso
nav: Providers
network: true
overview: 'AdEspresso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Facebook Ads, Instagram Ads, and Social Media Marketing.


  AdEspresso''s developer surface includes pricing, engineering blog, support, signup flow, and 17 more developer resources.'
plans:
- name: AdEspresso Plans Pricing
  plan_count: 3
  slug: adespresso-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AdEspresso Rate Limits
  slug: adespresso-rate-limits
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 22.2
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
screenshot: https://apis.io/screenshots/adespresso/adespresso-2026-07-25T181626.png
security:
- kind: domain-security
  name: AdEspresso Domain Security
  slug: adespresso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adespresso
tags:
- Company
- Advertising
- Facebook Ads
- Instagram Ads
- Social Media Marketing
- Ad Optimization
- Software-as-a-Service
- Marketing
website: https://adespresso.com
---
