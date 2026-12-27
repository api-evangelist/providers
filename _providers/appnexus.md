---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.appnexus.com'', ''status'': 301, ''note'': ''declared website redirects to https://about.ads.microsoft.com/en — a different registrable domain (appnexus.com -> microsoft.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 9.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful JSON API for the AppNexus/Xandr programmatic advertising platform - manage advertisers, campaigns, line items, creatives, placements, inventory, deals, and pull reporting. Token authentication
  name: Digital Platform API
  slug: digital-platform-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://about.ads.microsoft.com/en/resources/discover/insights
- group: company
  title: ''
  type: Website
  url: https://www.appnexus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.microsoft.com/xandr/digital-platform-api/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/xandr/digital-platform-api/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/xandr/digital-platform-api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/xandr/digital-platform-api/api-onboarding-process
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appnexus
- group: auth
  href: https://artifacts.apis.io/appnexus/authentication/appnexus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appnexus-authentication.yml
- group: design
  href: https://artifacts.apis.io/appnexus/conventions/appnexus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appnexus-conventions.yml
- group: design
  href: https://artifacts.apis.io/appnexus/errors/appnexus-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/appnexus-error-codes.yml
- group: design
  href: https://artifacts.apis.io/appnexus/lifecycle/appnexus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appnexus-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/xandr/digital-platform-api/breaking-changes
- group: operate
  title: Xandr Status
  type: StatusPage
  url: https://status.xandr.com
- group: operate
  title: Microsoft Monetize release notes
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/xandr/monetize/release-notes
- group: operate
  href: https://artifacts.apis.io/appnexus/changelog/appnexus-changelog.yml
  title: Changelog surfaces (artifact)
  type: ChangeLog
  url: changelog/appnexus-changelog.yml
- group: operate
  title: Xandr Customer Support Portal
  type: Support
  url: https://help.xandr.com
- group: start
  title: Microsoft Monetize console
  type: Login
  url: https://monetize.xandr.com/login
- group: build
  href: https://artifacts.apis.io/appnexus/packages/appnexus-packages.yml
  title: ''
  type: Packages
  url: packages/appnexus-packages.yml
- group: build
  href: https://artifacts.apis.io/appnexus/packages/appnexus-packages.yml
  title: anx-api (Digital Platform API JavaScript client)
  type: SDKs
  url: packages/appnexus-packages.yml
- group: build
  href: https://artifacts.apis.io/appnexus/packages/appnexus-packages.yml
  title: AppNexus Android Mobile SDK
  type: SDKs
  url: packages/appnexus-packages.yml
- group: build
  href: https://artifacts.apis.io/appnexus/packages/appnexus-packages.yml
  title: AppNexus iOS Mobile SDK
  type: SDKs
  url: packages/appnexus-packages.yml
- group: design
  href: https://artifacts.apis.io/appnexus/components/appnexus-components.yml
  title: ''
  type: Components
  url: components/appnexus-components.yml
- group: operate
  href: https://artifacts.apis.io/appnexus/rate-limits/appnexus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appnexus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appnexus/plans/appnexus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appnexus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/appnexus/data-model/appnexus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appnexus-data-model.yml
- group: design
  href: https://artifacts.apis.io/appnexus/conformance/appnexus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appnexus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/appnexus/conformance/appnexus-conformance.yml
  title: Industry standards bodies Xandr states membership in (IAB Tech Lab, NAI, TAG, Prebid.org, W3C)
  type: Compliance
  url: conformance/appnexus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/appnexus/security/appnexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appnexus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appnexus/security/appnexus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appnexus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/appnexus/security/appnexus-vulnerability-disclosure.yml
  title: Microsoft Security Response Center (parent-company disclosure channel for Xandr)
  type: Security
  url: security/appnexus-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/appnexus/llms/appnexus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appnexus-llms.txt
- group: operate
  href: https://artifacts.apis.io/appnexus/deprecation/appnexus-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/appnexus-deprecation-policy.yml
created: '2026-07-17'
description: AppNexus was a New York-based programmatic advertising technology company that ran one of the largest independent real-time online ad exchanges alongside a cloud-based buy-side and sell-side platform for advertisers, agencies, and publishers. AT&T acquired AppNexus in 2018 and rebranded it Xandr; Microsoft acquired Xandr in 2022 and productized it as Microsoft Monetize (sell-side) and Microsoft Invest (buy-side). Its developer surface lives on as the Digital Platform API (host api.appnexus.com) - a RESTful JSON API of roughly 150 services covering advertisers, insertion orders, line items, campaigns, creatives, publishers, sites, placements, deals and reporting - plus the actively released AppNexus mobile advertising SDKs for Android and iOS. Microsoft is discontinuing the Invest DSP effective 28 February 2026; the Monetize sell-side platform and the API remain live, documented on Microsoft Learn. No OpenAPI, MCP server or agent card is published, and API access is restricted
  to contracted customers. This profile was enriched by the API Evangelist pipeline from the public developer documentation.
finops:
- has_sources: true
  method: derived
  name: AppNexus Finops
  primary_unit: ''
  service_category: ''
  slug: appnexus-finops
  template: true
image: https://raw.githubusercontent.com/api-evangelist/appnexus/refs/heads/main/apis.yml
layout: provider
modified: '2026-10-06'
name: AppNexus
nav: Providers
network: true
overview: 'AppNexus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AdTech, Advertising, Programmatic, and Ad Exchange.


  AppNexus'' developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, support, and 25 more developer resources.'
plans:
- name: AppNexus Plans Pricing
  plan_count: 0
  slug: appnexus-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: AppNexus Rate Limits
  slug: appnexus-rate-limits
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 38.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appnexus/appnexus-2026-07-25T200821.png
security:
- kind: authentication
  name: AppNexus Authentication
  slug: appnexus-authentication
  summary_line: token · 2 schemes
- kind: domain-security
  name: AppNexus Domain Security
  slug: appnexus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AppNexus Vulnerability Disclosure
  slug: appnexus-vulnerability-disclosure
  summary_line: Hackerone
slug: appnexus
tags:
- Company
- AdTech
- Advertising
- Programmatic
- Ad Exchange
- DSP
- Supply Side Platform
- Mobile SDK
- Marketing
website: https://www.appnexus.com
---
