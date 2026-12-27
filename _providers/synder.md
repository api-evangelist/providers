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
  - rate-limits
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
    mcp_registry_listing: listed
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote Model Context Protocol server that lets AI assistants such as Claude, ChatGPT, Claude Code and Cursor work inside a Synder account on the user''s behalf: account health checks, sync review and f'
  name: Synder MCP Server
  slug: synder-mcp-server
- description: Synder API offering for pulling orders and transaction data from multiple sales and payment sources into one feed (CommerceAPI) and for pushing transactions into Synder from unsupported platforms (Tra
  name: Synder CommerceAPI / Transactions API
  slug: synder-commerce-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/synder/mcp/synder-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synder-mcp.yml
- group: operate
  href: https://artifacts.apis.io/synder/rate-limits/synder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/synder/plans/synder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synder-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/synder/conventions/synder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synder-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.synder.com/
- group: auth
  href: https://artifacts.apis.io/synder/authentication/synder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/synder/scopes/synder-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/synder-scopes.yml
- group: design
  href: https://artifacts.apis.io/synder/lifecycle/synder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synder-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/synder/llms/synder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synder-llms.txt
- group: agent
  href: https://artifacts.apis.io/synder/well-known/synder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synder-well-known.yml
- group: other
  href: https://artifacts.apis.io/synder/hosts/synder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synder-hosts.yml
- group: build
  href: https://artifacts.apis.io/synder/integrations/synder-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/synder-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/synder/vendors/synder-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synder-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://synder.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://synder.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synder.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synder.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://synder.com/help/
- group: company
  title: ''
  type: Blog
  url: https://synder.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://go.synder.com/signup?product=ALL
- group: start
  title: ''
  type: Login
  url: https://go.synder.com/auth
- group: operate
  title: ''
  type: StatusPage
  url: https://status.synder.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.synder.com/
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.synder.com/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://synder.com/privacy/
- group: build
  title: ''
  type: Integrations
  url: https://synder.com/integrations/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/SynderApp/
- group: auth
  href: https://artifacts.apis.io/synder/security/synder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/synder-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/synder/security/synder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synder-domain-security.yml
created: '2026-12-23'
description: Synder is accounting automation software that syncs sales, fees, refunds, taxes and payouts from ecommerce platforms, marketplaces and payment processors into QuickBooks Online, QuickBooks Desktop, Xero, Sage Intacct, Oracle NetSuite and other ledgers, then reconciles them. Products include Synder Sync, Synder RevRec and Synder Insights. For developers and agents it runs a remote MCP server (OAuth or personal access token) and offers a Transactions API / CommerceAPI on higher plans, whose developer documentation sits behind a Cloudflare Access login. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/622efc5ff4a0f4c4a8b262d5/68e794c67d3a56dbd7fa7a91_og%20synder%20brand.jpg
layout: provider
mcp_servers:
- description: 'Synder operates an official remote MCP server at https://mcp.synder.com/mcp. Chat clients such as Claude and ChatGPT connect with OAuth (sign in to Synder and choose an access level); developer tools '
  name: Synder
  slug: synder
modified: '2026-12-24'
name: Synder
nav: Providers
network: true
overview: 'Synder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Bookkeeping, E-Commerce, and Reconciliation.


  Synder''s developer surface includes authentication, pricing, support, engineering blog, signup flow, and 24 more developer resources.'
plans:
- name: Synder Plans Pricing
  plan_count: 5
  slug: synder-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Synder Rate Limits
  slug: synder-rate-limits
scopes:
- name: Synder Scopes
  scope_count: 3
  slug: synder-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 33.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Synder Authentication
  slug: synder-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Synder Domain Security
  slug: synder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Synder Trust Center
  slug: synder-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I, PCI DSS SAQ A (Attestation of Compliance)
slug: synder
tags:
- Company
- Accounting
- Bookkeeping
- E-Commerce
- Reconciliation
- Revenue Recognition
- MCP
- Fintech
website: https://synder.com/
---
