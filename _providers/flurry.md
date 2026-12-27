---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  title: Yahoo
  type: ParentCompany
  url: https://apis.io/providers/yahoo/
- group: company
  title: ''
  type: Website
  url: https://flurry.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.yahoo.com/flurry/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.yahoo.com/flurry/#get-started
- group: operate
  title: ''
  type: Support
  url: https://developer.yahoo.com/flurry/support.html
- group: company
  title: ''
  type: Blog
  url: https://www.flurry.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flurry
- group: start
  title: ''
  type: SignUp
  url: https://login.flurry.com/signup
- group: start
  title: ''
  type: Login
  url: https://dev.flurry.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.yahoo.com/flurry/legal-privacy/terms-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.yahoo.com/us/en/yahoo/privacy/products/developer/index.html
- group: build
  href: https://artifacts.apis.io/flurry/packages/flurry-packages.yml
  title: ''
  type: Packages
  url: packages/flurry-packages.yml
- group: build
  href: https://artifacts.apis.io/flurry/packages/flurry-packages.yml
  title: ''
  type: SDKs
  url: packages/flurry-packages.yml
- group: agent
  href: https://artifacts.apis.io/flurry/well-known/flurry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flurry-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flurry/well-known/flurry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flurry-security.txt
- group: auth
  href: https://artifacts.apis.io/flurry/security/flurry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flurry-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://flurry.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/flurry/security/flurry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flurry-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flurry/llms/flurry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flurry-llms.txt
created: '2026-07-17'
description: Flurry is a mobile app analytics platform originally built by Flurry, Inc. and acquired by Yahoo. It gave app developers event and session analytics, audience segmentation, funnels, journeys, crash and performance metrics, push messaging, and remote config across iOS, Android, Flutter, React Native, and Unity through client-side SDKs rather than a server REST API. The Flurry Analytics service sunset on 2024-03-15, but the official SDKs, developer portal, and legal/support resources remain published. Flurry was backed by Union Square Ventures and Version One Ventures and surfaced into the API Evangelist network from their portfolios.
image: https://avatars.githubusercontent.com/u/818945?v=4
layout: provider
modified: '2026-07-19'
name: Flurry
nav: Providers
network: true
overview: 'Flurry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Mobile, SDK, and Application Analytics.


  Flurry''s developer surface includes getting-started guide, support, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flurry/flurry-2026-07-25T214849.png
security:
- kind: domain-security
  name: Flurry Domain Security
  slug: flurry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flurry Vulnerability Disclosure
  slug: flurry-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
slug: flurry
tags:
- Company
- Analytics
- Mobile
- SDK
- Application Analytics
- Crash Reporting
- Push Notifications
- Advertising
website: https://flurry.com
---
