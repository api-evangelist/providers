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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to health and fitness data on Android devices via the Health Connect platform.
  name: Health Connect API
  slug: health-connect-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/health-connect/packages/health-connect-packages.yml
  title: ''
  type: SDKs
  url: packages/health-connect-packages.yml
- group: build
  href: https://artifacts.apis.io/health-connect/packages/health-connect-packages.yml
  title: ''
  type: Packages
  url: packages/health-connect-packages.yml
- group: other
  href: https://artifacts.apis.io/health-connect/hosts/health-connect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/health-connect-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.android.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.android.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.android.com/about/versions/17/release-notes
- group: auth
  href: https://artifacts.apis.io/health-connect/security/health-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/health-connect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.android.com/health-and-fitness/guides/health-connect
- group: docs
  title: ''
  type: Documentation
  url: https://developer.android.com/health-and-fitness/health-connect
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.android.com/health-and-fitness/health-connect/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.android.com/health-and-fitness/health-connect
coverage:
  checked: '2026-11-12'
  detail: Health Connect is an on-device Android Jetpack library (androidx.health.connect:connect-client on Google Maven) with no web API host, OpenAPI, MCP or agent card to probe.
  evidence:
  - status: 200
    url: https://developer.android.com/jetpack/androidx/releases/health-connect
  - status: 200
    url: https://developer.android.com/health-and-fitness/guides/health-connect
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Health Connect is a Google-backed platform that enables Android apps to read and write a user's health and fitness data in a privacy-preserving way. It provides a unified API for accessing data such as steps, heart rate, sleep, nutrition, and more, allowing developers to build health-focused experiences while giving users granular control over data sharing. The service integrates with Google Fit and other health providers, offering standardized data models and secure permissions management.
image: https://developer.android.com/static/images/social/android-developers.png
layout: provider
modified: '2026-10-13'
name: Health Connect
nav: Providers
network: true
overview: 'Health Connect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Android, and Data.


  Health Connect''s developer surface includes changelog, documentation, getting-started guide, API reference, and 7 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 17.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/health-connect/health-connect-2026-11-03T133320.png
security:
- kind: domain-security
  name: Health Connect Domain Security
  slug: health-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: health-connect
tags:
- Company
- Health
- Android
- Data
website: https://developer.android.com/health-and-fitness/guides/health-connect
---
