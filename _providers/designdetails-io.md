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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 8.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP, POST) that lets AI assistants search real website sections, read their measured design evidence, view screenshots, build page recipes and manage '
  name: Design Details MCP
  slug: design-details-mcp
- description: Read-only HTTP endpoint documented in llms.txt that returns a DESIGN.md design reference (markdown, schema "Design Details DESIGN.md v3.2") for a captured website, with values measured from computed C
  name: Design Details DESIGN.md
  slug: design-md
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/designdetails-io/rate-limits/designdetails-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/designdetails-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/designdetails-io/plans/designdetails-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/designdetails-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/designdetails-io/conventions/designdetails-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/designdetails-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/designdetails-io/authentication/designdetails-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/designdetails-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/designdetails-io/llms/designdetails-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/designdetails-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/designdetails-io/mcp/designdetails-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/designdetails-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/designdetails-io/hosts/designdetails-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/designdetails-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/designdetails-io/vendors/designdetails-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/designdetails-io-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://designdetails.io/section-types/team
- group: auth
  href: https://artifacts.apis.io/designdetails-io/security/designdetails-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/designdetails-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://designdetails.io/
- group: docs
  title: ''
  type: Documentation
  url: https://designdetails.io/mcp
- group: company
  title: ''
  type: About
  url: https://designdetails.io/info
- group: commercial
  title: ''
  type: Pricing
  url: https://designdetails.io/pricing
- group: start
  title: ''
  type: Login
  url: https://designdetails.io/signin
- group: operate
  title: ''
  type: Support
  url: https://designdetails.io/feedback
- group: commercial
  title: ''
  type: TermsOfService
  url: https://designdetails.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://designdetails.io/privacy
- group: company
  title: ''
  type: PressKit
  url: https://designdetails.io/presskit
- group: other
  title: ''
  type: RSSFeed
  url: https://designdetails.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/designdetails-io
- group: other
  title: ''
  type: X
  url: https://x.com/DesignDetailsIO
- group: other
  title: ''
  type: Email
  url: mailto:hello@designdetails.io
created: '2026-12-24'
description: 'Design Details (designdetails.io) is a hand-picked library of website design inspiration taken from real, live sites: full-page captures, individual sections (heroes, navbars, features, CTAs, footers, testimonials), scroll and motion recordings, and the fonts and colours measured from each page, browsable by category and collection. It also offers a remote Design Details MCP server that lets AI assistants such as Claude, ChatGPT and Cursor search real sections, view their screenshots and build from their measured layouts. Access is free with a sign-in key.'
examples:
- key_count: 3
  name: Design Details Mcp Get Usage Response
  slug: designdetails-io-mcp-get-usage-response
- key_count: 3
  name: Design Details Mcp Tools List Response
  slug: designdetails-io-mcp-tools-list-response
image: https://designdetails.io/DD-logo@4x.png
layout: provider
mcp_servers:
- description: Remote MCP server at designdetails.io requiring an API key; 13 tools listed.
  name: Design Details MCP Server
  slug: design-details-mcp-server
modified: '2026-12-24'
name: Design Details
nav: Providers
network: true
overview: 'Design Details is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Design, Design Inspiration, Typography, and UI Components.


  Design Details'' developer surface includes authentication, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: Design Details Plans Pricing
  plan_count: 2
  slug: designdetails-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Design Details Rate Limits
  slug: designdetails-io-rate-limits
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Design Details Authentication
  slug: designdetails-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Design Details Domain Security
  slug: designdetails-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: designdetails-io
tags:
- Company
- Web Design
- Design Inspiration
- Typography
- UI Components
- MCP
- Artificial Intelligence
website: https://designdetails.io/
---
