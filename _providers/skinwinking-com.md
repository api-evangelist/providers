---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server advertised in the official MCP Registry as com.skinwinking/agent-tollgate (latest version 1.4.1: "128 x402 pay-per-call tools. Crypto, swaps, web, AI. Pay USDC per re'
  name: Agent Tollgate MCP Server
  slug: agent-tollgate-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/skinwinking-com/plans/skinwinking-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skinwinking-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/skinwinking-com/mcp/skinwinking-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skinwinking-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/skinwinking-com/hosts/skinwinking-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skinwinking-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/skinwinking-com/integrations/skinwinking-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skinwinking-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skinwinking-com/vendors/skinwinking-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skinwinking-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skinwinking-com/security/skinwinking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skinwinking-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skinwinking.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skinwinking.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skinwinking.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SkinWinKing
created: '2026-11-30'
description: SkinWinKing Studio is a web studio based in Dalmatia, Croatia that turns ordinary listing photos of villas, boats, yachts, wedding venues and excursions into 'living' 3D websites with direct bookings, multilingual pages (HR, EN, DE, ES, FR, IT), calendar synchronisation through channel managers, and no portal commission on direct reservations, offering a free 48-hour demo. The skinwinking.com domain is also the namespace of the com.skinwinking/agent-tollgate entry in the official MCP Registry, which describes a remote MCP server at https://skinwinking.com/mcp offering x402 pay-per-call tools (USDC per request) for agents covering crypto data, token audits, swap routes, web/DNS checks, documents and AI text and images; the GitHub repository it cites was not found.
image: https://skinwinking.com/assets/img/shot-vila.jpg
layout: provider
mcp_servers:
- description: Remote streamable-HTTP MCP server advertised by SkinWinKing in the official MCP Registry as com.skinwinking/agent-tollgate. Latest registry version 1.4.1 (published 2026-10-30, isLatest true) describe
  name: Agent Tollgate MCP Server
  slug: agent-tollgate-mcp-server
modified: '2026-11-30'
name: SkinWinKing Studio
nav: Providers
network: true
overview: SkinWinKing Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Design, Hospitality, Vacation Rentals, and Direct Booking.
plans:
- name: SkinWinKing Studio Plans Pricing
  plan_count: 4
  slug: skinwinking-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: SkinWinKing Studio Rate Limits
  slug: skinwinking-com-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 15.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SkinWinKing Studio Domain Security
  slug: skinwinking-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: skinwinking-com
tags:
- Company
- Web Design
- Hospitality
- Vacation Rentals
- Direct Booking
- Croatia
- MCP
- x402
- AI Agents
website: https://skinwinking.com/
---
