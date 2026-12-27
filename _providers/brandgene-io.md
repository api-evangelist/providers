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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP, OAuth 2.0 with PKCE) that exposes a BrandGene account to AI clients: read brand DNA, product, campaign context and a unified marketing brief, cre'
  name: BrandGene Context MCP
  slug: brandgene-context-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/brandgene-io/rate-limits/brandgene-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandgene-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandgene-io/plans/brandgene-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandgene-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brandgene-io/changelog/brandgene-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brandgene-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/brandgene-io/conventions/brandgene-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/brandgene-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/brandgene-io/conventions/brandgene-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandgene-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/brandgene-io/authentication/brandgene-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandgene-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandgene-io/scopes/brandgene-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandgene-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/brandgene-io/lifecycle/brandgene-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandgene-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brandgene-io/conformance/brandgene-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandgene-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brandgene-io/llms/brandgene-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandgene-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/brandgene-io/mcp/brandgene-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brandgene-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandgene-io/well-known/brandgene-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandgene-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/brandgene-io/hosts/brandgene-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brandgene-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brandgene-io/integrations/brandgene-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brandgene-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brandgene-io/vendors/brandgene-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brandgene-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brandgene-io/security/brandgene-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandgene-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brandgene.io/
- group: docs
  title: ''
  type: Documentation
  url: https://brandgene.io/brandgene-mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://brandgene.io/blog/getting-started
- group: company
  title: ''
  type: Blog
  url: https://brandgene.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://brandgene.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://brandgene.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://brandgene.io/pricing
- group: start
  title: ''
  type: Login
  url: https://brandgene.io/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brandgene.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brandgene.io/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://brandgene.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://brandgene.io/privacy
created: '2026-12-24'
description: BrandGene is an AI ad creative and product photography platform for e-commerce brands, DTC sellers and paid social buyers. It extracts Brand DNA (colors, visual style, tone) from a website, preserves real product packaging, and generates Meta, TikTok, Instagram and Google ad images and Veo video ads through chat. Its developer surface is BrandGene Context, a remote OAuth-protected MCP server that lets ChatGPT, Codex, Claude, Claude Code and Antigravity read and update saved brand, product and campaign context and generate on-brand ad images with BrandGene credits.
image: https://brandgene.io/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at brandgene.io requiring OAuth; 8 tools listed.
  name: BrandGene MCP Server
  slug: brandgene-context
modified: '2026-12-24'
name: BrandGene
nav: Providers
network: true
overview: 'BrandGene is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Artificial Intelligence, Image Generation, and E-Commerce.


  BrandGene''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, FAQ, and 21 more developer resources.'
plans:
- name: BrandGene Plans Pricing
  plan_count: 7
  slug: brandgene-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: BrandGene Rate Limits
  slug: brandgene-io-rate-limits
scopes:
- name: BrandGene Scopes
  scope_count: 3
  slug: brandgene-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 17.9
      score: 32.6
      weight: 0.15
    base: 34.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BrandGene Authentication
  slug: brandgene-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BrandGene Domain Security
  slug: brandgene-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brandgene-io
tags:
- Company
- Advertising
- Artificial Intelligence
- Image Generation
- E-Commerce
- Marketing
- MCP
- Brand Management
website: https://brandgene.io/
---
