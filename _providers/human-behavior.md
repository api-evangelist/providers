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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.humanbehavior.co/blog
- group: auth
  href: https://artifacts.apis.io/human-behavior/security/human-behavior-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/human-behavior-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humanbehavior.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.humanbehavior.co/docs/setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.humanbehavior.co/docs/setup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.humanbehavior.co/docs/setup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.humanbehavior.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.humanbehavior.co/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humanbehavior-gh
- group: operate
  title: ''
  type: Support
  url: mailto:team@humanbehavior.co
- group: build
  href: https://artifacts.apis.io/human-behavior/packages/human-behavior-packages.yml
  title: ''
  type: Packages
  url: packages/human-behavior-packages.yml
- group: build
  href: https://artifacts.apis.io/human-behavior/packages/human-behavior-packages.yml
  title: ''
  type: SDKs
  url: packages/human-behavior-packages.yml
- group: auth
  href: https://artifacts.apis.io/human-behavior/authentication/human-behavior-authentication.yml
  title: ''
  type: Authentication
  url: authentication/human-behavior-authentication.yml
- group: design
  href: https://artifacts.apis.io/human-behavior/conventions/human-behavior-conventions.yml
  title: ''
  type: Conventions
  url: conventions/human-behavior-conventions.yml
- group: agent
  href: https://artifacts.apis.io/human-behavior/llms/human-behavior-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/human-behavior-llms.txt
created: '2026-07-17'
description: Human Behavior Inc. is an AI-powered product analytics platform that uses autonomous agents to watch session replays, auto-instrument event tracking, map product workflows, and surface friction, bugs, and rage clicks without manual instrumentation. Developers integrate it with a first-party JavaScript session-recording SDK (humanbehavior-js) that initializes with an API key and streams events to the platform's ingestion endpoint, with framework guides for React, Next.js, Vue, Svelte, Angular, and more, plus optional PostHog ingestion. Backed by $5M from Y Combinator, Vercel, and General Catalyst.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/human-behavior.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.humanbehavior.co over HTTP.
  name: Human Behavior MCP Server
  slug: human-behavior
modified: '2026-10-06'
name: Human Behavior
nav: Providers
network: true
overview: 'Human Behavior is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Product Analytics, Session Replay, and Artificial Intelligence.


  Human Behavior''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, authentication, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 19.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 55.8
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/human-behavior/human-behavior-2026-07-25T221646.png
security:
- kind: authentication
  name: Human Behavior Authentication
  slug: human-behavior-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Human Behavior Domain Security
  slug: human-behavior-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: human-behavior
tags:
- Company
- Analytics
- Product Analytics
- Session Replay
- Artificial Intelligence
- Developer Tools
- SDK
website: https://www.humanbehavior.co
---
