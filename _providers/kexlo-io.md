---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    markdown_negotiation: true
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
  score: 27.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public, read-only Model Context Protocol server (Streamable HTTP, no account or key) that lets Claude, ChatGPT and other AI assistants look up Kexlo''s published all-in DDP shipping prices from China, '
  name: Kexlo Shipping Quotes MCP Server
  slug: kexlo-shipping-quotes-mcp
- description: 'Remote MCP server (Streamable HTTP) listed in Claude''s connector directory that lets Kexlo clients run their workspaces and actions from an AI assistant; clients connect with OAuth sign-in to a Kexlo '
  name: Kexlo MCP for Client Accounts
  slug: kexlo-client-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/kexlo-io/rate-limits/kexlo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kexlo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kexlo-io/plans/kexlo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kexlo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kexlo-io/conventions/kexlo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kexlo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kexlo-io/authentication/kexlo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kexlo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kexlo-io/scopes/kexlo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kexlo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/kexlo-io/lifecycle/kexlo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kexlo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kexlo-io/conformance/kexlo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kexlo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kexlo-io/llms/kexlo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kexlo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kexlo-io/mcp/kexlo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kexlo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kexlo-io/well-known/kexlo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kexlo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kexlo-io/hosts/kexlo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kexlo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/kexlo-io/integrations/kexlo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kexlo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kexlo-io/vendors/kexlo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kexlo-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://kexlo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kexlo.io/ai-assistants
- group: commercial
  title: ''
  type: Pricing
  url: https://kexlo.io/shipping/rates
- group: operate
  title: ''
  type: Support
  url: https://kexlo.io/contact
- group: start
  title: ''
  type: Login
  url: https://app.kexlo.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.kexlo.io/login?mode=create
- group: auth
  title: ''
  type: Security
  url: https://kexlo.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kexlo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kexlo.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kexlo/
- group: auth
  href: https://artifacts.apis.io/kexlo-io/security/kexlo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kexlo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kexlo-io/security/kexlo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kexlo-io-domain-security.yml
created: '2026-12-25'
description: 'Kexlo (formerly 24FulfillR) is a China-based supply-chain company and platform for ecommerce brands: it designs, sources, manufactures, stores and ships products from China to customers worldwide at one all-in DDP price per order, with duties, taxes, customs clearance, pick and pack and tracking included. Alongside its sourcing and fulfillment services it offers optional in-house software workspaces, AI employees, and Kexlo Shipping Quotes, a free, read-only public MCP server that lets Claude, ChatGPT and other AI assistants look up Kexlo''s published shipping prices, delivery estimates and destinations without an account.'
image: https://kexlo.io/landing/og/kexlo-og.png
json_schemas:
- name: Kexlo Io Mcp Tools List
  property_count: 0
  slug: kexlo-io-mcp-tools-list
layout: provider
mcp_servers:
- description: Kexlo's official public, read-only remote MCP server (Streamable HTTP, no account or key) for looking up its published all-in DDP shipping prices from China, delivery estimates, destinations, the Chin
  name: Kexlo Shipping Quotes MCP Server
  slug: kexlo-shipping-quotes-mcp-server
modified: '2026-12-25'
name: Kexlo
nav: Providers
network: true
overview: 'Kexlo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Fulfillment, Sourcing, and Logistics.


  Kexlo''s developer surface includes authentication, documentation, pricing, support, signup flow, and 20 more developer resources.'
plans:
- name: Kexlo Plans Pricing
  plan_count: 4
  slug: kexlo-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Kexlo Rate Limits
  slug: kexlo-io-rate-limits
scopes:
- name: Kexlo Scopes
  scope_count: 4
  slug: kexlo-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 33.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.4
    catalog_earned_first_party: 20.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kexlo Authentication
  slug: kexlo-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Kexlo Domain Security
  slug: kexlo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kexlo Vulnerability Disclosure
  slug: kexlo-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: kexlo-io
tags:
- Company
- Shipping
- Fulfillment
- Sourcing
- Logistics
- E-Commerce
- DDP
- China
- MCP
website: https://kexlo.io/
---
