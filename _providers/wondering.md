---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that gives an AI assistant OAuth-scoped access to a learner''s Wondering account: reading the learning summary, activity, courses and lessons (read scope) and creat'
  name: Wondering MCP Server
  slug: wondering-mcp-server
artifact_total: 7
common:
- group: auth
  title: ''
  type: Security
  url: https://wondering.app/explore/category/security
- group: commercial
  title: ''
  type: Pricing
  url: https://wondering.app/learn/pricing-constitutions-writing-down-your-5fe2de496ff2f2e97d0d1d2d
- group: operate
  href: https://artifacts.apis.io/wondering/rate-limits/wondering-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wondering-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wondering/plans/wondering-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wondering-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wondering/conventions/wondering-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wondering-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wondering/authentication/wondering-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wondering-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wondering/scopes/wondering-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wondering-scopes.yml
- group: design
  href: https://artifacts.apis.io/wondering/conformance/wondering-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wondering-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wondering/llms/wondering-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wondering-llms.txt
- group: agent
  href: https://artifacts.apis.io/wondering/mcp/wondering-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wondering-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wondering/well-known/wondering-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wondering-well-known.yml
- group: other
  href: https://artifacts.apis.io/wondering/hosts/wondering-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wondering-hosts.yml
- group: build
  href: https://artifacts.apis.io/wondering/integrations/wondering-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wondering-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wondering/vendors/wondering-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wondering-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wondering/security/wondering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wondering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wondering.app
- group: docs
  title: ''
  type: Documentation
  url: https://wondering.app/docs
- group: company
  title: ''
  type: Blog
  url: https://wondering.app/blog
- group: operate
  title: ''
  type: Support
  url: https://wondering.app/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wondering.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wondering.app/privacy
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/app/id6754904253
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.wondering.app
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://wondering.app/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://wondering.app/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://wondering.app/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://wondering.app/mcp
  - status: 200
    url: https://wondering.app
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Wondering is an AI learning app for the web, iPhone and Android that turns any topic, link, PDF or set of notes into a personal course of 3-minute lessons you can read, listen to as a podcast or watch as a video, with practice questions, spaced review, daily streaks and an AI tutor. It also runs a remote MCP server, secured with OAuth, that lets assistants such as Claude, ChatGPT, Claude Code and Cursor read a learner's courses, lessons and activity and create courses or insert lessons.
image: https://wondering.app/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at wondering.app requiring OAuth; 6 tools listed.
  name: Wondering MCP
  slug: wondering-mcp
modified: '2026-12-24'
name: Wondering
nav: Providers
network: true
overview: 'Wondering is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personalized Learning, AI Tutor, Spaced Repetition, Education, and Microlearning.


  Wondering''s developer surface includes pricing, authentication, documentation, engineering blog, support, and 21 more developer resources.'
plans:
- name: Wondering Plans Pricing
  plan_count: 2
  slug: wondering-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Wondering Rate Limits
  slug: wondering-rate-limits
scopes:
- name: Wondering Scopes
  scope_count: 2
  slug: wondering-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 18.4
      score: 45.7
      weight: 0.15
    base: 29.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.92
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wondering Authentication
  slug: wondering-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wondering Domain Security
  slug: wondering-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wondering
tags:
- Personalized Learning
- AI Tutor
- Spaced Repetition
- Education
- Microlearning
- MCP
- Mobile App
website: https://wondering.app
---
