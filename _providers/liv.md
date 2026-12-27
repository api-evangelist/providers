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
  band: agent-aware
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
    error_semantics: documented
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
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://liv.tv
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liv.tv
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.liv.tv
- group: docs
  title: ''
  type: APIReference
  url: https://docs.liv.tv/api-reference/unity/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.liv.tv/unity/quickstart
- group: company
  title: ''
  type: Blog
  url: https://liv.tv/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/liv
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LIV
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.liv.tv/dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liv.tv/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liv.tv/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liv.tv
- group: agent
  href: https://artifacts.apis.io/liv/llms/liv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liv-llms.txt
- group: agent
  href: https://artifacts.apis.io/liv/well-known/liv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liv-well-known.yml
- group: build
  href: https://artifacts.apis.io/liv/packages/liv-packages.yml
  title: ''
  type: Packages
  url: packages/liv-packages.yml
- group: build
  href: https://artifacts.apis.io/liv/packages/liv-packages.yml
  title: ''
  type: SDKs
  url: packages/liv-packages.yml
- group: auth
  href: https://artifacts.apis.io/liv/authentication/liv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liv-authentication.yml
- group: design
  href: https://artifacts.apis.io/liv/errors/liv-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/liv-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/liv/changelog/liv-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/liv-changelog.yml
- group: design
  href: https://artifacts.apis.io/liv/lifecycle/liv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liv-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/liv/security/liv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liv-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/liv/terms/liv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liv/privacy/liv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liv/eligibility/liv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liv-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/liv/data-license/liv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liv-data-license.yml
created: '2026-07-17'
description: LIV is an XR video capture and live-streaming platform whose flagship product, the LIV Camera Kit (LCK), is a game-engine SDK for Unity and Unreal Engine. It lets extended-reality apps on Meta Quest and PCVR embed user-spawnable in-game cameras for recording video, capturing screenshots, and live streaming to YouTube, Twitch, and custom RTMP endpoints - with no external capture hardware or software. An official Meta Quest partner, LIV ships first-party Unity and Unreal SDKs, a Developer Dashboard for SDK downloads and Tracking IDs, a LIV Hub device-login flow for streaming and subscriptions, and a desktop LIV App URI/command API for mixed-reality capture. The SDK is free for developers and is used by apps serving millions of monthly active users.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liv.png
layout: provider
modified: '2026-07-20'
name: LIV
nav: Providers
network: true
overview: 'LIV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Extended Reality, Virtual Reality, Mixed Reality, and Video Capture.


  LIV''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 18 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 30.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.52
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 30.5
  provenance: null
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
screenshot: https://apis.io/screenshots/liv/liv-2026-07-25T225347.png
security:
- kind: authentication
  name: LIV Authentication
  slug: liv-authentication
  summary_line: tracking-id/device-login · 2 schemes
- kind: domain-security
  name: LIV Domain Security
  slug: liv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liv
tags:
- Company
- Extended Reality
- Virtual Reality
- Mixed Reality
- Video Capture
- Live Streaming
- Game Engine SDK
- Unity
- Unreal Engine
- Meta Quest
website: https://liv.tv
---
