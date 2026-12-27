---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The first-party HTTP API behind the Vidjet embed and the Vidjet platform plugins, served from https://app-api.vidjet.io (Express). Vidjet publishes no developer documentation, reference, or machine-re
  name: Vidjet App API
  slug: app-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.vidjet.io
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.vidjet.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.vidjet.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vidjet.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.vidjet.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.vidjet.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vidjet.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vidjet.io/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.vidjet.io/en/articles/11392786-onboarding-the-3-steps-you-need-to-do
- group: operate
  title: ''
  type: Support
  url: https://help.vidjet.io/
- group: start
  title: ''
  type: Login
  url: https://app.vidjet.io/login
- group: agent
  href: https://artifacts.apis.io/vidjet/llms/vidjet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidjet-llms.txt
- group: auth
  href: https://artifacts.apis.io/vidjet/security/vidjet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidjet-domain-security.yml
- group: build
  href: https://artifacts.apis.io/vidjet/packages/vidjet-packages.yml
  title: ''
  type: Packages
  url: packages/vidjet-packages.yml
- group: design
  href: https://artifacts.apis.io/vidjet/components/vidjet-components.yml
  title: ''
  type: Components
  url: components/vidjet-components.yml
- group: commercial
  href: https://artifacts.apis.io/vidjet/plans/vidjet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidjet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vidjet/rate-limits/vidjet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vidjet-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vidjet/lifecycle/vidjet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vidjet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vidjet/conformance/vidjet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidjet-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/vidjet/terms/vidjet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vidjet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vidjet/privacy/vidjet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vidjet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vidjet/eligibility/vidjet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vidjet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vidjet/ai-preferences/vidjet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vidjet-ai-preferences.yml
created: '2026-07-17'
description: Vidjet is a shoppable video platform for e-commerce that lets merchants embed on-site video without impacting page speed. Merchants build video feeds, tag products inside videos, and display formats such as Stories, Carousel, Bubble, Embed, Popup, and a Sticky Play Button across thousands of product pages. It is a no-code product installed via a JavaScript embed, Google Tag Manager, or platform plugins for Shopify, WooCommerce/WordPress, Magento, Wix, Webflow, PrestaShop, and Salesforce Commerce Cloud, with analytics, multilingual support, and email collection integrations to Klaviyo and Google Sheets. The company behind it is VIDJET TECHNOLOGIES, S.L. of Barcelona, Spain, a Seedcamp portfolio company. Vidjet runs no developer program and publishes no API reference, OpenAPI, SDK, OAuth surface, or webhook catalog. It does operate a first-party HTTP API at app-api.vidjet.io, whose base URL and several endpoints are published by Vidjet itself in the GPL-licensed WordPress plugin
  source and in the public embed script — a real but undocumented API surface, not a product an integrator can build against from published documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vidjet.png
layout: provider
modified: '2026-08-13'
name: Vidjet
nav: Providers
network: true
overview: 'Vidjet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Video, Shoppable Video, and Shopify.


  Vidjet''s developer surface includes documentation, pricing, engineering blog, signup flow, getting-started guide, support, and 17 more developer resources.'
plans:
- name: Vidjet Plans Pricing
  plan_count: 4
  slug: vidjet-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Vidjet Rate Limits
  slug: vidjet-rate-limits
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 31.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vidjet/vidjet-2026-09-02T165853.png
security:
- kind: authentication
  name: Vidjet Authentication
  slug: vidjet-authentication
  summary_line: none/apiKey · 4 schemes
- kind: domain-security
  name: Vidjet Domain Security
  slug: vidjet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vidjet
tags:
- Company
- E-Commerce
- Video
- Shoppable Video
- Shopify
- Conversion
- Marketing
- No-Code
- Widgets
- Embed
website: https://www.vidjet.io
---
