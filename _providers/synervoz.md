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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://synervoz.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.switchboard.audio/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.switchboard.audio/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.switchboard.audio/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.switchboard.audio/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.switchboard.audio/roadmap/
- group: company
  title: ''
  type: Blog
  url: https://switchboard.audio/hub/
- group: operate
  title: ''
  type: Support
  url: https://switchboard.audio/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://switchboard.audio/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/switchboard-sdk
- group: build
  href: https://artifacts.apis.io/synervoz/packages/synervoz-packages.yml
  title: ''
  type: Packages
  url: packages/synervoz-packages.yml
- group: build
  href: https://artifacts.apis.io/synervoz/packages/synervoz-packages.yml
  title: ''
  type: SDKs
  url: packages/synervoz-packages.yml
- group: agent
  href: https://artifacts.apis.io/synervoz/llms/synervoz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synervoz-llms.txt
- group: auth
  href: https://artifacts.apis.io/synervoz/authentication/synervoz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synervoz-authentication.yml
- group: design
  href: https://artifacts.apis.io/synervoz/conventions/synervoz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synervoz-conventions.yml
- group: design
  href: https://artifacts.apis.io/synervoz/lifecycle/synervoz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synervoz-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/synervoz/changelog/synervoz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/synervoz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/synervoz/security/synervoz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synervoz-domain-security.yml
created: '2026-07-17'
description: Synervoz is a Toronto-based software company building for interactive voice and video applications with complex real-time audio requirements. Its flagship product, the Switchboard SDK (branded Switchboard Audio SDK), is a modular, cross-platform audio engine built on a C++ core with higher-level bindings for Swift, Kotlin/Java, JavaScript/TypeScript, and React Native, running on iOS, Android, macOS, Windows, Linux, and Web. Switchboard exposes a hybrid audio graph that connects processing nodes — acoustic echo cancellation, real-time communication, speech-to-text, text-to-speech, voice activity detection, stem separation, DSP and generative-audio nodes — with some nodes on-device and others cloud-integrated. Developers integrate via first-party npm and Swift Package Manager libraries and drive the SDK through a language-agnostic JSON-RPC command/response protocol.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synervoz.png
layout: provider
modified: '2026-07-21'
name: Synervoz
nav: Providers
network: true
overview: 'Synervoz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audio, SDK, Voice, and Real-Time Communication.


  Synervoz''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 22.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.13
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 62.8
    discoverability: 55.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synervoz/synervoz-2026-09-02T161459.png
security:
- kind: authentication
  name: Synervoz Authentication
  slug: synervoz-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Synervoz Domain Security
  slug: synervoz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: synervoz
tags:
- Company
- Audio
- SDK
- Voice
- Real-Time Communication
- Speech
- Developer Tools
- Cross-Platform
website: https://synervoz.com
---
