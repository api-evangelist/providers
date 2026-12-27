---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The Quantcast Platform GraphQL API (v2) is the primary programmatic interface to the Quantcast advertising platform. It exposes queries and mutations for reporting, campaign and line item management, '
  name: Quantcast Platform GraphQL API
  slug: quantcast-platform-graphql-api
- description: The Quantcast Conversion API is a server-to-server integration that augments the browser-side Quantcast Live Tag. It accepts a JSON array of conversion events containing a conversion descriptor, a use
  name: Quantcast Conversion API
  slug: quantcast-conversion-api
- description: 'Quantcast Measure is the company''s free audience measurement product. Publishers and advertisers integrate the Quantcast Live Tag (Q Pixel) on web properties, or the Measure SDKs on iOS, Android, and '
  name: Quantcast Measure (Live Tag)
  slug: quantcast-measure-tag
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/quantcast/security/quantcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantcast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quantcast.com
- group: other
  title: ''
  type: Platform
  url: https://www.quantcast.com/platform/
- group: other
  title: ''
  type: Measure
  url: https://www.quantcast.com/measure/
- group: other
  title: ''
  type: Developers
  url: https://developers.quantcast.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.quantcast.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.quantcast.com/docs/graphql-api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.quantcast.com/docs/graphql-api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.quantcast.com/docs/get-started/
- group: build
  title: Quantcast Developer API Postman collection
  type: Postman
  url: https://developers.quantcast.com/docs/QuantcastDeveloperAPI.postman_collection.json
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.quantcast.com
- group: operate
  title: ''
  type: Support
  url: https://help.quantcast.com
- group: auth
  title: ''
  type: Authentication
  url: https://developers.quantcast.com/docs/get-started/authentication/
- group: other
  title: ''
  type: Company
  url: https://www.quantcast.com/about-us/
- group: company
  title: ''
  type: Press
  url: https://www.quantcast.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.quantcast.com/resources/blog/
- group: company
  title: ''
  type: Careers
  url: https://www.quantcast.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.quantcast.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://www.quantcast.com/signup/
- group: start
  title: ''
  type: Login
  url: https://www.quantcast.com/login/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.quantcast.com/privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quantcast.com/privacy/
- group: commercial
  title: Quantcast Legal Center — Measure and Publisher Terms of Service, Buyer Terms, data privacy addenda
  type: TermsOfService
  url: https://legal.quantcast.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quantcast.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/quantcast
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quantcast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quantcast
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/quantcast
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Quantcast
- group: other
  title: ''
  type: Acquisition
  url: https://www.quantcast.com/press-release/inmobi-acquires-quantcast-choice-to-enhance-frictionless-consent-management-for-publishers/
- group: build
  href: https://artifacts.apis.io/quantcast/packages/quantcast-packages.yml
  title: ''
  type: Packages
  url: packages/quantcast-packages.yml
- group: build
  href: https://artifacts.apis.io/quantcast/packages/quantcast-packages.yml
  title: Quantcast client libraries and SDKs
  type: SDKs
  url: packages/quantcast-packages.yml
- group: agent
  href: https://artifacts.apis.io/quantcast/well-known/quantcast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantcast-well-known.yml
- group: auth
  href: https://artifacts.apis.io/quantcast/authentication/quantcast-authentication.yml
  title: Quantcast authentication profile
  type: Authentication
  url: authentication/quantcast-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quantcast/scopes/quantcast-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quantcast-scopes.yml
- group: operate
  href: https://artifacts.apis.io/quantcast/rate-limits/quantcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quantcast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quantcast/plans/quantcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantcast-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quantcast/conventions/quantcast-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quantcast-conventions.yml
- group: design
  href: https://artifacts.apis.io/quantcast/errors/quantcast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quantcast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quantcast/lifecycle/quantcast-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quantcast-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quantcast/conformance/quantcast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantcast-conformance.yml
- group: design
  href: https://artifacts.apis.io/quantcast/data-model/quantcast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quantcast-data-model.yml
- group: design
  href: https://artifacts.apis.io/quantcast/components/quantcast-components.yml
  title: ''
  type: Components
  url: components/quantcast-components.yml
- group: agent
  href: https://artifacts.apis.io/quantcast/mcp/quantcast-mcp.yml
  title: Quantcast MCP candidate manifest (no server published)
  type: X-MCPServerCandidate
  url: mcp/quantcast-mcp.yml
- group: agent
  href: https://artifacts.apis.io/quantcast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/quantcast/llms/quantcast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantcast-llms.txt
- group: commercial
  href: https://artifacts.apis.io/quantcast/terms/quantcast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quantcast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quantcast/privacy/quantcast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quantcast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quantcast/eligibility/quantcast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quantcast-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quantcast/ai-preferences/quantcast-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quantcast-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quantcast/data-license/quantcast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quantcast-data-license.yml
created: '2026-05-25'
description: Quantcast is a San Francisco-headquartered digital advertising and audience intelligence company founded in 2006. Its flagship offering is the Quantcast Platform, an AI-driven demand-side platform (DSP) for programmatic display, video, CTV, audio, mobile, and native advertising, powered by the company's proprietary Audience Graph and Ara AI engine. Quantcast also operates Quantcast Measure, a free audience measurement product that has tagged millions of digital properties to produce demographic, psychographic, and cross-device audience insights. For programmatic access, Quantcast exposes a developer portal at developers.quantcast.com built around a GraphQL API (v2) for reporting, campaign management, and audience operations on the Quantcast Platform, secured via OAuth 2.0 client credentials. A server-to-server Conversion API augments the browser-side Live Tag for offline and signal-loss-resilient conversion tracking. Quantcast Choice, the company's IAB TCF v2-compliant Consent
  Management Platform, was acquired by InMobi in August 2023 and is now operated as part of InMobi CMP; legacy Quantcast Choice mobile SDKs remain published under the quantcast GitHub organization for reference. Quantcast also open-sources the Quantcast File System (QFS), a C++ distributed file system, and mobile/Roku measurement SDKs.
finops:
- has_sources: true
  method: derived
  name: Quantcast Finops
  primary_unit: ''
  service_category: ''
  slug: quantcast-finops
  template: true
graphqls:
- description: <!--
  name: Quantcast GraphQL API
  slug: quantcast-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quantcast.png
layout: provider
modified: '2026-08-13'
name: Quantcast
nav: Providers
network: true
overview: 'Quantcast is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Platform GraphQL API, and 2 more. Tagged areas include Advertising, AdTech, Programmatic Advertising, DSP, and Audience Measurement.


  Quantcast''s developer surface includes documentation, API reference, getting-started guide, support, authentication, engineering blog, signup flow, and 44 more developer resources.'
plans:
- name: Quantcast Plans Pricing
  plan_count: 0
  slug: quantcast-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Quantcast Rate Limits
  slug: quantcast-rate-limits
scopes:
- name: Quantcast Scopes
  scope_count: 2
  slug: quantcast-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 42.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.01
  coverage:
    artifact_dirs: 31
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 78.5
    discoverability: 80.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quantcast/quantcast-2026-06-20T192410.png
security:
- kind: authentication
  name: Quantcast Authentication
  slug: quantcast-authentication
  summary_line: oauth2/http/apiKey · 3 schemes
- kind: domain-security
  name: Quantcast Domain Security
  slug: quantcast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate against the Quantcast Platform and run your first query
  slug: quantcast-authenticate-and-query
  url: https://artifacts.apis.io/quantcast/skills/quantcast-authenticate-and-query.md
- name: Pull a Quantcast account metrics report
  slug: quantcast-pull-a-metrics-report
  url: https://artifacts.apis.io/quantcast/skills/quantcast-pull-a-metrics-report.md
- name: Report offline conversions to Quantcast server-to-server
  slug: quantcast-report-offline-conversions
  url: https://artifacts.apis.io/quantcast/skills/quantcast-report-offline-conversions.md
slug: quantcast
tags:
- Advertising
- AdTech
- Programmatic Advertising
- DSP
- Audience Measurement
- Audience Intelligence
- Consent Management
- CMP
- Privacy
- GraphQL
- Conversion Tracking
- CTV
- Video Advertising
- Display Advertising
- Artificial Intelligence
- Audience Graph
website: https://www.quantcast.com
---
