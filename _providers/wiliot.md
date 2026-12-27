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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Manage traceability entities - Pixels (tags), assets, categories, asset types, locations, zones, metadata and events - scoped per owner.
  name: Wiliot Platform (Traceability) API
  slug: wiliot-platform-traceability-api
- description: Manage edge infrastructure - gateways, bridges, verification bridges and debug/coverage surveys.
  name: Wiliot Edge API
  slug: wiliot-edge-api
- description: Manufacturing operations - pixel ownership changes, reels, tag serialization, shipment approval, payload parse/resolve and sensor/tester data upload.
  name: Wiliot Manufacturing API
  slug: wiliot-manufacturing-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.wiliot.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://wiliot.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wiliot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wiliot.com/
- group: start
  title: ''
  type: Login
  url: https://platform.wiliot.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wiliot.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.wiliot.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wiliot
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wiliot.com/site-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wiliot.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/wiliot/authentication/wiliot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wiliot-authentication.yml
- group: design
  href: https://artifacts.apis.io/wiliot/conventions/wiliot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wiliot-conventions.yml
- group: design
  href: https://artifacts.apis.io/wiliot/data-model/wiliot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wiliot-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wiliot/mcp/wiliot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wiliot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wiliot/llms/wiliot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wiliot-llms.txt
- group: design
  href: https://artifacts.apis.io/wiliot/conformance/wiliot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wiliot-conformance.yml
- group: design
  href: https://artifacts.apis.io/wiliot/lifecycle/wiliot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wiliot-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/wiliot/changelog/wiliot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wiliot-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wiliot/security/wiliot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiliot-domain-security.yml
- group: build
  href: https://artifacts.apis.io/wiliot/packages/wiliot-packages.yml
  title: ''
  type: Packages
  url: packages/wiliot-packages.yml
- group: build
  href: https://artifacts.apis.io/wiliot/packages/wiliot-packages.yml
  title: ''
  type: SDKs
  url: packages/wiliot-packages.yml
- group: commercial
  href: https://artifacts.apis.io/wiliot/terms/wiliot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wiliot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wiliot/privacy/wiliot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wiliot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wiliot/eligibility/wiliot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wiliot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wiliot/ai-preferences/wiliot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wiliot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wiliot/data-license/wiliot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wiliot-data-license.yml
created: '2026-07-17'
description: 'Wiliot operates an ambient IoT platform built on battery-free "IoT Pixels" - postage-stamp-sized Bluetooth sensor tags - and a cloud that turns everyday physical items into a continuous, real-time data source for supply-chain visibility ("Physical AI"). Wiliot''s Cloud APIs expose three surfaces: a Platform (traceability) API for pixels, assets, categories, locations, zones and events; an Edge API for gateways, bridges and coverage surveys; and a Manufacturing API for pixel ownership, reels, serialization and sensor/tester data. Access uses an API key (or username/password) exchanged for a JWT bearer token, over a versioned REST surface scoped per owner. Official Python SDKs (wiliot-api, wiliot-core, and others) plus a React Native SDK are published.'
image: https://platform.wiliot.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Wiliot
nav: Providers
network: true
overview: 'Wiliot is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Ambient IoT, Supply Chain, and Asset Tracking.


  Wiliot''s developer surface includes documentation, engineering blog, support, authentication, changelog, and 21 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 26.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 26.9
  provenance:
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/wiliot/wiliot-2026-09-02T170757.png
security:
- kind: authentication
  name: Wiliot Authentication
  slug: wiliot-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Wiliot Domain Security
  slug: wiliot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wiliot
tags:
- Company
- IoT
- Ambient IoT
- Supply Chain
- Asset Tracking
- Traceability
- Bluetooth
- Sensors
- RFID
website: https://wiliot.com
---
