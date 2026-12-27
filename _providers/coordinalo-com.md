---
access_model:
  confidence: medium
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
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    idempotency: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Coordínalo''s agent-facing API, served as a stateless streamable-HTTP MCP server (serverInfo coordinalo 4.1.0) at coordinalo.com/api/mcp. The developer page describes free, self-service API keys and a '
  name: Coordínalo MCP API
  slug: coordinalo-mcp-api
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/coordinalo-com/integrations/coordinalo-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coordinalo-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/coordinalo-com/rate-limits/coordinalo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coordinalo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coordinalo-com/plans/coordinalo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coordinalo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coordinalo-com/conventions/coordinalo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coordinalo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/coordinalo-com/conventions/coordinalo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coordinalo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coordinalo-com/authentication/coordinalo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coordinalo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/coordinalo-com/conformance/coordinalo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coordinalo-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/coordinalo-com/a2a/coordinalo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coordinalo-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/coordinalo-com/mcp/coordinalo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coordinalo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/coordinalo-com/hosts/coordinalo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coordinalo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coordinalo-com/vendors/coordinalo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coordinalo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coordinalo-com/security/coordinalo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coordinalo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coordinalo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coordinalo.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://coordinalo.com/docs
- group: start
  title: ''
  type: SignUp
  url: https://coordinalo.com/signup
- group: start
  title: ''
  type: Login
  url: https://coordinalo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coordinalo.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coordinalo.com/privacidad
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/rMTdJPRAqz
- group: commercial
  href: https://artifacts.apis.io/coordinalo-com/terms/coordinalo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coordinalo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coordinalo-com/privacy/coordinalo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coordinalo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coordinalo-com/eligibility/coordinalo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coordinalo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coordinalo-com/ai-preferences/coordinalo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coordinalo-com-ai-preferences.yml
created: '2026-11-04'
description: Coordínalo is a practice-management SaaS from Santiago, Chile (developed by Grupo Digitalo) for health and professional practices that work by sessions, such as kinesiology, dental, psychology and multi-professional clinics. It brings agenda/booking, clients, payments, services and revenue sharing between professionals into one flow, with a public bookable agenda, and is built on the Servicialo open protocol. Its developer page offers free API keys, an MCP server for connecting AI agents (Claude, Cursor, Windsurf; listed on Smithery) to manage services, scheduling and payments, plus API and CRM capabilities. Pricing starts from 5 UF per month.
image: https://coordinalo.com/logo-icon.svg
json_schemas:
- name: Coordinalo Com Mcp Tools List
  property_count: 0
  slug: coordinalo-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Official remote MCP server for Coordínalo, the Chilean practice-management SaaS by Grupo Digitalo. The developer page (coordinalo.com/developers) advertises an MCP connection for any AI agent (Claude,
  name: Coordínalo MCP Server
  slug: coord-nalo-mcp-server
modified: '2026-11-04'
name: Coordínalo
nav: Providers
network: true
overview: 'Coordínalo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Practice Management, Healthcare, Scheduling, and Booking.


  Coordínalo''s developer surface includes authentication, documentation, signup flow, support, and 20 more developer resources.'
plans:
- name: Coordínalo Plans Pricing
  plan_count: 4
  slug: coordinalo-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Coordínalo Rate Limits
  slug: coordinalo-com-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.4
    catalog_earned_first_party: 12.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 8.6
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coordínalo Authentication
  slug: coordinalo-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Coordínalo Domain Security
  slug: coordinalo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coordinalo-com
tags:
- Company
- Practice Management
- Healthcare
- Scheduling
- Booking
- Payments
- MCP
- Chile
website: https://coordinalo.com/
---
