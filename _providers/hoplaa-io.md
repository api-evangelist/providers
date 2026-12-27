---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    markdown_negotiation: true
    mcp_registry_listing: na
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
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) that lets an AI assistant read a Hoplaa household''s weekly menus, recipes and shopping list. Access is OAuth 2.0 protected: the endpoint advertises RFC 9728 protect'
  name: Hoplaa MCP Server
  slug: hoplaa-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/hoplaa-io/plans/hoplaa-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hoplaa-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hoplaa-io/conventions/hoplaa-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hoplaa-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hoplaa-io/authentication/hoplaa-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hoplaa-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hoplaa-io/scopes/hoplaa-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hoplaa-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/hoplaa-io/conformance/hoplaa-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hoplaa-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hoplaa-io/llms/hoplaa-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoplaa-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hoplaa-io/well-known/hoplaa-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoplaa-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoplaa-io/hosts/hoplaa-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hoplaa-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hoplaa-io/integrations/hoplaa-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hoplaa-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hoplaa-io/vendors/hoplaa-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hoplaa-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://hoplaa.io/
- group: auth
  href: https://artifacts.apis.io/hoplaa-io/security/hoplaa-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoplaa-io-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://hoplaa.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hoplaa.io/pricing.md
- group: start
  title: ''
  type: SignUp
  url: https://hoplaa.io/achat
- group: start
  title: ''
  type: Login
  url: https://hoplaa.io/connexion
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hoplaa.io/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hoplaa.io/confidentialite
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hoplaa.io/confidentialite
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://hoplaa.io/mcp
  - status: 200
    url: https://hoplaa.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Hoplaa is a Belgian weekly menu planner, independent of supermarkets, published by ALTARIS SComm (Hoeilaart, Belgium). It composes the household's meals for the week, places them in the family calendar and fills the online basket at Collect&Go, Delhaize, Carrefour Drive or eFarmz through a Chrome or Edge extension; the user reviews and pays at the retailer. Available in French and Dutch, and usable from AI assistants through an OAuth-protected remote MCP server listed in the official MCP Registry.
image: https://hoplaa.io/__l5e/og-image/K640gKAEfNaeLRXRKn0jERicx-j2U6q9lLp1dtmEn-g/lovp_1hpc6pkacn92k9pnvw0hy54jvm/5bb85587676d8dfe7e67099c618ea8e5_1797368399932.png
layout: provider
mcp_servers:
- description: 'Belgian weekly meal planner (FR/NL): read your household menus, recipes and shopping list.'
  name: Hoplaa MCP Server
  slug: io-hoplaa-hoplaa
modified: '2026-12-25'
name: Hoplaa
nav: Providers
network: true
overview: 'Hoplaa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meal Planning, Groceries, Food, and Consumer.


  Hoplaa''s developer surface includes authentication, engineering blog, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Hoplaa Plans Pricing
  plan_count: 2
  slug: hoplaa-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Hoplaa Rate Limits
  slug: hoplaa-io-rate-limits
scopes:
- name: Hoplaa Scopes
  scope_count: 5
  slug: hoplaa-io-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 23.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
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
  name: Hoplaa Authentication
  slug: hoplaa-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hoplaa Domain Security
  slug: hoplaa-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hoplaa-io
tags:
- Company
- Meal Planning
- Groceries
- Food
- Consumer
- MCP
- Belgium
website: https://hoplaa.io/
---
