---
access_model:
  confidence: high
  label: Paid with trial, gated credentials
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://apps.shopify.com/qeen-ai
  - https://qeen.ai/en
  - https://github.com/fodoole/qeen-mobile-sdk-ios
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Qeen's first-party mobile analytics and commerce-event SDK, shipped as a binary XCFramework for iOS (Swift Package Manager) and an AAR for Android (self-hosted Maven). It exposes a typed commerce even
  name: Qeen Mobile Analytics SDK
  slug: qeen-mobile-analytics-sdk
- description: The browser-side data plane the published qeen.js SDK and loader snippet call. The loader hashes the page URL and a persisted device id and requests a per-page content-replacement script; the SDK then
  name: Qeen Web Content and Analytics API
  slug: qeen-web-content-and-analytics-api
- description: 'The backend the Qeen customer web application (app.qeen.ai, a Nuxt single-page app) calls — a path-versioned Django REST Framework service covering websites, content, organizations and subscriptions, '
  name: Qeen Customer Platform API
  slug: qeen-customer-platform-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://qeen.ai
- group: company
  title: ''
  type: Blog
  url: https://blog.qeen.ai
- group: start
  title: ''
  type: Login
  url: https://app.qeen.ai/en
- group: start
  title: ''
  type: SignUp
  url: https://app.qeen.ai/en/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qeen.ai/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qeen.ai/en/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fodoole
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/fodoole/qeen-mobile-sdk-ios#usage
- group: operate
  title: ''
  type: Support
  url: mailto:info@qeen.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://apps.shopify.com/qeen-ai
- group: build
  href: https://artifacts.apis.io/qeenai/packages/qeenai-packages.yml
  title: ''
  type: Packages
  url: packages/qeenai-packages.yml
- group: build
  href: https://artifacts.apis.io/qeenai/packages/qeenai-packages.yml
  title: ''
  type: SDKs
  url: packages/qeenai-packages.yml
- group: design
  href: https://artifacts.apis.io/qeenai/components/qeenai-components.yml
  title: ''
  type: Components
  url: components/qeenai-components.yml
- group: auth
  href: https://artifacts.apis.io/qeenai/authentication/qeenai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qeenai-authentication.yml
- group: design
  href: https://artifacts.apis.io/qeenai/conventions/qeenai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qeenai-conventions.yml
- group: design
  href: https://artifacts.apis.io/qeenai/data-model/qeenai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qeenai-data-model.yml
- group: design
  href: https://artifacts.apis.io/qeenai/errors/qeenai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/qeenai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/qeenai/lifecycle/qeenai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qeenai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/qeenai/changelog/qeenai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qeenai-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/qeenai/plans/qeenai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qeenai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qeenai/rate-limits/qeenai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qeenai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/qeenai/conformance/qeenai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qeenai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qeenai/llms/qeenai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qeenai-llms.txt
- group: auth
  href: https://artifacts.apis.io/qeenai/security/qeenai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qeenai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qeenai/terms/qeenai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qeenai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qeenai/privacy/qeenai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qeenai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/qeenai/ai-preferences/qeenai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qeenai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qeenai/data-license/qeenai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qeenai-data-license.yml
created: '2026-07-17'
description: 'Qeen (qeen.ai) is a Dubai-based AI company serving e-commerce brands across the GCC and wider MENA region. Founded in 2023 by former Google and DeepMind researchers and backed by a $10M seed led by Prosus Ventures ($12M total), it sells two things: a self-serve content-optimization product that generates, localizes and A/B-tests Arabic and English product titles, descriptions and meta descriptions, and a commission-based growth marketing engagement priced at 5% of generated revenue with no retainer. Qeen publishes no OpenAPI, no developer portal and no public API reference. Its machine-readable surface is three first-party client SDKs — a binary Swift package for iOS and an Android AAR, both at 1.5.0 and shipping roughly weekly, plus a browser SDK and embedded search widget served from its own CDN. Ingestion credentials (an API key and a customer-provisioned host) are issued privately by email rather than through self-service, and the customer platform API at users.qeen.ai
  is a session-gated Django REST Framework backend for the web application rather than a developer API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qeenai.png
layout: provider
modified: '2026-08-12'
name: Qeen.AI
nav: Providers
network: true
overview: 'Qeen.AI is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, E-Commerce, and Advertising.


  Qeen.AI''s developer surface includes engineering blog, signup flow, documentation, support, pricing, authentication, changelog, and 21 more developer resources.'
plans:
- name: Qeen.AI Plans Pricing
  plan_count: 4
  slug: qeenai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Qeen.AI Rate Limits
  slug: qeenai-rate-limits
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 29.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qeenai/qeenai-2026-09-02T152427.png
security:
- kind: authentication
  name: Qeen.AI Authentication
  slug: qeenai-authentication
  summary_line: apiKey/cookie · 3 schemes
- kind: domain-security
  name: Qeen.AI Domain Security
  slug: qeenai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qeenai
tags:
- Company
- Artificial Intelligence
- Marketing
- E-Commerce
- Advertising
- MENA
- Analytics
- Personalization
- Mobile SDK
- Content Optimization
- Search
- Attribution
website: https://qeen.ai
---
