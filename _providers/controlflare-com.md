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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 sign-in with Cloudflare) on the same origin as the Controlflare dashboard. Its 12 documented tools (4 destructive) let an AI agent read estimated Cloudfla
  name: Controlflare MCP Server
  slug: controlflare-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/controlflare-com/plans/controlflare-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/controlflare-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/controlflare-com/changelog/controlflare-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/controlflare-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/controlflare-com/conventions/controlflare-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/controlflare-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/controlflare-com/authentication/controlflare-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/controlflare-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/controlflare-com/lifecycle/controlflare-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/controlflare-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/controlflare-com/conformance/controlflare-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/controlflare-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/controlflare-com/mcp/controlflare-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/controlflare-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/controlflare-com/well-known/controlflare-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/controlflare-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/controlflare-com/hosts/controlflare-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/controlflare-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/controlflare-com/integrations/controlflare-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/controlflare-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/controlflare-com/vendors/controlflare-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/controlflare-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/controlflare-com/packages/controlflare-com-packages.yml
  title: ''
  type: SDKs
  url: packages/controlflare-com-packages.yml
- group: build
  href: https://artifacts.apis.io/controlflare-com/packages/controlflare-com-packages.yml
  title: ''
  type: Packages
  url: packages/controlflare-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/controlflare-com/security/controlflare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/controlflare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://controlflare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://controlflare.com/agents/
- group: commercial
  title: ''
  type: Pricing
  url: https://controlflare.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.controlflare.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Controlflare
- group: commercial
  title: ''
  type: TermsOfService
  url: https://controlflare.com/terms/
- group: commercial
  href: https://artifacts.apis.io/controlflare-com/terms/controlflare-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/controlflare-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/controlflare-com/eligibility/controlflare-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/controlflare-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/controlflare-com/data-license/controlflare-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/controlflare-com-data-license.yml
created: '2026-11-04'
description: 'Controlflare is an independent tool (not affiliated with Cloudflare) that puts a hard monthly budget cap on Cloudflare Workers accounts. It deploys an open-source cost agent into the customer''s own Cloudflare account, estimates monthly spend every 5 minutes across Workers, D1, R2, KV and Durable Object requests from usage analytics and published prices, and pauses Workers when the estimate crosses the cap. It offers a dashboard and a remote MCP server (Streamable HTTP at app.controlflare.com/mcp, OAuth 2.1 via Cloudflare, 12 documented tools) so AI agents can read spend, set caps and pause or resume Workers. Pricing: 30 days free, then $1 a month.'
image: https://controlflare.com/favicon.svg
layout: provider
mcp_servers:
- description: Official hosted remote MCP server from Controlflare (an independent tool, not affiliated with Cloudflare). It lets an AI agent read estimated Cloudflare Workers spend, set or clear a hard monthly budg
  name: Controlflare MCP Server
  slug: controlflare-mcp-server
modified: '2026-11-04'
name: Controlflare
nav: Providers
network: true
overview: 'Controlflare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloudflare, Cloudflare Workers, Cost Management, and Budget Caps.


  Controlflare''s developer surface includes changelog, authentication, documentation, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Controlflare Plans Pricing
  plan_count: 1
  slug: controlflare-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Controlflare Rate Limits
  slug: controlflare-com-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 24.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Controlflare Authentication
  slug: controlflare-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Controlflare Domain Security
  slug: controlflare-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: controlflare-com
tags:
- Company
- Cloudflare
- Cloudflare Workers
- Cost Management
- Budget Caps
- FinOps
- MCP
- Serverless
website: https://controlflare.com/
---
