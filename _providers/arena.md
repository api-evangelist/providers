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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'Arena''s REST Platform API (V3) for programmatically managing engagement resources — Liveblog, Live Chat, Analytics, Account, Stream, Users, Moderation, Polls, and Q&A — mirroring the Arena Dashboard. '
  name: Arena Platform API
  slug: arena-platform-api
artifact_total: 4
asyncapis:
- description: ''
  name: Arena Webhooks
  slug: arena-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://arena.im/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.arena.im/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.arena.im/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.arena.im/
- group: operate
  title: ''
  type: Support
  url: https://help.arena.im/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.arena.im/
- group: company
  title: ''
  type: Blog
  url: https://arena.im/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://arena.im/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.arena.im/auth/create
- group: start
  title: ''
  type: Login
  url: https://app.arena.im/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arena.im/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arena.im/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stationfy
- group: build
  href: https://artifacts.apis.io/arena/packages/arena-packages.yml
  title: ''
  type: Packages
  url: packages/arena-packages.yml
- group: build
  href: https://artifacts.apis.io/arena/packages/arena-packages.yml
  title: ''
  type: SDKs
  url: packages/arena-packages.yml
- group: auth
  href: https://artifacts.apis.io/arena/authentication/arena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arena-authentication.yml
- group: design
  href: https://artifacts.apis.io/arena/components/arena-components.yml
  title: ''
  type: Components
  url: components/arena-components.yml
- group: design
  href: https://artifacts.apis.io/arena/conventions/arena-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arena-conventions.yml
- group: design
  href: https://artifacts.apis.io/arena/asyncapi/arena-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arena-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/arena/security/arena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arena-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/arena/llms/arena-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arena-llms.txt
- group: commercial
  href: https://artifacts.apis.io/arena/terms/arena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arena-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arena/privacy/arena-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arena-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arena/eligibility/arena-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arena-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arena/data-license/arena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arena-data-license.yml
created: '2026-07-17'
description: Arena is an AI-powered audience engagement platform that lets publishers, media companies, and brands build first-party communities directly on their own websites and apps. Its products include Live Chat, Live Blog, Comments, Polls, and Q&A, plus moderation, analytics, and monetization tooling designed to increase traffic, boost engagement, generate leads, and monetize audiences. Developers integrate through the Arena Platform API (V3) and official JavaScript, Android, and iOS SDKs, authenticating with a site API key or a JWT that also powers Single Sign-On for Live Chat and Live Blog. Arena is a developer-tools / audience-engagement company backed by CRV, Felicis, Lightspeed Venture Partners, and Techstars.
image: https://dashboard-sandbox.arena.im/js/imgs/arena-logo-purple.png
layout: provider
modified: '2026-07-18'
name: Arena
nav: Providers
network: true
overview: 'Arena is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Audience Engagement, Live Chat, and Live Blog.


  The Arena catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Arena''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 18 more developer resources.'
random_paper: 25
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 38.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 52.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 38.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arena/arena-2026-07-25T201123.png
security:
- kind: authentication
  name: Arena Authentication
  slug: arena-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Arena Domain Security
  slug: arena-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arena
tags:
- Company
- Developer Tools
- Audience Engagement
- Live Chat
- Live Blog
- Comments
- Community
- Real-Time
- Moderation
- Media
website: https://arena.im/
---
