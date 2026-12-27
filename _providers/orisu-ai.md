---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Orisu provides a visual AI agent workspace with nodes for image, video, text, and audio generation. Documentation is hosted on Mintlify at docs.orisu.ai.
  name: Orisu API
  slug: orisu-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/orisu-ai/plans/orisu-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orisu-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orisu-ai/changelog/orisu-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orisu-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/orisu-ai/authentication/orisu-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orisu-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/orisu-ai/llms/orisu-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orisu-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/orisu-ai/a2a/orisu-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/orisu-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/orisu-ai/well-known/orisu-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orisu-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/orisu-ai/hosts/orisu-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orisu-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/orisu-ai/vendors/orisu-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orisu-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orisu.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orisu.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://orisu.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.orisu.ai/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.orisu.ai/changelog/overview
- group: company
  title: ''
  type: Blog
  url: https://orisu.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orisu.ai/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orisu.ai/
- group: auth
  href: https://artifacts.apis.io/orisu-ai/security/orisu-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orisu-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orisu.ai/
coverage:
  checked: '2026-11-20'
  detail: Docs are hosted on Mintlify and provide no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://docs.orisu.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Orisu provides AI-powered advertising creative tools that generate product ads with UGC actors, scenes, hooks and templates. It supports localization into 78 languages, enabling brands to quickly produce on‑brand video and image ads at scale. Users can build a workflow once and rerun it across their product catalog, with a free starter option.
image: https://orisu.ai/lp-impossible/hero-poster-v2.jpg
layout: provider
modified: '2026-11-20'
name: Orisu
nav: Providers
network: true
overview: 'Orisu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Advertising, Creative, Marketing, and Video.


  Orisu''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Orisu Plans Pricing
  plan_count: 4
  slug: orisu-ai-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 27.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orisu Authentication
  slug: orisu-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Orisu Domain Security
  slug: orisu-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orisu-ai
tags:
- Artificial Intelligence
- Advertising
- Creative
- Marketing
- Video
website: https://orisu.ai/
---
