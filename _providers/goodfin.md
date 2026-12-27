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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Goodfin's AI-assistant connector, documented at goodfin.com/mcp, lets Claude or ChatGPT answer questions about open Goodfin deals, a member's portfolio, upcoming events and what other members think, u
  name: Goodfin MCP Connector
  slug: goodfin-mcp-connector
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/goodfin/vendors/goodfin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodfin-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/goodfin/plans/goodfin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodfin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goodfin/conventions/goodfin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goodfin-conventions.yml
- group: auth
  href: https://artifacts.apis.io/goodfin/authentication/goodfin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodfin-authentication.yml
- group: agent
  href: https://artifacts.apis.io/goodfin/llms/goodfin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodfin-llms.txt
- group: build
  href: https://artifacts.apis.io/goodfin/mcp/goodfin-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/goodfin-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/goodfin/mcp/goodfin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goodfin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/goodfin/well-known/goodfin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodfin-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodfin/hosts/goodfin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodfin-hosts.yml
- group: build
  href: https://artifacts.apis.io/goodfin/integrations/goodfin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/goodfin-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/goodfin/security/goodfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodfin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodfin.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.goodfin.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.goodfin.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodfin.com/membership
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodfin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodfin.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getgoodfin/
- group: other
  title: ''
  type: Email
  url: mailto:hello@goodfin.com
coverage:
  checked: '2026-12-16'
  detail: Goodfin's only machine surface is a Claude/ChatGPT MCP connector documented at www.goodfin.com/mcp as available only to accredited members signing in with their Goodfin login; the page publishes no server URL, tools or contract, its Claude directory listing (claude.com/marketplace/connectors/goodfin) answers 404 publicly, and no OpenAPI/AsyncAPI/GraphQL was found on www, app, blog, events or the Goodfin GitHub org.
  evidence:
  - status: 200
    url: https://www.goodfin.com/mcp
  - status: 200
    url: https://www.goodfin.com/llms.txt
  - status: 200
    url: https://www.goodfin.com/
  - status: 200
    url: https://www.goodfin.com/membership
  - status: 200
    url: https://www.goodfin.com/newsroom
  - status: 200
    url: https://www.goodfin.com/terms
  - status: 200
    url: https://www.goodfin.com/privacy-policy
  - status: 200
    url: https://blog.goodfin.com/
  - status: 200
    url: https://www.linkedin.com/company/getgoodfin/
  - status: 404
    url: https://events.goodfin.com/
  reason: auth-required
  state: gated
created: '2026-12-16'
description: Goodfin is an agentic AI wealth platform for investing in generational private companies. Its AI platform, GO, helps accredited and sophisticated investors research, curate and build institutional-grade portfolios of pre-IPO investments across AI, space and defense, alongside curated private market deals, tiered annual memberships, investor community events and the Goodfin Index blog. Goodfin has announced a Model Context Protocol (MCP) integration that brings its private market deals and research into AI assistants such as Claude. Backed by Y Combinator.
image: https://framerusercontent.com/images/qtBoeq9ra2MVskQmIgyYOrIzJGw.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.goodfin.com over streamable HTTP requiring OAuth; 5 tools listed.
  name: Goodfin MCP Connector
  slug: goodfin
modified: '2026-12-16'
name: Goodfin
nav: Providers
network: true
overview: 'Goodfin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Private Markets, Pre-IPO Investing, and Artificial Intelligence.


  Goodfin''s developer surface includes authentication, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Goodfin Plans Pricing
  plan_count: 3
  slug: goodfin-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Goodfin Rate Limits
  slug: goodfin-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 21.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.65
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Goodfin Authentication
  slug: goodfin-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Goodfin Domain Security
  slug: goodfin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: goodfin
tags:
- Company
- Wealth Management
- Private Markets
- Pre-IPO Investing
- Artificial Intelligence
- Fintech
- MCP
website: https://www.goodfin.com/
---
