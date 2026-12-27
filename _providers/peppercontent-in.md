---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for Pepper. Once a workspace owner enables MCP access, an AI assistant such as Claude can read brand visibility, share of voice, average position, competitor bench
  name: Pepper MCP Server
  slug: pepper-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/peppercontent-in/mcp/peppercontent-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/peppercontent-in-mcp.yml
- group: operate
  href: https://artifacts.apis.io/peppercontent-in/rate-limits/peppercontent-in-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peppercontent-in-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/peppercontent-in/changelog/peppercontent-in-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/peppercontent-in-changelog.yml
- group: design
  href: https://artifacts.apis.io/peppercontent-in/conventions/peppercontent-in-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peppercontent-in-conventions.yml
- group: auth
  href: https://artifacts.apis.io/peppercontent-in/authentication/peppercontent-in-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peppercontent-in-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peppercontent-in/scopes/peppercontent-in-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peppercontent-in-scopes.yml
- group: agent
  href: https://artifacts.apis.io/peppercontent-in/llms/peppercontent-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peppercontent-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/peppercontent-in/well-known/peppercontent-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peppercontent-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/peppercontent-in/hosts/peppercontent-in-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peppercontent-in-hosts.yml
- group: build
  href: https://artifacts.apis.io/peppercontent-in/integrations/peppercontent-in-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/peppercontent-in-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/peppercontent-in/vendors/peppercontent-in-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peppercontent-in-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peppercontent-in/security/peppercontent-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peppercontent-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pepper.inc/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.pepper.inc/help
- group: operate
  title: ''
  type: Support
  url: https://platform.pepper.inc/help
- group: start
  title: ''
  type: Login
  url: https://platform.pepper.inc/signin
- group: company
  title: ''
  type: Blog
  url: https://www.pepper.inc/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.pepper.inc/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pepper.inc/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pepper.inc/terms
- group: company
  title: ''
  type: Careers
  url: https://www.pepper.inc/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.pepper.inc/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pepperinc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Pepper_Content
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Pepper_Content
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pepper.inc/privacy
created: '2026-12-23'
description: Pepper (formerly Pepper Content, peppercontent.in now redirects to pepper.inc) is an organic growth company that helps brands get found on Google and recommended by AI assistants such as ChatGPT, Gemini, Claude, Perplexity, Copilot and Google AI Overviews. It pairs a dedicated team of strategists, writers and digital PR specialists with Agent Atlas, its GEO platform for AI visibility tracking, competitor benchmarking, sentiment and AI workflows. Pepper exposes no public REST API; its machine surface is a read-only, OAuth-protected remote MCP server that lets Claude and other assistants read workspace GEO data.
image: https://cdn.prod.website-files.com/6a8d17fd5eb53e75cd607d03/6ae86283e48c6c4c206d9eb9_Pepper_Opengraph_image.png
layout: provider
mcp_servers:
- description: Remote MCP server at hub.peppercontent.io over HTTP requiring OAuth.
  name: Pepper
  slug: pepper
modified: '2026-12-23'
name: Pepper
nav: Providers
network: true
overview: 'Pepper is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Marketing, SEO, Generative Engine Optimization, and AI Search.


  Pepper''s developer surface includes changelog, authentication, documentation, support, engineering blog, YouTube channel, and 20 more developer resources.'
plans:
- name: Pepper Plans Pricing
  plan_count: 0
  slug: peppercontent-in-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Pepper Rate Limits
  slug: peppercontent-in-rate-limits
scopes:
- name: Pepper Scopes
  scope_count: 2
  slug: peppercontent-in-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 23.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pepper Authentication
  slug: peppercontent-in-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pepper Domain Security
  slug: peppercontent-in-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: peppercontent-in
tags:
- Company
- Content Marketing
- SEO
- Generative Engine Optimization
- AI Search
- Marketing Analytics
- MCP
website: https://www.pepper.inc/
---
