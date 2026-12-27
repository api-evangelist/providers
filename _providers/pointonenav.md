---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL interface for Point One workflow and data management, authenticated with an API key issued from app.pointonenav.com.
  name: Point One GraphQL API
  slug: point-one-graphql-api
- description: Globally distributed RTK/SSR corrections network delivering centimeter-level RTCM corrections, consumable over NTRIP by any compatible GNSS receiver.
  name: Polaris RTK Network Service
  slug: polaris-rtk-network-service
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://pointonenav.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://pointonenav.com/blog/feed/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PointOneNav/polaris/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PointOneNav/polaris/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/PointOneNav/polaris/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://pointonenav.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pointonenav.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pointonenav.com/docs/graphql-api/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pointonenav.com/docs/graphql-api/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.pointonenav.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pointonenav.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.pointonenav.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PointOneNav
- group: operate
  href: https://artifacts.apis.io/pointonenav/lifecycle/pointonenav-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/pointonenav-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pointonenav/lifecycle/pointonenav-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pointonenav-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pointonenav/lifecycle/pointonenav-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pointonenav-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/pointonenav/packages/pointonenav-packages.yml
  title: ''
  type: SDKs
  url: packages/pointonenav-packages.yml
- group: build
  href: https://artifacts.apis.io/pointonenav/packages/pointonenav-packages.yml
  title: ''
  type: Packages
  url: packages/pointonenav-packages.yml
- group: build
  href: https://artifacts.apis.io/pointonenav/cli/pointonenav-cli.yml
  title: ''
  type: CLI
  url: cli/pointonenav-cli.yml
- group: auth
  href: https://artifacts.apis.io/pointonenav/authentication/pointonenav-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pointonenav-authentication.yml
- group: design
  href: https://artifacts.apis.io/pointonenav/conventions/pointonenav-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pointonenav-conventions.yml
- group: design
  href: https://artifacts.apis.io/pointonenav/conformance/pointonenav-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pointonenav-conformance.yml
- group: operate
  href: https://artifacts.apis.io/pointonenav/changelog/pointonenav-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pointonenav-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pointonenav/security/pointonenav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pointonenav-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pointonenav/llms/pointonenav-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pointonenav-llms.txt
created: '2026-07-17'
description: Point One Navigation provides precision location technology for autonomous systems and vehicles, delivering centimeter-level accuracy even in challenging environments. Its core offerings are the Polaris RTK/SSR corrections network — a globally distributed network of thousands of base stations across the US, UK, EU, Korea, Australia, New Zealand, and Japan with 99% uptime — and the FusionEngine sensor-fusion positioning software for dead reckoning where open-sky GNSS is unavailable. Developers integrate via a GraphQL API for workflow and data management, an NTRIP/RTCM corrections stream, and open-source FusionEngine and Polaris client libraries. Point One is a portfolio company of Khosla Ventures.
image: https://pointonenav.com/
layout: provider
modified: '2026-10-06'
name: Pointonenav
nav: Providers
network: true
overview: 'Pointonenav is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Positioning, GNSS, RTK, and Navigation.


  Pointonenav''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 18 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 0.32
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 21.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 25.0
  previous_composite: 21.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pointonenav/pointonenav-2026-09-02T151636.png
security:
- kind: authentication
  name: Pointonenav Authentication
  slug: pointonenav-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pointonenav Domain Security
  slug: pointonenav-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pointonenav
tags:
- Company
- Positioning
- GNSS
- RTK
- Navigation
- Autonomous Vehicles
- Robotics
- Geolocation
- Sensor Fusion
website: https://pointonenav.com/
---
