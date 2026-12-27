---
access_model:
  confidence: high
  label: Application or Customer Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - docs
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The Fantasy Sports APIs provide URIs used to access fantasy sports data, supporting retrieval of Fantasy Football, Baseball, Basketball and Hockey data including game, league, team, player, roster and
  name: Yahoo Fantasy Sports API
  slug: yahoo
- description: RESTful campaign-management API for the Yahoo demand-side platform. Exposes the full trafficking hierarchy - seats, account groups, advertisers, campaigns, packages, lines, ads and creatives - plus au
  name: Yahoo DSP Traffic API
  slug: dsp-traffic-api
- description: Asynchronous large-scale reporting API for Yahoo DSP campaign data. A Reporting object - composed of reportOption, limitSpec, filterOption, having and spec sub-objects plus account IDs, date type, int
  name: Yahoo DSP Reporting API
  slug: dsp-reporting-api
- description: 'Server-to-server conversion-event API (CAPI) for campaign measurement, attribution and optimization, positioned as the successor to browser-side Dot Pixel tracking. Two specifications are published - '
  name: Yahoo Conversion API
  slug: conversion-api
- description: Partner-facing data-exchange API for uploading and managing audience taxonomies, user and audience membership, fees and measurement feeds, plus a Real-Time API (specification v2.0), a Partner Match da
  name: Yahoo Ad Tech DataX API
  slug: datax-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/yahoo/finops/yahoo-finops.yml
  title: ''
  type: FinOps
  url: finops/yahoo-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.yahoo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.yahoo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yahoo.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.yahoo.com/oauth2/guide/
- group: start
  title: ''
  type: SignUp
  url: https://developer.yahoo.com/apps/create/
- group: operate
  title: ''
  type: Support
  url: https://yahoo.uservoice.com/forums/182455-yahoo-developer-network
- group: company
  title: ''
  type: Blog
  url: https://developer.yahoo.com/blogs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.yahoo.com/us/en/yahoo/terms/product-atos/apiforydn/index.htm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.yahoo.com/us/en/yahoo/privacy/products/developer/index.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/yahoodsp/workspace/public
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yahoo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yahoo
- group: auth
  href: https://artifacts.apis.io/yahoo/security/yahoo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yahoo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yahoo/security/yahoo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yahoo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yahoo/security/yahoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yahoo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yahoo/well-known/yahoo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yahoo-security.txt
- group: agent
  href: https://artifacts.apis.io/yahoo/well-known/yahoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yahoo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/yahoo/llms/yahoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yahoo-llms.txt
- group: auth
  href: https://artifacts.apis.io/yahoo/authentication/yahoo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yahoo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yahoo/scopes/yahoo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yahoo-scopes.yml
- group: operate
  href: https://artifacts.apis.io/yahoo/rate-limits/yahoo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yahoo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yahoo/plans/yahoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yahoo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yahoo/errors/yahoo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/yahoo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/yahoo/lifecycle/yahoo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yahoo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/yahoo/lifecycle/yahoo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yahoo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/yahoo/changelog/yahoo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yahoo-changelog.yml
- group: design
  href: https://artifacts.apis.io/yahoo/conventions/yahoo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yahoo-conventions.yml
- group: design
  href: https://artifacts.apis.io/yahoo/conformance/yahoo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yahoo-conformance.yml
- group: build
  href: https://artifacts.apis.io/yahoo/packages/yahoo-packages.yml
  title: ''
  type: Packages
  url: packages/yahoo-packages.yml
- group: design
  href: https://artifacts.apis.io/yahoo/data-model/yahoo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yahoo-data-model.yml
- group: design
  href: https://artifacts.apis.io/yahoo/components/yahoo-components.yml
  title: ''
  type: Components
  url: components/yahoo-components.yml
- group: commercial
  href: https://artifacts.apis.io/yahoo/terms/yahoo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yahoo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yahoo/privacy/yahoo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yahoo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yahoo/eligibility/yahoo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yahoo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yahoo/ai-preferences/yahoo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yahoo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yahoo/data-license/yahoo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yahoo-data-license.yml
created: '2025-02-08'
description: Yahoo is a consumer internet and advertising-technology company operating Yahoo Mail, Yahoo Finance, Yahoo Sports and Yahoo Search alongside one of the largest independent demand-side platforms in programmatic advertising. Its public API surface splits cleanly in two. On the consumer side, the Yahoo Fantasy Sports API exposes fantasy football, baseball, basketball and hockey game, league, team, player, roster and transaction data over a composed URI tree at fantasysports.yahooapis.com, secured by a three-legged OAuth 2.0 flow against the Yahoo identity service, which itself publishes a full OpenID Connect discovery document. On the enterprise side, Yahoo Ad Tech ships the DSP Traffic API for programmatic campaign management, the DSP Reporting API for large-scale campaign measurement, the server-to-server Yahoo Conversion API, and the DataX API for audience and taxonomy exchange with data partners - all gated behind an existing DSP seat or a partner onboarding agreement and authenticated
  with a two-legged client-credentials JWT flow. Yahoo publishes no OpenAPI for any of these surfaces, distributing a public Postman collection and an llms.txt documentation index instead.
finops:
- has_sources: true
  method: derived
  name: Yahoo Finops
  primary_unit: ''
  service_category: ''
  slug: yahoo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yahoo.png
layout: provider
modified: '2026-08-28'
name: Yahoo
nav: Providers
network: true
overview: 'Yahoo is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including DSP Traffic API, and 4 more. Tagged areas include Advertising, Programmatic Advertising, DSP, Fantasy Sports, and Sports Data.


  Yahoo''s developer surface includes documentation, getting-started guide, signup flow, support, engineering blog, authentication, changelog, and 30 more developer resources.'
plans:
- name: Yahoo Plans Pricing
  plan_count: 0
  slug: yahoo-plans-pricing
press:
- date: ''
  title: Artificial intelligence
  url: https://finance.yahoo.com/topic/artificial-intelligence/
- date: ''
  title: AI News, Updates, Products and Reviews
  url: https://tech.yahoo.com/ai/
- date: ''
  title: Yahoo - The rapid growth of cloud computing and artificial ...
  url: https://www.facebook.com/yahoofinance/photos/the-rapid-growth-of-cloud-computing-and-artificial-intelligence-has-fueled-deman/1084123300249114/
- date: ''
  title: Introducing Yahoo Scout, a New AI Answer Engine
  url: https://www.yahooinc.com/press/introducing-yahoo-scout-a-new-ai-answer-engine
- date: ''
  title: How to Structure Press Releases for Maximum AI Visibility
  url: https://finance.yahoo.com/news/structure-press-releases-maximum-ai-091000311.html
random_paper: 24
rate_limits:
- limit_count: 17
  name: Yahoo Rate Limits
  slug: yahoo-rate-limits
scopes:
- name: Yahoo Scopes
  scope_count: 4
  slug: yahoo-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.47
  coverage:
    artifact_dirs: 32
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 78.6
    operational_transparency: 64.3
  previous_composite: 42.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yahoo/yahoo-2026-06-20T201726.png
security:
- kind: authentication
  name: Yahoo Authentication
  slug: yahoo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Yahoo Domain Security
  slug: yahoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yahoo Vulnerability Disclosure
  slug: yahoo-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: yahoo
tags:
- Advertising
- Programmatic Advertising
- DSP
- Fantasy Sports
- Sports Data
- Identity
- OpenID Connect
- OAuth
- Audience Data
- Media
- Reporting
- Conversion Tracking
- Authentication
website: https://www.yahoo.com/
---
