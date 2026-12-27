---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Every Noloco application ships with a dedicated GraphQL API that exposes CRUD access to the tables in that application. Operations are generated per-app from the application''s own tables: collection q'
  name: Noloco App GraphQL API
  slug: noloco-app-graphql-api
- description: Noloco publishes a remote Model Context Protocol (MCP) server at api.core.noloco.io/mcp over streamable HTTP, authenticated with OAuth 2.0 against Noloco's own authorization server. The server lets an
  name: Noloco MCP Server
  slug: noloco-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/noloco/plans/noloco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noloco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/noloco/changelog/noloco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/noloco-changelog.yml
- group: design
  href: https://artifacts.apis.io/noloco/conventions/noloco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noloco-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://noloco.io/security
- group: auth
  href: https://artifacts.apis.io/noloco/authentication/noloco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noloco-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noloco/scopes/noloco-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/noloco-scopes.yml
- group: operate
  href: https://artifacts.apis.io/noloco/lifecycle/noloco-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/noloco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/noloco/lifecycle/noloco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/noloco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/noloco/conformance/noloco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noloco-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noloco/llms/noloco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noloco-llms.txt
- group: agent
  href: https://artifacts.apis.io/noloco/well-known/noloco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noloco-well-known.yml
- group: other
  href: https://artifacts.apis.io/noloco/hosts/noloco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noloco-hosts.yml
- group: build
  href: https://artifacts.apis.io/noloco/integrations/noloco-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/noloco-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/noloco/vendors/noloco-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/noloco-vendors.yml
- group: build
  href: https://artifacts.apis.io/noloco/packages/noloco-packages.yml
  title: ''
  type: SDKs
  url: packages/noloco-packages.yml
- group: build
  href: https://artifacts.apis.io/noloco/packages/noloco-packages.yml
  title: ''
  type: Packages
  url: packages/noloco-packages.yml
- group: auth
  href: https://artifacts.apis.io/noloco/security/noloco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/noloco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/noloco/security/noloco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noloco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noloco.io
- group: docs
  title: ''
  type: Documentation
  url: https://guides.noloco.io/
- group: docs
  title: ''
  type: APIReference
  url: https://guides.noloco.io/api-documentation/api-overview
- group: company
  title: ''
  type: Blog
  url: https://noloco.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://noloco.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noloco.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noloco.io/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://noloco.io/security
- group: operate
  title: ''
  type: Support
  url: https://guides.noloco.io/settings/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/noloco-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.noloco.io/
- group: operate
  title: ''
  type: Community
  url: https://community.noloco.io/
- group: operate
  title: ''
  type: Changelog
  url: https://noloco.io/product-updates
created: '2026-12-23'
description: Noloco is an AI portal builder and no-code platform for teams running complex operations, letting businesses build client portals, internal tools, CRMs, project-management apps, back-office systems and agency operating systems on top of their existing data in Airtable, Google Sheets, SmartSuite, MySQL, PostgreSQL, Supabase, HubSpot, Stripe or Noloco Tables. Each Noloco application ships with a dedicated GraphQL API offering CRUD access to its tables, an MCP server for AI agents, and workflow, automation and permission tooling that Noloco describes as a single system for teams, clients and the AI agents that help run it.
image: https://noloco.io/og/home.png
layout: provider
mcp_servers:
- description: ''
  name: Noloco MCP Server
  slug: mcp
modified: '2026-12-24'
name: Noloco
nav: Providers
network: true
overview: 'Noloco is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, No-Code, Portal Builder, Client Portal, and Internal Tools.


  Noloco''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, support, and 24 more developer resources.'
plans:
- name: Noloco Plans Pricing
  plan_count: 3
  slug: noloco-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Noloco Rate Limits
  slug: noloco-rate-limits
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    base: 37.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Noloco Authentication
  slug: noloco-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Noloco Domain Security
  slug: noloco-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Noloco Trust Center
  slug: noloco-trust-center
  summary_line: SOC 2, ISO 27001
slug: noloco
tags:
- Company
- No-Code
- Portal Builder
- Client Portal
- Internal Tools
- GraphQL API
- Workflow Automation
- MCP Server
- CRM
website: https://noloco.io
---
