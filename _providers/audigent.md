---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 4
apis:
- description: Public, anonymous identity-resolution endpoint that returns Audigent's cookieless Hadron ID (plus hadronIdv2 and the legacy haloId) for the calling browser. Called by the Prebid.js hadronIdSystem user
  name: Hadron ID API
  slug: hadron-id-api
- description: Segment and real-time-data endpoint returning an OpenRTB ortb2 fragment used to enrich a Prebid auction with Audigent audience segments and contextual signals. Backed by the hadronRtdProvider Prebid.j
  name: Hadron Real-Time Data (RTD) API
  slug: hadron-real-time-data-rtd-api
- description: Analytics collection endpoint for the hadronAnalyticsAdapter Prebid.js analytics adapter. Receives auction lifecycle events (auctionInit, auctionEnd, bidWon and related) keyed to an Audigent partnerId
  name: Hadron Analytics API
  slug: hadron-analytics-api
- description: Authenticated platform API behind the Audigent admin console. The host is live (gunicorn/Django) but every anonymous request 302s to the admin.audigent.com login, and no public reference, OpenAPI or d
  name: Audigent Platform API
  slug: audigent-platform-api
artifact_total: 8
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/prebid/Prebid.js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/prebid/Prebid.js/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/prebid/Prebid.js/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/prebid/Prebid.js/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://audigent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prebid.org/dev-docs/modules/hadronRtdProvider.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prebid.org/dev-docs/modules/userid-submodules/hadron.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prebid.org/dev-docs/modules/userid-submodules/hadron.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AuDigent
- group: company
  title: ''
  type: Blog
  url: https://audigent.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://audigent.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://admin.audigent.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audigent.com/privacypolicy/
- group: commercial
  title: ''
  type: PlatformPrivacyPolicy
  url: https://audigent.com/platform-privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://audigent.com/cookie-policy/
- group: commercial
  title: ''
  type: PrivacyCenter
  url: https://audigent.com/privacy-center/
- group: auth
  href: https://artifacts.apis.io/audigent/authentication/audigent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audigent-authentication.yml
- group: design
  href: https://artifacts.apis.io/audigent/conventions/audigent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/audigent-conventions.yml
- group: design
  href: https://artifacts.apis.io/audigent/lifecycle/audigent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/audigent-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/audigent/lifecycle/audigent-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/audigent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/audigent/conformance/audigent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audigent-conformance.yml
- group: auth
  href: https://artifacts.apis.io/audigent/conformance/audigent-conformance.yml
  title: ''
  type: Compliance
  url: conformance/audigent-conformance.yml
- group: design
  href: https://artifacts.apis.io/audigent/components/audigent-components.yml
  title: ''
  type: Components
  url: components/audigent-components.yml
- group: auth
  href: https://artifacts.apis.io/audigent/security/audigent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audigent-domain-security.yml
- group: build
  href: https://artifacts.apis.io/audigent/packages/audigent-packages.yml
  title: ''
  type: Packages
  url: packages/audigent-packages.yml
- group: commercial
  href: https://artifacts.apis.io/audigent/plans/audigent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audigent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/audigent/rate-limits/audigent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/audigent-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/audigent/llms/audigent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audigent-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/audigent_stock/
- group: other
  href: https://artifacts.apis.io/audigent/privacy/audigent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audigent-privacy-policy.yml
created: '2026-08-06'
description: 'Audigent is a data activation, curation and identity platform for digital advertising, acquired by Experian in December 2024 and now operated as part of Experian Marketing Services. Its products include the Hadron ID cookieless identifier, the SmartPMP, ContextualPMP and CognitivePMP private-marketplace suites, a first-party data platform for publishers and advertisers, and the 1st Unit rich-media format. Audigent''s public technical surface is not a documented REST developer program: it is a set of live ad-tech identity, segment and analytics endpoints on the ad.gt and hadronid.net domains, reached through first-party open-source Prebid.js modules (hadronIdSystem, hadronRtdProvider, hadronAnalyticsAdapter) that Audigent authors and maintains upstream in the Prebid.js project. Audigent is IAB Europe TCF Global Vendor List vendor 561 and publishes a machine-readable device-storage disclosure.'
image: https://avatars.githubusercontent.com/u/16336664?v=4
layout: provider
modified: '2026-08-12'
name: Audigent
nav: Providers
network: true
overview: 'Audigent is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Data, and Identity.


  Audigent''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 24 more developer resources.'
plans:
- name: Audigent Plans Pricing
  plan_count: 0
  slug: audigent-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Audigent Rate Limits
  slug: audigent-rate-limits
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: base
      contribution: 5.54
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 46.5
    discoverability: 71.4
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 85.0
  previous_composite: 35.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audigent/audigent-2026-08-07T161917.png
security:
- kind: authentication
  name: Audigent Authentication
  slug: audigent-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Audigent Domain Security
  slug: audigent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: audigent
tags:
- Company
- Advertising
- AdTech
- Data
- Identity
- Programmatic
- Audiences
- Marketing
- Privacy
- Prebid
- Header Bidding
- Data Curation
website: https://audigent.com/
---
