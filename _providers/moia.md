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
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: gRPC API for operating a fleet of autonomous vehicles - listing fleets and vehicles, streaming vehicle telemetry and mission events, updating vehicle waypoints and service-break locations, sending rid
  name: MOIA Fleet API
  slug: moia-fleet-api
- description: gRPC API for integrating MOIA mobility services into a partner's customer channel - managing customers and customer flags, requesting trip offers, ordering and cancelling trips, reading trip state, re
  name: MOIA Trip API
  slug: moia-trip-api
artifact_total: 6
asyncapis:
- description: ''
  name: Moia Webhooks
  slug: moia-webhooks
common:
- group: design
  href: https://artifacts.apis.io/moia/asyncapi/moia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/moia-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/moia/changelog/moia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moia-changelog.yml
- group: design
  href: https://artifacts.apis.io/moia/conventions/moia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moia-conventions.yml
- group: start
  href: https://artifacts.apis.io/moia/sandbox/moia-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moia-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/moia/authentication/moia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moia-authentication.yml
- group: design
  href: https://artifacts.apis.io/moia/lifecycle/moia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moia-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/moia/grpc/moia-type-time-interval.proto
  title: ''
  type: Protobuf
  url: grpc/moia-type-time-interval.proto
- group: other
  href: https://artifacts.apis.io/moia/grpc/moia-type-money.proto
  title: ''
  type: Protobuf
  url: grpc/moia-type-money.proto
- group: other
  href: https://artifacts.apis.io/moia/grpc/moia-type-latlon.proto
  title: ''
  type: Protobuf
  url: grpc/moia-type-latlon.proto
- group: other
  href: https://artifacts.apis.io/moia/grpc/moia-type-latlon-with-heading.proto
  title: ''
  type: Protobuf
  url: grpc/moia-type-latlon-with-heading.proto
- group: auth
  href: https://artifacts.apis.io/moia/well-known/moia-ride-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moia-ride-security.txt
- group: other
  href: https://artifacts.apis.io/moia/vendors/moia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moia/security/moia-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moia/well-known/moia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moia-security.txt
- group: agent
  href: https://artifacts.apis.io/moia/well-known/moia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moia-well-known.yml
- group: other
  href: https://artifacts.apis.io/moia/hosts/moia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moia-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.moia.io/hc/de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moia.io/de-DE/datenschutzerklaerung
- group: company
  title: ''
  type: Blog
  url: https://www.moia.io/de-DE/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.moia.io/de-DE/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.moia.io/
- group: auth
  href: https://artifacts.apis.io/moia/security/moia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moia/security/moia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moia.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.moia.io/
- group: commercial
  href: https://artifacts.apis.io/moia/terms/moia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moia/privacy/moia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moia/eligibility/moia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moia/ai-preferences/moia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moia/data-license/moia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moia-data-license.yml
created: '2026-10-13'
description: MOIA America is an autonomous mobility solutions provider that develops and operates self‑driving vehicle services for cities and businesses. Based in Belmont, California, MOIA offers a turnkey platform combining autonomous vehicle technology, mobility‑as‑a‑service software, and operational support to expand transportation access, improve community connectivity, and advance sustainable urban mobility. The company conducts on‑road testing in multiple U.S. markets, including Los Angeles, Austin, and Orlando, and partners with municipalities to shape the future of mobility.
image: https://www.moia.io/dist/assets/images/sharing-image.jpg
layout: provider
modified: '2026-12-03'
name: MOIA
nav: Providers
network: true
overview: 'MOIA is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Mobility, Ridepooling, Transportation, Cities, and Software.


  The MOIA catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MOIA''s developer surface includes changelog, sandbox, authentication, support, engineering blog, documentation, and 24 more developer resources.'
random_paper: 22
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 38.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.55
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 78.6
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 39.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moia/moia-2026-11-03T135804.png
security:
- kind: authentication
  name: MOIA Authentication
  slug: moia-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MOIA Domain Security
  slug: moia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MOIA Vulnerability Disclosure
  slug: moia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: moia
tags:
- Autonomous Mobility
- Ridepooling
- Transportation
- Cities
- Software
website: https://www.moia.io
---
