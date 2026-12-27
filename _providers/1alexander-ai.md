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
    idempotency: documented
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server for Watchfire by 1Alexander. Tools read saved AI answers, mentions, citations, visibility metrics, competitor gaps, GEO audits and recommendations, and mana
  name: Watchfire MCP Server
  slug: watchfire-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/1alexander-ai/rate-limits/1alexander-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1alexander-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1alexander-ai/plans/1alexander-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1alexander-ai-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/1alexander-ai/plans/1alexander-ai-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1alexander-ai-agency-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/1alexander-ai/conventions/1alexander-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/1alexander-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/1alexander-ai/conventions/1alexander-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1alexander-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/1alexander-ai/authentication/1alexander-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1alexander-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1alexander-ai/scopes/1alexander-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1alexander-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/1alexander-ai/conformance/1alexander-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1alexander-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1alexander-ai/llms/1alexander-ai-watchfire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1alexander-ai-watchfire-llms.txt
- group: agent
  href: https://artifacts.apis.io/1alexander-ai/llms/1alexander-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1alexander-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/1alexander-ai/well-known/1alexander-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1alexander-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/1alexander-ai/hosts/1alexander-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/1alexander-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/1alexander-ai/integrations/1alexander-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/1alexander-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/1alexander-ai/vendors/1alexander-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/1alexander-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://1alexander.ai/watchfire/app/login
- group: start
  title: ''
  type: SignUp
  url: https://1alexander.ai/watchfire/app/signup
- group: auth
  href: https://artifacts.apis.io/1alexander-ai/security/1alexander-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1alexander-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1alexander.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://1alexander.ai/watchfire/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://1alexander.ai/book-a-call
- group: commercial
  title: ''
  type: Pricing
  url: https://1alexander.ai/watchfire/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://1alexander.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://1alexander.ai/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1alexander-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1alexander.ai/watchfire/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1alexander.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1alexander.ai/watchfire/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1alexander.ai/privacy
- group: company
  title: ''
  type: About
  url: https://1alexander.ai/about
- group: agent
  title: ''
  type: LLMsTxt
  url: https://1alexander.ai/llms.txt
created: '2026-12-24'
description: Watchfire by 1Alexander is an AI visibility tracker from 1Alexander (operated by BriarBear Labs Inc.), an AI search and AI SEO (AEO/GEO) agency. Watchfire sends a brand's buyer questions to AI engines such as ChatGPT, Gemini, Perplexity, Google AI Overviews, Google AI Mode and Grok on a schedule, saves the answers, and reports brand mentions, citations, share of voice, competitor gaps and suggested next steps. A hosted remote MCP server (Streamable HTTP, OAuth 2.1 or 1at_ workspace API keys) lets assistants such as Claude, ChatGPT and Cursor read and manage saved workspace data.
image: https://1alexander.ai/assets/1alexander-og.jpg?v=portrait-1
layout: provider
mcp_servers:
- description: Remote MCP server at watchfire.to requiring OAuth; 59 tools listed.
  name: Watchfire by 1Alexander MCP server
  slug: watchfire-by-1alexander-mcp-server
modified: '2026-12-24'
name: Watchfire by 1Alexander
nav: Providers
network: true
overview: 'Watchfire by 1Alexander is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Visibility, Generative Engine Optimization, Answer Engine Optimization, and SEO.


  Watchfire by 1Alexander''s developer surface includes authentication, signup flow, documentation, getting-started guide, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Watchfire by 1Alexander Agency Plans Pricing
  plan_count: 2
  slug: 1alexander-ai-agency-plans-pricing
- name: Watchfire by 1Alexander Plans Pricing
  plan_count: 2
  slug: 1alexander-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Watchfire by 1Alexander Rate Limits
  slug: 1alexander-ai-rate-limits
scopes:
- name: Watchfire by 1Alexander Scopes
  scope_count: 3
  slug: 1alexander-ai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 31.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Watchfire by 1Alexander Authentication
  slug: 1alexander-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Watchfire by 1Alexander Domain Security
  slug: 1alexander-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 1alexander-ai
tags:
- Company
- AI Visibility
- Generative Engine Optimization
- Answer Engine Optimization
- SEO
- Brand Monitoring
- MCP
- Marketing Analytics
website: https://1alexander.ai/
---
