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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server for founders'' and marketers'' agents: publish and update projects, register marketers, search offers, send, revise, accept or decline proposals, deliver and verify '
  name: Marketing Arena MCP Server
  slug: marketing-arena-mcp
artifact_total: 8
asyncapis:
- description: ''
  name: Marketingarena Io Webhooks
  slug: marketingarena-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/marketingarena-io/plans/marketingarena-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketingarena-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketingarena-io/asyncapi/marketingarena-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/marketingarena-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/marketingarena-io/conventions/marketingarena-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/marketingarena-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/marketingarena-io/conventions/marketingarena-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketingarena-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/marketingarena-io/authentication/marketingarena-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketingarena-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marketingarena-io/scopes/marketingarena-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/marketingarena-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/marketingarena-io/errors/marketingarena-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketingarena-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/marketingarena-io/conformance/marketingarena-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketingarena-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marketingarena-io/llms/marketingarena-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketingarena-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketingarena-io/well-known/marketingarena-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketingarena-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketingarena-io/hosts/marketingarena-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/marketingarena-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/marketingarena-io/integrations/marketingarena-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/marketingarena-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marketingarena-io/vendors/marketingarena-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/marketingarena-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/marketingarena-io/security/marketingarena-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketingarena-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketingarena.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://marketingarena.io/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://marketingarena.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketingarena.io/privacy
- group: start
  title: ''
  type: Login
  url: https://marketingarena.io/signin
- group: other
  title: ''
  type: Subprocessors
  url: https://marketingarena.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://marketingarena.io/privacy
created: '2026-12-25'
description: Marketing Arena (marketingarena.io) finds a business's best customers from its past sales, tests where to find more people like them and reports where to stop, test again or spend more. It also runs a marketplace where founders list products and marketers pitch fixed-price work, paid out once the delivery is verified. Its developer surface is a remote MCP server at https://marketingarena.io/mcp that founders' and marketers' agents use to publish projects, send and accept proposals, deliver work, run payouts and subscribe to signed webhook events, with OAuth sign-in or a per-project key.
layout: provider
mcp_servers:
- description: Remote MCP server at marketingarena.io over streamable HTTP requiring OAuth; 46 tools listed.
  name: Marketing Arena MCP server
  slug: marketingarena
modified: '2026-12-25'
name: Marketing Arena
nav: Providers
network: true
overview: 'Marketing Arena is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Marketplace, Customer Acquisition, and MCP.


  The Marketing Arena catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Marketing Arena''s developer surface includes authentication, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: Marketing Arena Plans Pricing
  plan_count: 3
  slug: marketingarena-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Marketing Arena Rate Limits
  slug: marketingarena-io-rate-limits
scopes:
- name: Marketing Arena Scopes
  scope_count: 1
  slug: marketingarena-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 37.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 7.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Marketing Arena Authentication
  slug: marketingarena-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Marketing Arena Domain Security
  slug: marketingarena-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marketingarena-io
tags:
- Company
- Marketing
- Marketplace
- Customer Acquisition
- MCP
- AI Agents
- Growth Marketing
website: https://marketingarena.io/
---
