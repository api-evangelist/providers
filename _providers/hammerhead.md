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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://hammerhead.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shop.sram.com/pages/hammerhead-developer-platform
- group: docs
  title: ''
  type: Documentation
  url: https://hammerheadnav.github.io/karoo-ext/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://support.hammerhead.io/hc/en-us/articles/31150180125083-FAQ-Hammerhead-Extensions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hammerheadnav
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.hammerhead.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.hammerhead.io/blogs/change-logs
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.hammerhead.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sram.com/en/company/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sram.com/en/company/legal
- group: build
  href: https://artifacts.apis.io/hammerhead/packages/hammerhead-packages.yml
  title: ''
  type: Packages
  url: packages/hammerhead-packages.yml
- group: build
  href: https://artifacts.apis.io/hammerhead/packages/hammerhead-packages.yml
  title: ''
  type: SDKs
  url: packages/hammerhead-packages.yml
- group: operate
  href: https://artifacts.apis.io/hammerhead/changelog/hammerhead-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hammerhead-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hammerhead/well-known/hammerhead-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hammerhead-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hammerhead/security/hammerhead-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hammerhead-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hammerhead/llms/hammerhead-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hammerhead-llms.txt
created: '2026-07-17'
description: 'Hammerhead is a cycling technology company (now part of SRAM) best known for the Karoo GPS cycling computer, a premium Android-based device for recording and displaying ride data, routes, structured workouts, and Flight Attendant performance. Its ecosystem includes the web Dashboard (dashboard.hammerhead.io) and a Companion mobile app that bridge ride data between rider, device, and third parties. Hammerhead runs one of the more open developer platforms in the category: a public API that lets connected third parties sync routes and workouts, and the karoo-ext Android/Kotlin Extensions SDK (io.hammerhead:karoo-ext, Apache-2.0) that lets developers build on-device extensions for Karoo and Karoo 2.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hammerhead.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.hammerhead.io over HTTP; 13 tools listed.
  name: Hammerhead MCP Server
  slug: hammerhead
modified: '2026-07-19'
name: Hammerhead
nav: Providers
network: true
overview: 'Hammerhead is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cycling, GPS Cycling Computer, Sports Technology, and Wearables.


  Hammerhead''s developer surface includes documentation, getting-started guide, engineering blog, signup flow, changelog, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.1
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 41.9
    discoverability: 58.3
    operational_transparency: 19.0
  previous_composite: 20.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hammerhead/hammerhead-2026-08-07T165930.png
security:
- kind: domain-security
  name: Hammerhead Domain Security
  slug: hammerhead-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hammerhead
tags:
- Company
- Cycling
- GPS Cycling Computer
- Sports Technology
- Wearables
- Android SDK
- Developer Platform
- Navigation
- Hardware
website: https://hammerhead.io/
---
