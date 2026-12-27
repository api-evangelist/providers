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
api_count: 1
apis:
- description: 'GraphQL API behind the Shogun Frontend headless commerce product, used to query storefront content, pages, and integration data. Note: Shogun has announced the retirement of the Shogun Frontend produc'
  name: Shogun Frontend API
  slug: shogun-frontend-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://getshogun.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.getshogun.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getshogun.com/
- group: operate
  title: ''
  type: Support
  url: https://help.getshogun.com/en/
- group: company
  title: ''
  type: Blog
  url: https://getshogun.com/learn/
- group: commercial
  title: ''
  type: Pricing
  url: https://getshogun.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.getshogun.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getshogun.com/policy/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getshogun.com/policy/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getshogun
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getshogun.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://getshogun.com/learn/
- group: build
  href: https://artifacts.apis.io/shogun/packages/shogun-packages.yml
  title: ''
  type: Packages
  url: packages/shogun-packages.yml
- group: build
  href: https://artifacts.apis.io/shogun/packages/shogun-packages.yml
  title: ''
  type: SDKs
  url: packages/shogun-packages.yml
- group: design
  href: https://artifacts.apis.io/shogun/lifecycle/shogun-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shogun-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/shogun/security/shogun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shogun-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shogun/terms/shogun-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shogun-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shogun/privacy/shogun-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shogun-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shogun/eligibility/shogun-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shogun-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shogun/data-license/shogun-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shogun-data-license.yml
created: '2026-07-17'
description: Shogun is an ecommerce experience platform that helps Shopify and BigCommerce merchants build and optimize high-converting storefronts without code. Its flagship product, the Shogun Page Builder, is a drag-and-drop editor for landing pages, product pages, blog posts, and reusable store sections, backed by A/B Testing, Smart Pages personalization, and an AI Section Builder. Shogun also operated Shogun Frontend, a headless commerce framework with a Frontend GraphQL API and a family of @frontend-sdk integration libraries, which the company has announced it is retiring to concentrate on Page Builder. Shogun is used by tens of thousands of scaling brands and is backed by Accel, Initialized Capital, and Insight Partners.
image: https://cdn.prod.website-files.com/65f36a007b9322599125cdb7/6621737cc90f7de0564a48b0_Shogun-Fav-Icon%20(4).png
layout: provider
modified: '2026-07-21'
name: Shogun
nav: Providers
network: true
overview: 'Shogun is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Page Builder, Headless Commerce, and Shopify.


  Shogun''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 21.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 20.9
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
screenshot: https://apis.io/screenshots/shogun/shogun-2026-09-02T155246.png
security:
- kind: domain-security
  name: Shogun Domain Security
  slug: shogun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shogun
tags:
- Company
- E-Commerce
- Page Builder
- Headless Commerce
- Shopify
- BigCommerce
- Conversion Optimization
- No-Code
website: https://getshogun.com/
---
