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
    cli: quarter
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
api_count: 1
apis:
- description: Historical RESTful API for the Ninja Blocks IoT platform, used to read device/sensor data and actuate devices. No longer operational; documented here from surviving first-party client libraries.
  name: Ninja Blocks REST API
  slug: ninja-blocks-rest-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ninjablocks/security/ninjablocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninjablocks-domain-security.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ninjablocks/node-ninja-blocks/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ninjablocks/node-ninja-blocks/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://ninjablocks.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ninjablocks
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ninjablocks
- group: build
  href: https://artifacts.apis.io/ninjablocks/packages/ninjablocks-packages.yml
  title: ''
  type: SDKs
  url: packages/ninjablocks-packages.yml
- group: build
  href: https://artifacts.apis.io/ninjablocks/packages/ninjablocks-packages.yml
  title: ''
  type: Packages
  url: packages/ninjablocks-packages.yml
- group: build
  href: https://artifacts.apis.io/ninjablocks/cli/ninjablocks-cli.yml
  title: ''
  type: CLI
  url: cli/ninjablocks-cli.yml
- group: commercial
  href: https://artifacts.apis.io/ninjablocks/data-license/ninjablocks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ninjablocks-data-license.yml
created: '2026-07-17'
description: Ninja Blocks Inc was an Australian Internet-of-Things startup (founded 2012, backed by 500 Global / 500 Startups) behind the Ninja Block and Ninja Sphere home-automation hubs. It offered a cloud-connected platform with a RESTful API (base https://api.ninja.is/rest/v0/) for reading sensor data and controlling actuators, plus first-party client libraries for Node.js, PHP, Ruby, Lua and Arduino, a `ninja-toolbelt` CLI, and OAuth-based authentication. The company ceased operation and its web and API hosts are no longer online; this profile preserves the surviving first-party open-source client libraries and API tooling published to npm and GitHub. Added to the API Evangelist network from the 500 Global portfolio and enriched from public package registries and the github.com/ninjablocks organization.
image: https://avatars.githubusercontent.com/u/1387630?v=4
layout: provider
modified: '2026-07-20'
name: NinjaBlocks
nav: Providers
network: true
overview: 'NinjaBlocks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Home Automation, Smart Home, and Sensors.


  NinjaBlocks'' developer surface includes CLI and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ninjablocks/ninjablocks-2026-08-07T185322.png
security:
- kind: domain-security
  name: NinjaBlocks Domain Security
  slug: ninjablocks-domain-security
  summary_line: no transport/DNS hardening detected
slug: ninjablocks
tags:
- Company
- IoT
- Home Automation
- Smart Home
- Sensors
- Hardware
- REST API
- Defunct
website: https://ninjablocks.com
---
