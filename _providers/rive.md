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
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rive/security/rive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rive.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rive.app/docs
- group: docs
  title: ''
  type: Documentation
  url: https://rive.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rive.app/docs/runtimes
- group: start
  title: ''
  type: GettingStarted
  url: https://rive.app/docs/getting-started/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rive-app
- group: company
  title: ''
  type: Blog
  url: https://rive.app/blog
- group: operate
  title: ''
  type: Support
  url: https://community.rive.app/
- group: operate
  title: ''
  type: Community
  url: https://discord.com/invite/FGjmaTr
- group: other
  title: ''
  type: Marketplace
  url: https://rive.app/marketplace
- group: commercial
  title: ''
  type: Pricing
  url: https://rive.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://editor.rive.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rive.app/docs/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rive.app/docs/legal/privacy-policy
- group: build
  href: https://artifacts.apis.io/rive/packages/rive-packages.yml
  title: ''
  type: Packages
  url: packages/rive-packages.yml
- group: build
  href: https://artifacts.apis.io/rive/packages/rive-packages.yml
  title: ''
  type: SDKs
  url: packages/rive-packages.yml
- group: agent
  href: https://artifacts.apis.io/rive/llms/rive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rive/terms/rive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rive/privacy/rive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rive/eligibility/rive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rive/ai-preferences/rive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rive/data-license/rive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rive-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rive-app/skills
created: '2026-07-17'
description: Rive is an interactive design and animation platform and real-time graphics engine that lets designers, animators, and developers create, animate, and code interactive experiences in one place and ship them across every platform. Built around a State Machine design system and a GPU-accelerated vector renderer that draws at up to 120fps, Rive exports a single lightweight .riv file that is driven at runtime by open-source (MIT) native runtimes for Web, React, React Native, Flutter, iOS, Android, macOS, Unity, Unreal, and C++. Rive powers interactive UI, animation, and product experiences at companies including Spotify, Duolingo, Disney, and Google, reaching over 2 billion users. Rather than a hosted REST API, Rive's developer surface is its family of first-party runtime SDKs plus data binding, Luau scripting, and a CDN for share and embed hosting.
image: https://github.com/rive-app.png
layout: provider
modified: '2026-07-21'
name: Rive
nav: Providers
network: true
overview: 'Rive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Graphics, Animation, Design, and Interactive.


  Rive''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 17 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.24
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 57.4
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 25.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rive/rive-2026-09-02T153917.png
security:
- kind: domain-security
  name: Rive Domain Security
  slug: rive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rive
tags:
- Company
- Graphics
- Animation
- Design
- Interactive
- Runtime
- Vector Graphics
- Game Development
- Rendering
- SDK
- WebAssembly
- State Machine
website: https://rive.app
---
