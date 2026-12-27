---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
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
    consent_identity: signal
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
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets an AI assistant work inside a signed-in AutoCEO workspace: read confirmed business memory, strategy, website, CRM, invoices, orders, schedules and recept'
  name: AutoCEO MCP Server
  slug: autoceo-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/autoceo-io/plans/autoceo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoceo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autoceo-io/conventions/autoceo-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autoceo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/autoceo-io/conventions/autoceo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autoceo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autoceo-io/scopes/autoceo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autoceo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/autoceo-io/conformance/autoceo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autoceo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autoceo-io/llms/autoceo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoceo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/autoceo-io/well-known/autoceo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoceo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoceo-io/hosts/autoceo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autoceo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/autoceo-io/integrations/autoceo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/autoceo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autoceo-io/vendors/autoceo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autoceo-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://autoceo.io/
- group: auth
  href: https://artifacts.apis.io/autoceo-io/security/autoceo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoceo-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://autoceo.io/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://autoceo.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://autoceo.io/help
- group: start
  title: ''
  type: Login
  url: https://app.autoceo.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoceo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoceo.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://autoceo.io/privacy
created: '2026-12-24'
description: AutoCEO is a UK business-building platform from Axiom B2B Ltd in which five AI specialists, coordinated by "Rex", prepare and run website, brand, marketing, CRM, bookings, invoicing and customer-communications work for small businesses, with an AI Receptionist ("Alex") answering a business number. It exposes a remote Model Context Protocol server at https://autoceo.io/mcp, secured with OAuth 2.0 (PKCE, dynamic client registration), so Claude, ChatGPT, Cursor and Gemini can read business memory, draft content, inbox replies, quotes and invoices, and prepare bookings and Stripe Connect checkout links, with publish and send actions gated behind an explicit prepare/confirm step.
image: https://autoceo.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at autoceo.io over streamable HTTP requiring OAuth; 47 tools listed.
  name: AutoCEO MCP server
  slug: autoceo-mcp
modified: '2026-12-24'
name: AutoCEO
nav: Providers
network: true
overview: 'AutoCEO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Small Business, Business Automation, and CRM.


  AutoCEO''s developer surface includes documentation, pricing, support, and 16 more developer resources.'
plans:
- name: AutoCEO Plans Pricing
  plan_count: 4
  slug: autoceo-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: AutoCEO Rate Limits
  slug: autoceo-io-rate-limits
scopes:
- name: AutoCEO Scopes
  scope_count: 2
  slug: autoceo-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.8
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
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: uk-gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AutoCEO Authentication
  slug: autoceo-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AutoCEO Domain Security
  slug: autoceo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autoceo-io
tags:
- Company
- AI Agents
- Small Business
- Business Automation
- CRM
- MCP
- Marketing
- Booking
- Invoicing
website: https://autoceo.io/
---
