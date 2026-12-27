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
- description: Remote Model Context Protocol server (Streamable HTTP, POST only) behind the Citemark connector for Claude. Anonymous tools check whether Claude recommends a product, list the products AI assistants r
  name: Citemark MCP Server
  slug: citemark-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/citemark-io/rate-limits/citemark-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citemark-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citemark-io/plans/citemark-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citemark-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/citemark-io/changelog/citemark-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/citemark-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/citemark-io/conventions/citemark-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/citemark-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/citemark-io/conventions/citemark-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citemark-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/citemark-io/authentication/citemark-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citemark-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/citemark-io/scopes/citemark-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/citemark-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/citemark-io/conformance/citemark-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citemark-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citemark-io/llms/citemark-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citemark-io-llms.txt
- group: build
  href: https://artifacts.apis.io/citemark-io/mcp/citemark-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/citemark-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/citemark-io/well-known/citemark-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citemark-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/citemark-io/hosts/citemark-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/citemark-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/citemark-io/integrations/citemark-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/citemark-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/citemark-io/vendors/citemark-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/citemark-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/citemark-io/security/citemark-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citemark-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citemark.io/
- group: docs
  title: ''
  type: Documentation
  url: https://citemark.io/claude-connector
- group: start
  title: ''
  type: GettingStarted
  url: https://citemark.io/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://citemark.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://citemark.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://citemark.io/pricing
- group: start
  title: ''
  type: Login
  url: https://citemark.io/login
- group: operate
  title: ''
  type: Support
  url: https://citemark.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citemark.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citemark.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://citemark.io/llms.txt
- group: other
  title: ''
  type: Subprocessors
  url: https://citemark.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://citemark.io/privacy
created: '2026-12-24'
description: 'Citemark is an AI search visibility tracker for SaaS founders, like an SEO rank tracker for AI answers: it asks ChatGPT, Gemini and Claude the questions buyers ask before choosing software and shows whether they recommend your product, who they name instead, and which pages they cite. It also publishes AI picks leaderboards per software category, free tools (AI visibility checker, AI crawler checker, llms.txt generator), a Chrome extension, and a remote MCP server (Citemark for Claude) at https://citemark.io/mcp with anonymous check tools and OAuth-gated tracking tools.'
image: https://citemark.io/opengraph-image?fc3d622f02c75523
layout: provider
mcp_servers:
- description: Remote MCP server at citemark.io over streamable HTTP requiring OAuth; 5 tools listed.
  name: Citemark MCP Server
  slug: citemark
modified: '2026-12-24'
name: Citemark
nav: Providers
network: true
overview: 'Citemark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Search Visibility, Generative Engine Optimization, SEO, Brand Monitoring, and MCP.


  Citemark''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: Citemark Plans Pricing
  plan_count: 3
  slug: citemark-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Citemark Rate Limits
  slug: citemark-io-rate-limits
scopes:
- name: Citemark Scopes
  scope_count: 2
  slug: citemark-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 34.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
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
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Citemark Authentication
  slug: citemark-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Citemark Domain Security
  slug: citemark-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: citemark-io
tags:
- AI Search Visibility
- Generative Engine Optimization
- SEO
- Brand Monitoring
- MCP
- Artificial Intelligence
- Marketing
- Software-as-a-Service
website: https://citemark.io/
---
