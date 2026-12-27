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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Standards-based NTRIP interface to the Point One Polaris RTK corrections network. Clients connect over NTRIP 1.0 or 2.0 to a regional caster, authenticate with Basic auth using a unique per-connection
  name: Polaris RTK Network (NTRIP)
  slug: polaris-ntrip
- description: The native Point One corrections protocol. A Polaris API key is POSTed unauthenticated to https://api.pointonenav.com/api/v1/auth/token and exchanged for a bearer access token valid for 604800 seconds
  name: Polaris Native API (Point One Open)
  slug: polaris-native
- description: The single-endpoint GraphQL API behind the Point One web application, covering device registration and metadata, tags, seat licenses and entitlements, device profiles (True RTK and Virtual RTK correct
  name: Point One Platform GraphQL API
  slug: graphql
artifact_total: 9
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
- group: auth
  href: https://artifacts.apis.io/point-one-navigation/security/point-one-navigation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/point-one-navigation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pointonenav.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pointonenav.com/resources/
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
  url: https://support.pointonenav.com/connect-to-point-one-rtk
- group: operate
  title: ''
  type: Support
  url: https://support.pointonenav.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.pointonenav.com/
- group: company
  title: ''
  type: Blog
  url: https://pointonenav.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PointOneNav
- group: commercial
  title: ''
  type: Pricing
  url: https://pointonenav.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.pointonenav.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pointonenav.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pointonenav.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pointonenav.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pointonenav.com/changelog/
- group: operate
  title: ''
  type: Contact
  url: https://pointonenav.com/contact/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/point-one-navigation_stock/
- group: docs
  href: https://artifacts.apis.io/point-one-navigation/graphql/point-one-navigation-graphql-surface.yml
  title: ''
  type: GraphQL
  url: graphql/point-one-navigation-graphql-surface.yml
- group: auth
  href: https://artifacts.apis.io/point-one-navigation/authentication/point-one-navigation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/point-one-navigation-authentication.yml
- group: build
  href: https://artifacts.apis.io/point-one-navigation/packages/point-one-navigation-packages.yml
  title: ''
  type: Packages
  url: packages/point-one-navigation-packages.yml
- group: build
  href: https://artifacts.apis.io/point-one-navigation/packages/point-one-navigation-packages.yml
  title: ''
  type: SDKs
  url: packages/point-one-navigation-packages.yml
- group: build
  href: https://artifacts.apis.io/point-one-navigation/cli/point-one-navigation-cli.yml
  title: ''
  type: CLI
  url: cli/point-one-navigation-cli.yml
- group: agent
  href: https://artifacts.apis.io/point-one-navigation/well-known/point-one-navigation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/point-one-navigation-well-known.yml
- group: design
  href: https://artifacts.apis.io/point-one-navigation/conventions/point-one-navigation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/point-one-navigation-conventions.yml
- group: design
  href: https://artifacts.apis.io/point-one-navigation/errors/point-one-navigation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/point-one-navigation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/point-one-navigation/lifecycle/point-one-navigation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/point-one-navigation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/point-one-navigation/conformance/point-one-navigation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/point-one-navigation-conformance.yml
- group: design
  href: https://artifacts.apis.io/point-one-navigation/data-model/point-one-navigation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/point-one-navigation-data-model.yml
- group: operate
  href: https://artifacts.apis.io/point-one-navigation/changelog/point-one-navigation-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/point-one-navigation-changelog.yml
- group: agent
  href: https://artifacts.apis.io/point-one-navigation/llms/point-one-navigation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/point-one-navigation-llms.txt
- group: agent
  href: https://artifacts.apis.io/point-one-navigation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/point-one-navigation/terms/point-one-navigation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/point-one-navigation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/point-one-navigation/privacy/point-one-navigation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/point-one-navigation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/point-one-navigation/eligibility/point-one-navigation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/point-one-navigation-eligibility.yml
created: '2026-08-05'
description: 'Point One Navigation operates Polaris, a GNSS RTK corrections network delivering 1-3 cm (True RTK) and sub-10 cm (Virtual RTK) positioning across North America, Europe, the UK, Australia, New Zealand, Japan and South Korea, alongside FusionEngine, its GNSS/INS sensor-fusion positioning engine, and the Atlas and Standard Dev Kit hardware platforms. Developers reach the network three ways: a standards-based NTRIP interface that streams RTCM v3.2 MSM4 corrections to any compatible receiver, a native Polaris protocol with an API-key-to-bearer-token exchange, and a Personal Access Token-authenticated GraphQL platform API for device, tag, license, device-profile and reference station management with real-time subscriptions.'
image: https://docs.pointonenav.com/img/point-one-white-logo2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at pointonenav.com over HTTP.
  name: Point One Navigation MCP Server
  slug: point-one-navigation
modified: '2026-10-06'
name: Point One Navigation
nav: Providers
network: true
overview: 'Point One Navigation is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Location, GNSS, Positioning, Geospatial, and RTK.


  Point One Navigation''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 33 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: base
      contribution: -1.21
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 37.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.41
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 25.0
  previous_composite: 36.4
  provenance:
    conformance: first-party
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/point-one-navigation/point-one-navigation-2026-09-02T151621.png
security:
- kind: authentication
  name: Point One Navigation Authentication
  slug: point-one-navigation-authentication
  summary_line: apiKey/http/custom · 4 schemes
- kind: domain-security
  name: Point One Navigation Domain Security
  slug: point-one-navigation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Connect a device to the Point One Polaris RTK network
  slug: point-one-navigation-connect-device-to-rtk
  url: https://artifacts.apis.io/point-one-navigation/skills/point-one-navigation-connect-device-to-rtk.md
- name: Manage a Point One device fleet over the GraphQL API
  slug: point-one-navigation-manage-device-fleet
  url: https://artifacts.apis.io/point-one-navigation/skills/point-one-navigation-manage-device-fleet.md
- name: Monitor Point One devices and reference stations in real time
  slug: point-one-navigation-monitor-network-and-devices
  url: https://artifacts.apis.io/point-one-navigation/skills/point-one-navigation-monitor-network-and-devices.md
slug: point-one-navigation
tags:
- Location
- GNSS
- Positioning
- Geospatial
- RTK
- Navigation
- Mapping
- Robotics
- Autonomous Vehicles
- IoT
- Hardware
- GraphQL
website: https://pointonenav.com/
---
