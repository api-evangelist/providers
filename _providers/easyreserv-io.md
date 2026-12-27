---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server (Streamable HTTP, JSON-RPC 2.0) for finding and booking EasyReserv partner venues: search places, read place details with menus or services and prices, check free times, book as a gu'
  name: EasyReserv Booking MCP
  slug: easyreserv-booking-mcp
- description: Read-only MCP connector that lets a venue link Claude, ChatGPT, Codex or another MCP-compatible assistant to its EasyOS data (sales, products, bookings, stock, suppliers, timesheets, Z reports, custom
  name: EasyOS ERP MCP Connector
  slug: easyos-erp-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/easyreserv-io/plans/easyreserv-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easyreserv-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/easyreserv-io/conventions/easyreserv-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/easyreserv-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/easyreserv-io/authentication/easyreserv-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easyreserv-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/easyreserv-io/scopes/easyreserv-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/easyreserv-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/easyreserv-io/conformance/easyreserv-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easyreserv-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easyreserv-io/llms/easyreserv-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyreserv-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/easyreserv-io/llms/easyreserv-io-easyos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyreserv-io-easyos-llms.txt
- group: agent
  href: https://artifacts.apis.io/easyreserv-io/mcp/easyreserv-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/easyreserv-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/easyreserv-io/well-known/easyreserv-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easyreserv-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/easyreserv-io/hosts/easyreserv-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/easyreserv-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/easyreserv-io/integrations/easyreserv-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/easyreserv-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/easyreserv-io/vendors/easyreserv-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/easyreserv-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/easyreserv-io/security/easyreserv-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyreserv-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easyreserv.io/
- group: docs
  title: ''
  type: Documentation
  url: https://easyreserv.io/llms.txt
- group: start
  title: ''
  type: Login
  url: https://app.easyreserv.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://business.easyreserv.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://easyreserv.io/en/blog
- group: operate
  title: ''
  type: Support
  url: https://easyreserv.io/en/faq
- group: operate
  title: ''
  type: Contact
  url: https://easyreserv.io/en/contact
- group: company
  title: ''
  type: About
  url: https://easyreserv.io/en/about-easyreserv-booking-platform-moldova
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.easyreserv.io/en/policies#terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://business.easyreserv.io/en/policies#privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/easyreserv
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://business.easyreserv.io/en/policies#privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://business.easyreserv.io/en/policies#privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://business.easyreserv.io/en/policies#sub-processors
created: '2026-12-24'
description: EasyReserv (EasyReserv SRL, Chișinău, Moldova) runs easyreserv.io, a free online booking platform for restaurants, cafes, beauty salons, sports courts, clinics, hotels, car services and car washes, and EasyOS (business.easyreserv.io), a cloud ERP, CRM, BI and fiscal POS for the venues themselves. For agents it publishes a remote MCP server at api.easyreserv.io/b2c/mcp, listed in the official MCP registry, that searches venues, checks availability and books as a guest without an account, with OAuth for account-bound bookings and cancellations, plus a read-only, OAuth-protected EasyOS ERP MCP connector for Claude, ChatGPT and Codex.
image: https://easyreserv.io/og-b2c.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.easyreserv.io requiring OAuth; 8 tools listed.
  name: EasyReserv MCP servers
  slug: easyreserv
modified: '2026-12-25'
name: EasyReserv
nav: Providers
network: true
overview: 'EasyReserv is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reservations, Booking, Restaurant, and Hospitality.


  EasyReserv''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: EasyReserv Plans Pricing
  plan_count: 10
  slug: easyreserv-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: EasyReserv Rate Limits
  slug: easyreserv-io-rate-limits
scopes:
- name: EasyReserv Scopes
  scope_count: 2
  slug: easyreserv-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EasyReserv Authentication
  slug: easyreserv-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: EasyReserv Domain Security
  slug: easyreserv-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: easyreserv-io
tags:
- Company
- Reservations
- Booking
- Restaurant
- Hospitality
- MCP
- ERP
- Point-of-Sale
- Moldova
website: https://easyreserv.io/
---
