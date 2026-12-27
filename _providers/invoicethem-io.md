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
  - scopes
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI agent read a user's profile, clients, invoices, summary and billing status, create and update clients and draft invoices, get a s
  name: InvoiceThem MCP Server
  slug: invoicethem-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/invoicethem-io/plans/invoicethem-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicethem-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/invoicethem-io/changelog/invoicethem-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/invoicethem-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/invoicethem-io/conventions/invoicethem-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/invoicethem-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/invoicethem-io/authentication/invoicethem-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invoicethem-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/invoicethem-io/scopes/invoicethem-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/invoicethem-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/invoicethem-io/lifecycle/invoicethem-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/invoicethem-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/invoicethem-io/conformance/invoicethem-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoicethem-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invoicethem-io/llms/invoicethem-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoicethem-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/invoicethem-io/well-known/invoicethem-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invoicethem-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/invoicethem-io/hosts/invoicethem-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/invoicethem-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/invoicethem-io/integrations/invoicethem-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/invoicethem-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/invoicethem-io/vendors/invoicethem-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/invoicethem-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/invoicethem-io/security/invoicethem-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicethem-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invoicethem.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://invoicethem.io/agents
- group: docs
  title: ''
  type: Documentation
  url: https://invoicethem.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://invoicethem.io/
- group: start
  title: ''
  type: SignUp
  url: https://invoicethem.io/register
- group: start
  title: ''
  type: Login
  url: https://invoicethem.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invoicethem.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invoicethem.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://invoicethem.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.invoicethem.io/mcp
  - status: 200
    url: https://invoicethem.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'InvoiceThem is an invoicing web app for freelancers, contractors and first-time business owners: create invoices with line items, tax and discounts, generate branded PDFs, email them to clients, share public invoice links, log payments and track overdue invoices. It runs a remote MCP server (Streamable HTTP) so AI agents such as Claude, ChatGPT and Cursor can manage clients and draft invoices in a user''s account, authenticated with OAuth or a personal API key, with sending gated on the user''s explicit approval.'
image: https://invoicethem.io/android-chrome-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.invoicethem.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: InvoiceThem MCP Server
  slug: io-invoicethem-invoicethem
modified: '2026-12-25'
name: InvoiceThem
nav: Providers
network: true
overview: 'InvoiceThem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invoicing, Freelancers, Billing, and Accounting.


  InvoiceThem''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, signup flow, and 16 more developer resources.'
plans:
- name: InvoiceThem Plans Pricing
  plan_count: 2
  slug: invoicethem-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: InvoiceThem Rate Limits
  slug: invoicethem-io-rate-limits
scopes:
- name: InvoiceThem Scopes
  scope_count: 4
  slug: invoicethem-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 28.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: InvoiceThem Authentication
  slug: invoicethem-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: InvoiceThem Domain Security
  slug: invoicethem-io-domain-security
  summary_line: TLSv1.3
slug: invoicethem-io
tags:
- Company
- Invoicing
- Freelancers
- Billing
- Accounting
- MCP
- AI Agents
website: https://invoicethem.io/
---
