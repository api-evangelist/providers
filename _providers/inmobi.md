---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://support.inmobi.com/choice/getting-started-cmp/inmobi-cmp-premium
  - plans/inmobi-plans-pricing.yml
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
api_count: 5
apis:
- description: Automates download of app inventory performance data for InMobi publishers. A single POST to /v3.0/reporting/publisher takes a reportRequest envelope of metrics (adRequests, adImpressions, clicks, ear
  name: InMobi Publisher Reporting API
  slug: inmobi-publisher-reporting-api
- description: Manages InMobi monetization inventory — the apps and placements a publisher monetizes through InMobi — without clicking through the dashboard. Apps are listed, fetched, created and patched at /rest/ap
  name: InMobi Ad Management API
  slug: inmobi-ad-management-api
- description: Asynchronous spend reporting for InMobi DSP advertisers. A bearer token is minted from clientId/clientSecret at POST /auth/token (8-hour validity), then a report is created at POST /reports/network, /
  name: InMobi DSP Cost API
  slug: inmobi-dsp-cost-api
- description: Lets a publisher request InMobi ads from its own servers rather than through the client SDK, using the InMobi ad-request/ad-response contract at /showad/v3.1. The caller is identified by an InMobi Pro
  name: InMobi Server-to-Server Ad Request API
  slug: inmobi-server-to-server-ad-request-api
- description: InMobi's programmatic ad exchange, integrated by demand-side platforms over the IAB OpenRTB 2.5 protocol. InMobi publishes its own delta specification ("InMobi Open RTB 2.5 Specification Version 4.3")
  name: InMobi Exchange (OpenRTB 2.5)
  slug: inmobi-exchange-openrtb
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/inmobi/security/inmobi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inmobi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inmobi/security/inmobi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inmobi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inmobi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.inmobi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.inmobi.com/monetize
- group: docs
  title: ''
  type: APIReference
  url: https://support.inmobi.com/monetize/inmobi-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://support.inmobi.com/monetize
- group: operate
  title: ''
  type: Support
  url: https://support.inmobi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InMobi
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.inmobi.com/inmobi-now
- group: operate
  href: https://artifacts.apis.io/inmobi/changelog/inmobi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inmobi-changelog.yml
- group: company
  title: ''
  type: Blog
  url: https://www.inmobi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://support.inmobi.com/choice/getting-started-cmp/inmobi-cmp-premium
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inmobi.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inmobi.com/website-privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://publisher.inmobi.com/
- group: start
  title: ''
  type: SignUp
  url: https://publisher.inmobi.com/signup
- group: auth
  title: ''
  type: Compliance
  url: https://www.inmobi.com/trust-center/
- group: auth
  title: ''
  type: Security
  url: https://www.inmobi.com/security/
- group: build
  href: https://artifacts.apis.io/inmobi/packages/inmobi-packages.yml
  title: ''
  type: Packages
  url: packages/inmobi-packages.yml
- group: build
  href: https://artifacts.apis.io/inmobi/packages/inmobi-packages.yml
  title: ''
  type: SDKs
  url: packages/inmobi-packages.yml
- group: design
  href: https://artifacts.apis.io/inmobi/conformance/inmobi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inmobi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inmobi/llms/inmobi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inmobi-llms.txt
- group: auth
  href: https://artifacts.apis.io/inmobi/authentication/inmobi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inmobi-authentication.yml
- group: operate
  href: https://artifacts.apis.io/inmobi/rate-limits/inmobi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inmobi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/inmobi/errors/inmobi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inmobi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inmobi/conventions/inmobi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inmobi-conventions.yml
- group: design
  href: https://artifacts.apis.io/inmobi/data-model/inmobi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inmobi-data-model.yml
- group: design
  href: https://artifacts.apis.io/inmobi/lifecycle/inmobi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inmobi-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/inmobi/plans/inmobi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inmobi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/inmobi/compliance/inmobi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inmobi-compliance.yml
created: '2026-07-17'
description: InMobi is a global advertising technology and mobile marketing platform headquartered in Bengaluru, India, and backed by SoftBank Vision Fund. It positions itself as the intelligence layer of the consumer internet, connecting brands and consumers across mobile apps and the open web. InMobi's enterprise platforms include InMobi Advertising for brand building, app growth and ad monetization; the InMobi Exchange, a programmatic OpenRTB 2.5 ad exchange for demand-side platforms; InMobi DSP performance solutions; and InMobi CMP (Choice), an IAB TCF-certified consent management platform. InMobi operates four documented, live REST APIs — the Publisher Reporting API 3.0 for inventory performance data, the Ad Management API for managing apps and placements, the DSP Cost API for asynchronous spend reporting, and a Server-to-Server Ad Request API — alongside native mobile ad SDKs for Android (Maven Central) and iOS (CocoaPods and Swift Package Manager). No OpenAPI, AsyncAPI, OAuth server
  or REST client library is published for any of them. Consumer brands include Glance and the 1Weather app.
finops:
- has_sources: true
  method: derived
  name: InMobi Finops
  primary_unit: domain
  service_category: ''
  slug: inmobi-finops
  template: false
image: https://github.com/InMobi.png
layout: provider
modified: '2026-08-12'
name: InMobi
nav: Providers
network: true
overview: 'InMobi is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Advertising, AdTech, and Mobile.


  InMobi''s developer surface includes documentation, API reference, getting-started guide, support, changelog, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: InMobi Plans Pricing
  plan_count: 2
  slug: inmobi-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: InMobi Rate Limits
  slug: inmobi-rate-limits
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 43.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.14
  coverage:
    artifact_dirs: 24
    catalog_earned: 58.0
    catalog_earned_first_party: 20.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 62.8
    discoverability: 69.6
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 46.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inmobi/inmobi-2026-07-25T222451.png
security:
- kind: authentication
  name: InMobi Authentication
  slug: inmobi-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: InMobi Domain Security
  slug: inmobi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: InMobi Trust Center
  slug: inmobi-trust-center
  summary_line: TAG Certified Against Fraud, IAB Tech Lab, IAB TCF (certified CMP vendor), MMA, GDPR, CCPA
slug: inmobi
tags:
- Company
- Enterprise
- Advertising
- AdTech
- Mobile
- Monetization
- Programmatic
- OpenRTB
- SDK
- Consent Management
- DSP
- Reporting
website: https://www.inmobi.com/
---
