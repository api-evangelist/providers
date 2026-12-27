---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 8.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST/HTTP screenshot and rendering API. GET /v1/take (alias /v1/render) captures screenshots and PDFs; /v1/record for scroll/video recording; /v1/usage for plan and credit metering. API-key authentica
  name: Snap API
  slug: snap-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/snap-api-website-screenshots-in-one-call/plans/snap-api-website-screenshots-in-one-call-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snap-api-website-screenshots-in-one-call-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/snap-api-website-screenshots-in-one-call/rate-limits/snap-api-website-screenshots-in-one-call-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/snap-api-website-screenshots-in-one-call-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://snap.flyhold.in/
- group: docs
  title: ''
  type: Documentation
  url: https://snap.flyhold.in/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://snap.flyhold.in/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://snap.flyhold.in/guides-n8n.html
- group: commercial
  title: ''
  type: Pricing
  url: https://snap.flyhold.in/pricing.md
- group: start
  title: ''
  type: SignUp
  url: https://snap.flyhold.in/register.html
- group: start
  title: ''
  type: Login
  url: https://snap.flyhold.in/login.html
- group: operate
  title: ''
  type: Support
  url: https://snap.flyhold.in/support.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snap.flyhold.in/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snap.flyhold.in/privacy.html
- group: agent
  title: ''
  type: LLMsTxt
  url: https://snap.flyhold.in/llms.txt
- group: auth
  href: https://artifacts.apis.io/snap-api-website-screenshots-in-one-call/security/snap-api-website-screenshots-in-one-call-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snap-api-website-screenshots-in-one-call-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/snap-api-website-screenshots-in-one-call/terms/snap-api-website-screenshots-in-one-call-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/snap-api-website-screenshots-in-one-call-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/snap-api-website-screenshots-in-one-call/privacy/snap-api-website-screenshots-in-one-call-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/snap-api-website-screenshots-in-one-call-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/snap-api-website-screenshots-in-one-call/eligibility/snap-api-website-screenshots-in-one-call-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/snap-api-website-screenshots-in-one-call-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/snap-api-website-screenshots-in-one-call/data-license/snap-api-website-screenshots-in-one-call-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/snap-api-website-screenshots-in-one-call-data-license.yml
created: '2026-09-17'
description: Single-endpoint website-screenshot and rendering service that captures any public URL with a Chromium engine, returning PNG/JPEG/WebP images, PDFs, or scroll/video recordings via one GET request. Designed for developers, n8n workflows, and automated pipelines. API-key authenticated (query param, X-API-Key header, or Authorization Bearer) with a perpetual free tier of 200 screenshots/month and paid Starter/Growth plans, a <=1h render cache, and credit metering exposed at /v1/usage.
image: https://snap.flyhold.in/brand/logo-icon.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 3 tools listed. A candidate, not confirmed as published by the provider.
  name: Snap API MCP Server
  slug: snap-api
modified: '2026-09-17'
name: Snap API
nav: Providers
network: true
overview: 'Snap API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Screenshots, Developer Tools, Web Capture, n8n, and Web Scraping.


  Snap API''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, and 12 more developer resources.'
plans:
- name: Snap API Plans Pricing
  plan_count: 3
  slug: snap-api-website-screenshots-in-one-call-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Snap API Rate Limits
  slug: snap-api-website-screenshots-in-one-call-rate-limits
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.0
    catalog_earned_first_party: 12.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 29.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/snap-api-website-screenshots-in-one-call/snap-api-website-screenshots-in-one-call-2026-10-11T130015.png
security:
- kind: authentication
  name: Snap API Authentication
  slug: snap-api-website-screenshots-in-one-call-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Snap API Domain Security
  slug: snap-api-website-screenshots-in-one-call-domain-security
  summary_line: TLSv1.3 · HSTS
slug: snap-api-website-screenshots-in-one-call
tags:
- Screenshots
- Developer Tools
- Web Capture
- n8n
- Web Scraping
- PDF Generation
- Automation
- Rendering
website: https://snap.flyhold.in/
---
