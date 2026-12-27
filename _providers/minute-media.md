---
access_model:
  confidence: medium
  label: Partner
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.stnvideo.com/resources/our-wordpress-ovp-plugin/
  - '{''url'': ''https://www.minutemedia.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.minutegroup.com/ — a different registrable domain (minutemedia.com -> minutegroup.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The public oEmbed 1.0 provider endpoint for STN Video (formerly SendtoNews), Minute Media's online video platform. A GET with a URL-encoded `url` naming an embed.sendtonews.com resource that carries a
  name: STN Video oEmbed API
  slug: stn-video-oembed-api
- description: The credential-gated publisher API behind the STN Online Video Platform. Every operation is a POST to https://api.sendtonews.com/api/v1/ carrying a `cid` (Company ID) and `authcode` (Authentication Co
  name: STN Video Publisher API
  slug: stn-video-publisher-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/minute-media/security/minute-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minute-media-domain-security.yml
- group: build
  href: https://artifacts.apis.io/minute-media/packages/minute-media-packages.yml
  title: ''
  type: Packages
  url: packages/minute-media-packages.yml
- group: auth
  href: https://artifacts.apis.io/minute-media/authentication/minute-media-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minute-media-authentication.yml
- group: design
  href: https://artifacts.apis.io/minute-media/errors/minute-media-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/minute-media-error-codes.yml
- group: design
  href: https://artifacts.apis.io/minute-media/conventions/minute-media-conventions.yml
  title: ''
  type: Conventions
  url: conventions/minute-media-conventions.yml
- group: design
  href: https://artifacts.apis.io/minute-media/lifecycle/minute-media-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/minute-media-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/minute-media/conformance/minute-media-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minute-media-conformance.yml
- group: design
  href: https://artifacts.apis.io/minute-media/components/minute-media-components.yml
  title: ''
  type: Components
  url: components/minute-media-components.yml
- group: operate
  href: https://artifacts.apis.io/minute-media/rate-limits/minute-media-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/minute-media-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/minute-media/plans/minute-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minute-media-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/minute-media/llms/minute-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minute-media-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.minutemedia.com
- group: other
  title: ''
  type: Company
  url: https://www.minutemedia.com/company/about-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.stnvideo.com/resources/our-wordpress-ovp-plugin/
- group: operate
  title: ''
  type: Support
  url: https://www.minutemedia.com/company/contact
- group: company
  title: ''
  type: Blog
  url: https://www.stnvideo.com/category/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/minutemedia
- group: start
  title: ''
  type: SignUp
  url: https://pub.stnvideo.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.minutemedia.com/policies/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minutemedia.com/policies/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.minutemedia.com/policies/cookie-policy
- group: other
  title: ''
  type: TakedownPolicy
  url: https://www.minutemedia.com/policies/takedown-policy
- group: company
  title: ''
  type: Careers
  url: https://www.minutemedia.com/company/careers
- group: commercial
  href: https://artifacts.apis.io/minute-media/terms/minute-media-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minute-media-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minute-media/privacy/minute-media-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minute-media-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minute-media/eligibility/minute-media-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minute-media-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/minute-media/ai-preferences/minute-media-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/minute-media-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/minute-media/data-license/minute-media-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/minute-media-data-license.yml
created: '2026-07-17'
description: 'Minute Media is a global technology, media, and advertising company that builds and operates digital sports and entertainment content brands while licensing publishing and monetization technology to third parties. Its owned-and-operated properties include Sports Illustrated, The Players'' Tribune, 90min, Mental Floss, FanSided, The Big Lead, and DBLTAP, reaching a reported 200+ million monthly users. On the technology side it offers the STN Online Video Platform (OVP) for video publishing and monetization, a Minute Media SSP for programmatic advertising, and ad-management solutions for publishers. Minute Media was surfaced as a portfolio company of Battery Ventures and added to the API Evangelist network for enrichment. The company publishes no developer portal, no API reference and no machine-readable API definition, but two real API surfaces are live and were verified by probe: a public oEmbed 1.0 endpoint at embed.sendtonews.com that any publisher can call unauthenticated,
  and a credential-gated STN Video Publisher API at api.sendtonews.com/api/v1 whose only public client is Minute Media''s own WordPress plugin. Both hosts still carry the pre-acquisition SendtoNews brand two renames later.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/minute-media.png
layout: provider
modified: '2026-08-12'
name: Minute Media
nav: Providers
network: true
overview: 'Minute Media is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Sports, Advertising, and Video.


  Minute Media''s developer surface includes authentication, documentation, support, engineering blog, signup flow, and 23 more developer resources.'
plans:
- name: Minute Media Plans Pricing
  plan_count: 0
  slug: minute-media-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Minute Media Rate Limits
  slug: minute-media-rate-limits
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 20.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 20.8
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/minute-media/minute-media-2026-08-07T183655.png
security:
- kind: authentication
  name: Minute Media Authentication
  slug: minute-media-authentication
  summary_line: none/custom-credential-pair · 2 schemes
- kind: domain-security
  name: Minute Media Domain Security
  slug: minute-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: minute-media
tags:
- Company
- Media
- Sports
- Advertising
- Video
- Publishing
- AdTech
- Content
- oEmbed
- Online Video Platform
website: https://www.minutemedia.com
---
