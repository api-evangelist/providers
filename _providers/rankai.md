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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public, read-only endpoints that return a RankAI project''s published articles as data so a site built in code (Next.js, React, plain HTML) can fetch and render them: a paged list of published articles'
  name: RankAI Articles API
  slug: articles-api
- description: Remote Model Context Protocol server advertised by RankAI's OAuth protected-resource metadata at https://rankai.ai/.well-known/oauth-protected-resource. It requires an OAuth 2.0 authorization-code (PK
  name: RankAI MCP Server
  slug: mcp-server
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/rankai/mcp/rankai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rankai-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/rankai/plans/rankai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rankai/changelog/rankai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rankai-changelog.yml
- group: design
  href: https://artifacts.apis.io/rankai/conventions/rankai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rankai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rankai/authentication/rankai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rankai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rankai/scopes/rankai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rankai-scopes.yml
- group: design
  href: https://artifacts.apis.io/rankai/lifecycle/rankai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rankai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/rankai/llms/rankai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankai-llms.txt
- group: other
  href: https://artifacts.apis.io/rankai/a2a/rankai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rankai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rankai/well-known/rankai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankai/hosts/rankai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rankai-hosts.yml
- group: build
  href: https://artifacts.apis.io/rankai/integrations/rankai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rankai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rankai/vendors/rankai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rankai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://rankai.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rankai.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rankai.ai/settings/integrations/custom-site
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rankai.ai/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.rankai.ai/support/contact
- group: company
  title: ''
  type: Blog
  url: https://rankai.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.rankai.ai/settings/plan-and-billing/compare-plans
- group: start
  title: ''
  type: SignUp
  url: https://rankai.ai/signin?signup_intent=self-serve
- group: start
  title: ''
  type: Login
  url: https://rankai.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankai.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankai.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.rankai.ai/reference/changelog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/104784125
- group: other
  title: ''
  type: X
  url: https://x.com/rankai_ai
- group: auth
  href: https://artifacts.apis.io/rankai/security/rankai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rankai.ai/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.rankai.ai/mcp
  - status: 401
    url: https://rankai.ai/api/mcp
  - status: 200
    url: https://rankai.ai/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'RankAI (LineUpp, Corp. d/b/a RankAI) is a Y Combinator-backed AI-native agency for organic growth: it autonomously handles SEO and Generative Engine Optimization (GEO) end to end -- keyword research, article and landing-page creation, technical SEO fixes, content rewrites and AI-search visibility tracking across ChatGPT, Google AI Overviews and Gemini. For developers it publishes a public, read-only Articles API that custom-built sites use to fetch published articles as data, and it advertises an OAuth-protected remote MCP server.'
image: https://rankai.ai/_website/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at rankai.ai requiring OAuth.
  name: RankAI MCP Server
  slug: rankai-mcp-server
modified: '2026-12-23'
name: RankAI
nav: Providers
network: true
overview: 'RankAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Generative Engine Optimization, AI Search, and Content Automation.


  RankAI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 22 more developer resources.'
plans:
- name: RankAI Plans Pricing
  plan_count: 4
  slug: rankai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: RankAI Rate Limits
  slug: rankai-rate-limits
scopes:
- name: RankAI Scopes
  scope_count: 3
  slug: rankai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 31.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RankAI Authentication
  slug: rankai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RankAI Domain Security
  slug: rankai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rankai
tags:
- Company
- SEO
- Generative Engine Optimization
- AI Search
- Content Automation
- Marketing
- Content Management
website: https://rankai.ai/
---
