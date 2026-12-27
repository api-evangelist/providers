---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    cli: half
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The HTTP API at api.vrchat.cloud/api/1 that backs the VRChat client and the vrchat.com website — authentication, users, friends, worlds, avatars, instances, groups, files and notifications. VRChat ope
  name: VRChat Web API
  slug: vrchat-web-api
- description: The VRChat Package Manager repository API — machine-readable VPM listing documents served over HTTP that enumerate every first-party VRChat SDK package (Base, Worlds, Avatars, Package Resolver) and th
  name: VRChat Package Manager (VPM) Listing API
  slug: vrchat-vpm
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/vrchat/security/vrchat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vrchat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hello.vrchat.com/
- group: other
  title: ''
  type: Application
  url: https://vrchat.com/home
- group: start
  title: ''
  type: DeveloperPortal
  url: https://creators.vrchat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vrchat.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://creators.vrchat.com/sdk/
- group: company
  title: ''
  type: Blog
  url: https://hello.vrchat.com/blog
- group: operate
  title: ''
  type: Support
  url: https://ask.vrchat.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vrchat-community
- group: start
  title: ''
  type: SignUp
  url: https://vrchat.com/home/register
- group: start
  title: ''
  type: Login
  url: https://vrchat.com/home/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hello.vrchat.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hello.vrchat.com/privacy
- group: docs
  title: ''
  type: CreatorGuidelines
  url: https://hello.vrchat.com/creator-guidelines
- group: docs
  title: ''
  type: CommunityGuidelines
  url: https://hello.vrchat.com/community-guidelines
- group: other
  title: ''
  type: FeatureRequests
  url: https://feedback.vrchat.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vrchat.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.vrchat.com/docs/recent-releases
- group: agent
  href: https://artifacts.apis.io/vrchat/llms/vrchat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vrchat-llms.txt
- group: build
  href: https://artifacts.apis.io/vrchat/packages/vrchat-packages.yml
  title: ''
  type: Packages
  url: packages/vrchat-packages.yml
- group: build
  href: https://artifacts.apis.io/vrchat/packages/vrchat-packages.yml
  title: ''
  type: SDKs
  url: packages/vrchat-packages.yml
- group: build
  href: https://artifacts.apis.io/vrchat/cli/vrchat-cli.yml
  title: ''
  type: CLI
  url: cli/vrchat-cli.yml
- group: start
  href: https://artifacts.apis.io/vrchat/sandbox/vrchat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vrchat-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vrchat/conventions/vrchat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vrchat-conventions.yml
- group: design
  href: https://artifacts.apis.io/vrchat/lifecycle/vrchat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vrchat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vrchat/conformance/vrchat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vrchat-conformance.yml
- group: operate
  href: https://artifacts.apis.io/vrchat/changelog/vrchat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vrchat-changelog.yml
- group: other
  href: https://artifacts.apis.io/vrchat/privacy/vrchat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vrchat-privacy-policy.yml
created: '2026-08-05'
description: 'VRChat is a social virtual-reality platform where users create avatars and worlds in Unity with the first-party VRChat SDK (Worlds, Avatars, Udon and UdonSharp), publish them through the VRChat Package Manager, and meet inside a persistent multi-user universe playable on PC VR, standalone headsets and desktop. VRChat operates a live web API at api.vrchat.cloud that powers its own client and website, but it explicitly does not document, version, or support that API for public use: its Creator Guidelines state endpoints may be added, removed, or changed with no warning. The machine-readable surface VRChat does publish is the creator toolchain — the VPM package listings at packages.vrchat.com, the vpm CLI on NuGet, the OSC and OSCQuery interfaces for external avatar and input control, an llms.txt documentation index, and a public Statuspage.'
image: https://static1.squarespace.com/static/5f0770791aaf57311515b23d/t/6508c787b8ced41ca3404f36/1718212268632/VRC_Logo.png?format=1500w
layout: provider
modified: '2026-08-05'
name: VRChat
nav: Providers
network: true
overview: 'VRChat is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Social Network, Gaming, and Metaverse.


  VRChat''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, changelog, CLI, and 21 more developer resources.'
random_paper: 8
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 32.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vrchat/vrchat-2026-09-02T170305.png
security:
- kind: domain-security
  name: VRChat Domain Security
  slug: vrchat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vrchat
tags:
- Company
- Virtual Reality
- Social Network
- Gaming
- Metaverse
- Avatars
- Unity
- Creator Economy
- User Generated Content
- OSC
website: https://hello.vrchat.com/
---
