---
access_model:
  confidence: low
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
api_count: 2
apis:
- description: 'Hosted GraphQL API for uploading, creating, and sharing holograms (quilt and RGBD media) on the Looking Glass Blocks platform. Authenticated via Auth0 (OAuth 2.0). Official client: @lookingglass/block'
  name: Looking Glass Blocks API
  slug: looking-glass-blocks-api
- description: Local HTTP REST API exposed by the Looking Glass Bridge desktop runtime (2.2.0+) to control the on-device media player — create playlists, insert image/video entries (quilt and RGBD), and drive playba
  name: Looking Glass Bridge REST API
  slug: looking-glass-bridge-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.lookingglassfactory.com/rss/
- group: company
  title: ''
  type: Website
  url: https://lookingglassfactory.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lookingglassfactory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lookingglassfactory.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lookingglassfactory.com/software/looking-glass-bridge-sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Looking-Glass
- group: company
  title: ''
  type: Blog
  url: https://blog.lookingglassfactory.com/
- group: operate
  title: ''
  type: Support
  url: https://lookingglassfactory.com/resources
- group: start
  title: ''
  type: SignUp
  url: https://blocks.glass
- group: build
  href: https://artifacts.apis.io/looking-glass-factory/packages/looking-glass-factory-packages.yml
  title: ''
  type: Packages
  url: packages/looking-glass-factory-packages.yml
- group: build
  href: https://artifacts.apis.io/looking-glass-factory/packages/looking-glass-factory-packages.yml
  title: ''
  type: SDKs
  url: packages/looking-glass-factory-packages.yml
- group: auth
  href: https://artifacts.apis.io/looking-glass-factory/authentication/looking-glass-factory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/looking-glass-factory-authentication.yml
- group: design
  href: https://artifacts.apis.io/looking-glass-factory/conventions/looking-glass-factory-conventions.yml
  title: ''
  type: Conventions
  url: conventions/looking-glass-factory-conventions.yml
- group: auth
  href: https://artifacts.apis.io/looking-glass-factory/security/looking-glass-factory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looking-glass-factory-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/looking-glass-factory/llms/looking-glass-factory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/looking-glass-factory-llms.txt
created: '2026-07-17'
description: 'Looking Glass Factory builds group-viewable 3D holographic (light field) displays that require no headset — the Looking Glass Go, Portrait, and the 16", 27", 32", 65" and 86" Light Field and Hololuminescent displays. Beyond hardware it ships a real developer surface: the Looking Glass Bridge runtime exposes a local HTTP REST API for driving the on-device media player, the hosted Blocks GraphQL API at blocks.glass lets apps upload and share holograms (quilt and RGBD images/videos), and official SDKs cover JavaScript/TypeScript (bridge.js, blocks.js, WebXR), Python (Bridge Python SDK), C/C++/C# (Core SDK), plus Unity and Unreal Engine plugins. It was surfaced as a portfolio company of Foundry Group and enriched from its public developer documentation, GitHub org, and package registries.'
image: https://cdn.prod.website-files.com/6287baba42d48260dec3a37a/69b0dd694c6b84f4eb5ae9da_HLD-7-image8.jpg
layout: provider
modified: '2026-10-06'
name: Looking Glass Factory
nav: Providers
network: true
overview: 'Looking Glass Factory is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Holographic Displays, 3D, and Light Field.


  Looking Glass Factory''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, authentication, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/looking-glass-factory/looking-glass-factory-2026-07-25T225518.png
security:
- kind: authentication
  name: Looking Glass Factory Authentication
  slug: looking-glass-factory-authentication
  summary_line: oauth2/none · 2 schemes
- kind: domain-security
  name: Looking Glass Factory Domain Security
  slug: looking-glass-factory-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: looking-glass-factory
tags:
- Company
- Hardware
- Holographic Displays
- 3D
- Light Field
- Developer Tools
- SDK
- GraphQL
- WebXR
- AR/VR
website: https://lookingglassfactory.com
---
