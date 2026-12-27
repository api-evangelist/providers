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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bump/security/bump-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bump-domain-security.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bumptech/bump-api-ios/issues
- group: company
  title: Bump (shutdown notice)
  type: Website
  url: http://bu.mp/
- group: build
  title: Bump Technologies on GitHub
  type: GitHubOrganization
  url: https://github.com/bumptech
- group: build
  href: https://artifacts.apis.io/bump/packages/bump-packages.yml
  title: Bump SDKs (archived)
  type: Packages
  url: packages/bump-packages.yml
- group: build
  title: Bump API iOS SDK (archived)
  type: SourceCode
  url: https://github.com/bumptech/bump-api-ios
- group: build
  title: Bump API Android SDK (archived)
  type: SourceCode
  url: https://github.com/bumptech/bump-api-android
- group: design
  href: https://artifacts.apis.io/bump/lifecycle/bump-lifecycle.yml
  title: Bump lifecycle and shutdown record
  type: Lifecycle
  url: lifecycle/bump-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bump/security/bump-domain-security.yml
  title: Bump domain security probe
  type: DomainSecurity
  url: security/bump-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bump/llms/bump-llms.txt
  title: Bump llms.txt
  type: LLMsTxt
  url: llms/bump-llms.txt
created: '2026-07-17'
description: Bump Technologies was a Mountain View, California mobile software company (2008-2014) behind Bump, an iOS and Android app that let two people exchange contacts, photos and files by physically bumping their phones together. Bump servers correlated accelerometer, location and network signals from two handsets to match the pair, then brokered the transfer. The company published a first-party Bump API and iOS/Android SDKs so third-party apps could embed the same proximity-matching handshake. Backed by Y Combinator, Sequoia Capital and a $16M Series B led by Andreessen Horowitz in January 2011, Bump was acquired by Google in September 2013 and both the app and its developer API were discontinued on January 31, 2014. The company's bu.mp domain still serves its shutdown notice and the archived SDK repositories remain public under the bumptech GitHub organization; there is no live API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bump.png
layout: provider
modified: '2026-07-20'
name: Bump
nav: Providers
network: true
overview: Bump is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, File Sharing, Data Transfer, and Proximity.
random_paper: 36
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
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
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bump/bump-2026-07-25T204101.png
security:
- kind: domain-security
  name: Bump Domain Security
  slug: bump-domain-security
  summary_line: no transport/DNS hardening detected
slug: bump
tags:
- Company
- Mobile
- File Sharing
- Data Transfer
- Proximity
- SDK
- Defunct
- Acquired
website: http://bu.mp/
---
