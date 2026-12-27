---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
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
    mcp_server: documented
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for AI assistants. Anonymous tools search the PocketCaddie golf drill library, return drill steps, diagnose ball flights and build timed practice plans; OAuth-prot
  name: PocketCaddie MCP Server
  slug: pocketcaddie-mcp-server
artifact_total: 7
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://pocketcaddie.io/drills/fix/setup-drift
- group: commercial
  href: https://artifacts.apis.io/pocketcaddie-io/plans/pocketcaddie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocketcaddie-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pocketcaddie-io/conventions/pocketcaddie-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pocketcaddie-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pocketcaddie-io/authentication/pocketcaddie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pocketcaddie-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pocketcaddie-io/scopes/pocketcaddie-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pocketcaddie-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pocketcaddie-io/conformance/pocketcaddie-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocketcaddie-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pocketcaddie-io/llms/pocketcaddie-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pocketcaddie-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pocketcaddie-io/well-known/pocketcaddie-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pocketcaddie-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pocketcaddie-io/hosts/pocketcaddie-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pocketcaddie-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pocketcaddie-io/integrations/pocketcaddie-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pocketcaddie-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pocketcaddie-io/vendors/pocketcaddie-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pocketcaddie-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pocketcaddie-io/security/pocketcaddie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketcaddie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pocketcaddie.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pocketcaddie.io/ai
- group: company
  title: ''
  type: Blog
  url: https://pocketcaddie.io/blog
- group: operate
  title: ''
  type: Support
  url: https://pocketcaddie.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pocketcaddie.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pocketcaddie.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pocketcaddie.io/language-kit
- group: company
  title: ''
  type: About
  url: https://pocketcaddie.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pocketcaddie.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://pocketcaddie.io/privacy
- group: company
  title: ''
  type: Partners
  url: https://pocketcaddie.io/coaches
created: '2026-12-25'
description: PocketCaddie, made by Pocketsports, Inc., is a no-video golf swing coach app for iOS and Android that analyzes swings using the motion sensors in the phone and watch a golfer already owns, giving Good, Close or Out feedback on every swing, AI Caddie coaching answers, Live Round course tracking and progress stats. It publishes a free drill library and a remote Model Context Protocol (MCP) server that lets ChatGPT, Claude and other AI assistants search drills, diagnose ball flights and build practice plans anonymously, with OAuth-protected tools for a linked golfer's sessions, rounds, goals and coach plans.
image: https://pocketcaddie.io/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at pocketcaddie.io over streamable HTTP; 11 tools listed.
  name: PocketCaddie MCP Server
  slug: pocketcaddie
modified: '2026-12-25'
name: PocketCaddie
nav: Providers
network: true
overview: 'PocketCaddie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Golf, Sports, Fitness, and Mobile App.


  PocketCaddie''s developer surface includes getting-started guide, authentication, documentation, engineering blog, support, pricing, and 17 more developer resources.'
plans:
- name: PocketCaddie Plans Pricing
  plan_count: 3
  slug: pocketcaddie-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: PocketCaddie Rate Limits
  slug: pocketcaddie-io-rate-limits
scopes:
- name: PocketCaddie Scopes
  scope_count: 1
  slug: pocketcaddie-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.96
      facet: regulatory
      mean: 17.9
      score: 37.6
      weight: 0.15
    base: 27.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PocketCaddie Authentication
  slug: pocketcaddie-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PocketCaddie Domain Security
  slug: pocketcaddie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pocketcaddie-io
tags:
- Company
- Golf
- Sports
- Fitness
- Mobile App
- Coaching
- MCP
- AI Assistant
website: https://pocketcaddie.io/
---
