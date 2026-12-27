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
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 34.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Configo REST API (v1, versioned in the URL path, OAuth 2.0 bearer tokens with per-resource scopes) covering projects, members, funnels, orders, contacts, companies, tasks, reports, materials, configur
  name: Configo API
  slug: configo-org-api
- description: Remote MCP server that lets an AI assistant read projects and orders, build and test-calculate configurators and run reports in a Configo account, authorized with OAuth (documented at configo.org/docs
  name: Configo MCP Server
  slug: configo-org-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/configo-org/rate-limits/configo-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/configo-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/configo-org/plans/configo-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/configo-org-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/configo-org/changelog/configo-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/configo-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/configo-org/conventions/configo-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/configo-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/configo-org/authentication/configo-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/configo-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/configo-org/scopes/configo-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/configo-org-scopes.yml
- group: design
  href: https://artifacts.apis.io/configo-org/lifecycle/configo-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/configo-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/configo-org/errors/configo-org-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/configo-org-error-codes.yml
- group: design
  href: https://artifacts.apis.io/configo-org/errors/configo-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/configo-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/configo-org/conformance/configo-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/configo-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/configo-org/llms/configo-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/configo-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/configo-org/mcp/configo-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/configo-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/configo-org/well-known/configo-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/configo-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/configo-org/hosts/configo-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/configo-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/configo-org/integrations/configo-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/configo-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/configo-org/vendors/configo-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/configo-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/configo-org/security/configo-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/configo-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://configo.org/
- group: docs
  title: ''
  type: Documentation
  url: https://configo.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://configo.org/docs/dev/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://configo.org/docs/introduction
- group: operate
  title: ''
  type: Support
  url: https://configo.org/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://configo.org/pricing
- group: start
  title: ''
  type: SignUp
  url: https://configo.org/register
- group: start
  title: ''
  type: Login
  url: https://configo.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://configo.org/docs/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://configo.org/docs/legal/privacy
- group: company
  title: ''
  type: About
  url: https://configo.org/about
- group: commercial
  href: https://artifacts.apis.io/configo-org/terms/configo-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/configo-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/configo-org/privacy/configo-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/configo-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/configo-org/eligibility/configo-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/configo-org-eligibility.yml
created: '2026-11-04'
description: Configo (configo.org) is a no-code CPQ / product configurator builder for manufacturers and workshops selling made-to-order products such as doors, blinds and screens. It turns a price list and production rules into an online price calculator that produces an instant price, bill of materials and quote, with built-in CRM, warehouse/stock (WMS), an embeddable widget, a documented developer API with OAuth, and an MCP server for AI assistants.
image: https://configo.org/preview.webp?title=Configo
layout: provider
mcp_servers:
- description: Configo's hosted MCP server, which lets an AI assistant (e.g. Claude) work with configurators in your Configo account. Per the docs, it can list projects and materials, create and update materials, cr
  name: Configo MCP Server
  slug: configo-mcp-server
modified: '2026-11-04'
name: Configo
nav: Providers
network: true
overview: 'Configo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CPQ, Product Configurator, Manufacturing, and Pricing.


  Configo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 24 more developer resources.'
plans:
- name: Configo Plans Pricing
  plan_count: 3
  slug: configo-org-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Configo Rate Limits
  slug: configo-org-rate-limits
scopes:
- name: Configo Scopes
  scope_count: 17
  slug: configo-org-scopes
  summary_line: 17 scopes
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 38.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Configo Authentication
  slug: configo-org-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Configo Domain Security
  slug: configo-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: configo-org
tags:
- Company
- CPQ
- Product Configurator
- Manufacturing
- Pricing
- CRM
- Inventory
- MCP
website: https://configo.org/
---
