---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: company
  title: ''
  type: Website
  url: https://www.catchandrelease.com/
- group: company
  title: ''
  type: About
  url: https://www.catchandrelease.com/m/about-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.catchandrelease.com/m/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.catchandrelease.com/m/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.catchandrelease.com/m/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.catchandrelease.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.catchandrelease.com/m/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.catchandrelease.com/m/privacy-policy
- group: agent
  href: https://artifacts.apis.io/catch-and-release/well-known/catch-and-release-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/catch-and-release-well-known.yml
- group: auth
  href: https://artifacts.apis.io/catch-and-release/security/catch-and-release-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catch-and-release-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CatchRelease
- group: operate
  title: ''
  type: StatusPage
  url: https://status.catchandrelease.com/
- group: design
  href: https://artifacts.apis.io/catch-and-release/lifecycle/catch-and-release-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/catch-and-release-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/catch-and-release/packages/catch-and-release-packages.yml
  title: ''
  type: Packages
  url: packages/catch-and-release-packages.yml
- group: commercial
  href: https://artifacts.apis.io/catch-and-release/plans/catch-and-release-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catch-and-release-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/catch-and-release/rate-limits/catch-and-release-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/catch-and-release-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/catch-and-release/llms/catch-and-release-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catch-and-release-llms.txt
- group: commercial
  href: https://artifacts.apis.io/catch-and-release/terms/catch-and-release-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/catch-and-release-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/catch-and-release/privacy/catch-and-release-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/catch-and-release-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/catch-and-release/eligibility/catch-and-release-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/catch-and-release-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/catch-and-release/ai-preferences/catch-and-release-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/catch-and-release-ai-preferences.yml
coverage:
  checked: '2026-08-12'
  detail: Catch&Release ships only an end-user web application — its 415-URL sitemap contains zero developer or API pages, its own GitHub organization (github.com/CatchRelease, 35 public repos) contains no OpenAPI or Swagger file, and every path on the product host app.catchandrelease.com returns HTTP 302 to a FusionAuth login, while the terms of use prohibit automated access outright.
  evidence:
  - status: 200
    url: https://www.catchandrelease.com/sitemap.xml
  - status: 200
    url: https://www.catchandrelease.com/openapi.json
  - status: 302
    url: https://app.catchandrelease.com/openapi.json
  - status: 404
    url: https://www.catchandrelease.com/m/api
  - status: 200
    url: https://auth.catchandrelease.com/.well-known/openid-configuration
  - status: 200
    url: https://status.catchandrelease.com/api/v2/summary.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Catch&Release is a UGC creator platform and content-licensing marketplace that helps brands and agencies discover, license, and clear rights for "found content" — real videos, photos, and footage created by everyday people and creators — for use in advertising and marketing campaigns. Its workspace lets marketing teams search and curate licensable moments, send content calls to its creator community, negotiate offers, and handle the legal clearance and rights packages, while creators earn passive income by licensing clips from their camera rolls. The platform pairs a brand/agency workspace (collections, storyboards, teams) with a creator community, using an access-first, pay-for-what-you-use model. Added to the API Evangelist network from an Accel portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/catch-and-release.png
layout: provider
modified: '2026-08-12'
name: Catch&Release
nav: Providers
network: true
overview: 'Catch&Release is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Saas, Content Licensing, User Generated Content, and Creator Economy.


  Catch&Release''s developer surface includes pricing, engineering blog, support, signup flow, and 17 more developer resources.'
plans:
- name: Catch&Release Plans Pricing
  plan_count: 4
  slug: catch-and-release-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Catch&Release Rate Limits
  slug: catch-and-release-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 24.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 23.5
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
screenshot: https://apis.io/screenshots/catch-and-release/catch-and-release-2026-10-11T184201.png
security:
- kind: domain-security
  name: Catch&Release Domain Security
  slug: catch-and-release-domain-security
  summary_line: TLSv1.3 · HSTS
slug: catch-and-release
tags:
- Company
- Cloud Saas
- Content Licensing
- User Generated Content
- Creator Economy
- Video
- Advertising
- Marketing
- Media
website: https://www.catchandrelease.com/
---
