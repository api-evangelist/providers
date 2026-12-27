---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A WebSocket streaming API that delivers live May Mobility vehicle data in two modes. Telemetry mode streams JSON messages for a comma-separated list of per-vehicle topics (GPS, POSE, DRIVE_STATUS, RUN
  name: May Mobility Fleet Realtime API
  slug: fleet-realtime-api
- description: A REST API that returns historical May Mobility vehicle data between two Unix timestamps. Telemetry is retrieved per vehicle and topic at /vehicles/{vehicleID}/topics/{topicName} with startTime and en
  name: May Mobility Fleet Batch (REST) API
  slug: fleet-batch-api
artifact_total: 8
asyncapis:
- description: ''
  name: May Mobility Fleet Events
  slug: may-mobility-fleet-events
common:
- group: company
  title: ''
  type: Website
  url: https://maymobility.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.maymobility.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.maymobility.com/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://docs.maymobility.com/docs/fleet-api/types-of-data
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.maymobility.com/docs/fleet-api/connecting-to-fleet-api
- group: company
  title: ''
  type: Blog
  url: https://maymobility.com/posts/type/company-blog/
- group: operate
  title: ''
  type: Support
  url: https://maymobility.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maymobility
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maymobility.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maymobility.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://maymobility.com/cybersecurity/
- group: auth
  href: https://artifacts.apis.io/may-mobility/security/may-mobility-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/may-mobility-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://net.maymobility.com/docs/policies/security
- group: auth
  href: https://artifacts.apis.io/may-mobility/security/may-mobility-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/may-mobility-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/may-mobility/well-known/may-mobility-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/may-mobility-security.txt
- group: agent
  href: https://artifacts.apis.io/may-mobility/well-known/may-mobility-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/may-mobility-well-known.yml
- group: auth
  href: https://artifacts.apis.io/may-mobility/security/may-mobility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/may-mobility-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/may-mobility/authentication/may-mobility-fleet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/may-mobility-fleet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/may-mobility/scopes/may-mobility-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/may-mobility-scopes.yml
- group: design
  href: https://artifacts.apis.io/may-mobility/conventions/may-mobility-fleet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/may-mobility-fleet-conventions.yml
- group: design
  href: https://artifacts.apis.io/may-mobility/conformance/may-mobility-conformance.yml
  title: ''
  type: Conformance
  url: conformance/may-mobility-conformance.yml
- group: design
  href: https://artifacts.apis.io/may-mobility/errors/may-mobility-fleet-error-catalog.yml
  title: ''
  type: ErrorCatalog
  url: errors/may-mobility-fleet-error-catalog.yml
- group: design
  href: https://artifacts.apis.io/may-mobility/lifecycle/may-mobility-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/may-mobility-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.net.maymobility.com/
- group: operate
  href: https://artifacts.apis.io/may-mobility/changelog/may-mobility-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/may-mobility-changelog.yml
- group: design
  href: https://artifacts.apis.io/may-mobility/data-model/may-mobility-fleet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/may-mobility-fleet-data-model.yml
- group: build
  href: https://artifacts.apis.io/may-mobility/packages/may-mobility-packages.yml
  title: ''
  type: Packages
  url: packages/may-mobility-packages.yml
- group: build
  href: https://artifacts.apis.io/may-mobility/packages/may-mobility-packages.yml
  title: ''
  type: SDKs
  url: packages/may-mobility-packages.yml
- group: other
  href: https://artifacts.apis.io/may-mobility/grpc/may-mobility-quic-wrapper.proto
  title: ''
  type: Protobuf
  url: grpc/may-mobility-quic-wrapper.proto
- group: design
  href: https://artifacts.apis.io/may-mobility/asyncapi/may-mobility-fleet-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/may-mobility-fleet-events.yml
- group: agent
  href: https://artifacts.apis.io/may-mobility/llms/may-mobility-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/may-mobility-llms.txt
- group: commercial
  href: https://artifacts.apis.io/may-mobility/terms/may-mobility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/may-mobility-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/may-mobility/privacy/may-mobility-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/may-mobility-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/may-mobility/eligibility/may-mobility-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/may-mobility-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/may-mobility/ai-preferences/may-mobility-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/may-mobility-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/may-mobility/data-license/may-mobility-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/may-mobility-data-license.yml
created: '2026-08-01'
description: May Mobility is an American autonomous vehicle technology company headquartered in Ann Arbor, Michigan, founded in 2017 by Edwin Olson, Alisyn Malek and Steve Vozar. It develops and operates self-driving shuttle, microtransit and robotaxi services in partnership with cities, transit agencies, commercial sites and ride-hail networks including Uber and Lyft, using a proprietary Multi-Policy Decision Making (MPDM) autonomy stack. For fleet partners May Mobility publishes a Fleet API at docs.maymobility.com consisting of a Realtime API (WebSocket streaming of vehicle telemetry topics and exterior camera video, the latter as serialized protobuf) and a Batch REST API that returns historical telemetry, LiDAR ROSBAG exports, vehicle shift timings and last-active status. Access is provisioned per account by the Fleet API team and authenticated with AWS Cognito OAuth 2.0 client-credentials tokens. May Mobility also operates its own autonomous system (AS398351) with a public NOC documentation
  site, peering policy, responsible-disclosure program and internal PKI.
image: https://maymobility.com/apple-touch-icon.png
layout: provider
modified: '2026-08-01'
name: May Mobility
nav: Providers
network: true
overview: 'May Mobility is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Transportation, Mobility, and Robotaxi.


  The May Mobility catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  May Mobility''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 29 more developer resources.'
random_paper: 5
scopes:
- name: May Mobility Scopes
  scope_count: 0
  slug: may-mobility-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    base: 44.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.64
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/may-mobility/may-mobility-2026-08-07T172133.png
security:
- kind: authentication
  name: May Mobility Fleet Authentication
  slug: may-mobility-fleet-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: May Mobility Domain Security
  slug: may-mobility-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: May Mobility Vulnerability Disclosure
  slug: may-mobility-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: May Mobility Trust Center
  slug: may-mobility-trust-center
  summary_line: trust center published
slug: may-mobility
tags:
- Company
- Autonomous Vehicles
- Transportation
- Mobility
- Robotaxi
- Fleet Management
- Telemetry
- Public Transit
- Automotive
- Streaming
website: https://maymobility.com/
---
