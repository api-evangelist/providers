---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    mcp_registry_listing: hosted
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server that lets Claude, ChatGPT, Claude Code and Cursor read a team's sites, prospects, outreach queue, won links, rank impact and link balance, and draft pitches, add cont
  name: Link Prospector MCP Server
  slug: link-prospector-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/linkprospector-io/plans/linkprospector-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkprospector-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/linkprospector-io/authentication/linkprospector-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkprospector-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/linkprospector-io/mcp/linkprospector-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkprospector-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/linkprospector-io/hosts/linkprospector-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linkprospector-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/linkprospector-io/integrations/linkprospector-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linkprospector-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/linkprospector-io/security/linkprospector-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkprospector-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkprospector.io/
- group: docs
  title: ''
  type: Documentation
  url: https://linkprospector.io/ai-connections
- group: commercial
  title: ''
  type: Pricing
  url: https://linkprospector.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkprospector.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkprospector.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://linkprospector.io/privacy
created: '2026-12-25'
description: Link Prospector is link building software from Exquisite Media Ltd (UK) for business owners doing their own SEO and for the freelancers and agencies doing it for clients. It finds sites worth asking for a link (sites ranking for your keywords, page-one roundups, sites linking to competitors, unlinked mentions and broken links), drafts outreach pitches, checks won links weekly and reports the ranking movement behind them. Its programmatic surface is a remote MCP server for Claude, ChatGPT, Claude Code and Cursor, listed in the official MCP Registry.
layout: provider
mcp_servers:
- description: Remote MCP server at linkprospector.io over streamable HTTP requiring OAuth; 17 tools listed.
  name: Link Prospector MCP Server
  slug: io-linkprospector-link-prospector
modified: '2026-12-25'
name: Link Prospector
nav: Providers
network: true
overview: 'Link Prospector is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Link Building, Outreach, and Marketing.


  Link Prospector''s developer surface includes authentication, documentation, pricing, and 9 more developer resources.'
plans:
- name: Link Prospector Plans Pricing
  plan_count: 5
  slug: linkprospector-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Link Prospector Rate Limits
  slug: linkprospector-io-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Link Prospector Authentication
  slug: linkprospector-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Link Prospector Domain Security
  slug: linkprospector-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linkprospector-io
tags:
- Company
- SEO
- Link Building
- Outreach
- Marketing
- MCP
- AI Agents
website: https://linkprospector.io/
---
