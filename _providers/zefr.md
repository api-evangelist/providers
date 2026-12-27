---
access_model:
  confidence: high
  label: Enterprise / contact sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://zefr.com/pricing
  - https://zefr.com/request-a-demo
  - https://suitability.zefr.com/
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
api_count: 0
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/zefr/plans/zefr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zefr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zefr/rate-limits/zefr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zefr-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/zefr/security/zefr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zefr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zefr/security/zefr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zefr-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/zefr/well-known/zefr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zefr-well-known.yml
- group: other
  href: https://artifacts.apis.io/zefr/well-known/zefr-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/zefr-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/zefr/authentication/zefr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zefr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zefr/scopes/zefr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zefr-scopes.yml
- group: design
  href: https://artifacts.apis.io/zefr/conformance/zefr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zefr-conformance.yml
- group: design
  href: https://artifacts.apis.io/zefr/lifecycle/zefr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zefr-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/zefr/packages/zefr-packages.yml
  title: ''
  type: Packages
  url: packages/zefr-packages.yml
- group: agent
  href: https://artifacts.apis.io/zefr/llms/zefr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zefr-llms.txt
- group: company
  title: ''
  type: Website
  url: https://zefr.com
- group: start
  title: ''
  type: Login
  url: https://suitability.zefr.com/
- group: operate
  title: ''
  type: Support
  url: https://zefr.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://zefr.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZEFR-INC
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zefr.com/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zefr.com/privacy-policy
- group: auth
  title: ''
  type: Trust
  url: https://trust.zefr.com/
- group: commercial
  href: https://artifacts.apis.io/zefr/terms/zefr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zefr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zefr/privacy/zefr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zefr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zefr/eligibility/zefr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zefr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zefr/ai-preferences/zefr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zefr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zefr/data-license/zefr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zefr-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Zefr runs live API infrastructure — api.zefr.com is a Google Apigee gateway that answers every anonymous request with a proprietary ApplicationNotFound fault — but publishes no developer portal, no API reference and no machine-readable contract; developer.zefr.com and docs.zefr.com do not resolve, the /support page renders the placeholder "Waiting on Content Entry...", and the only route to the platform is the "Request a Demo" form.
  evidence:
  - status: 404
    url: https://api.zefr.com/openapi.json
  - status: 0
    url: https://developer.zefr.com/
  - status: 0
    url: https://docs.zefr.com/
  - status: 200
    url: https://zefr.com/support
  - status: 404
    url: https://zefr.com/pricing
  - status: 200
    url: https://login.zefr.com/.well-known/openid-configuration
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: 'Zefr is an ad-tech content intelligence company that classifies social video, image, audio and text so advertisers can buy and measure media against brand safety and suitability standards. Its classification engine labels content across YouTube, Meta (Facebook and Instagram), TikTok, Snapchat, Google Ads and DV360 against the 4A''s and GARM frameworks, and its Brand Suitability Suite gives brands pre-bid controls and post-bid measurement from a single console. Zefr has no public developer program: production API infrastructure exists (api.zefr.com is a Google Apigee gateway, alongside api2.zefr.com and api-eu1.zefr.com) but no developer portal, API reference or machine-readable contract is published anywhere, and access runs through a demo request. The only machine-readable documents Zefr serves publicly are the OpenID Connect and OAuth 2.0 Authorization Server Metadata discovery documents on its Auth0 custom domain, login.zefr.com.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zefr.png
layout: provider
modified: '2026-08-12'
name: Zefr
nav: Providers
network: true
overview: 'Zefr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AdTech, Brand Safety, Brand Suitability, and Content Intelligence.


  Zefr''s developer surface includes authentication, support, engineering blog, and 22 more developer resources.'
plans:
- name: Zefr Plans Pricing
  plan_count: 0
  slug: zefr-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Zefr Rate Limits
  slug: zefr-rate-limits
scopes:
- name: Zefr Scopes
  scope_count: 14
  slug: zefr-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 23.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zefr/zefr-2026-09-02T171527.png
security:
- kind: authentication
  name: Zefr Authentication
  slug: zefr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zefr Domain Security
  slug: zefr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Zefr Trust Center
  slug: zefr-trust-center
  summary_line: read, published, note
slug: zefr
tags:
- Company
- AdTech
- Brand Safety
- Brand Suitability
- Content Intelligence
- Content Moderation
- Video
- Social Media
- Advertising
- Media Measurement
- Machine Learning
website: https://zefr.com
---
