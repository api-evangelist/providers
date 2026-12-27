---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Erebor's developer API for programmatic access to banking, money-movement, and stablecoin operations. The gateway at api.erebor.bank authenticates requests with an API key and returns a structured JSO
  name: Erebor API
  slug: erebor-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/erebor/mcp/erebor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/erebor-mcp.yml
- group: other
  href: https://artifacts.apis.io/erebor/hosts/erebor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/erebor-hosts.yml
- group: build
  href: https://artifacts.apis.io/erebor/integrations/erebor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/erebor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/erebor/vendors/erebor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/erebor-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://erebor.bank/blog/
- group: auth
  href: https://artifacts.apis.io/erebor/security/erebor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erebor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erebor.bank
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.erebor.bank
- group: docs
  title: ''
  type: Documentation
  url: https://docs.erebor.bank
- group: docs
  title: ''
  type: APIReference
  url: https://docs.erebor.bank
- group: start
  title: ''
  type: SignUp
  url: https://erebor.bank
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erebor.bank/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://erebor.bank/pricing
- group: operate
  title: ''
  type: Support
  url: https://erebor.bank/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erebor.bank/privacy
- group: auth
  href: https://artifacts.apis.io/erebor/authentication/erebor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/erebor-authentication.yml
- group: design
  href: https://artifacts.apis.io/erebor/errors/erebor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/erebor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/erebor/conventions/erebor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/erebor-conventions.yml
- group: start
  href: https://artifacts.apis.io/erebor/sandbox/erebor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/erebor-sandbox.yml
- group: design
  href: https://artifacts.apis.io/erebor/conformance/erebor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/erebor-conformance.yml
coverage:
  checked: '2026-12-09'
  detail: Main site returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://erebor.bank
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Erebor is a digital-first, FDIC-insured national bank built for the innovation economy — technology startups, cryptocurrency and stablecoin businesses, and AI and defense companies that traditional banks have historically underserved. Co-founded by Palmer Luckey (Anduril) and Joe Lonsdale (8VC) and backed by Founders Fund, Lux Capital, Haun Ventures, and 8VC, Erebor received OCC preliminary conditional approval in October 2025, FDIC deposit-insurance approval in December 2025, and launched in February 2026. It offers deposit accounts, wires and money movement, and stablecoin operations. Erebor exposes a developer API at api.erebor.bank secured with API keys, an Auth0-authenticated developer dashboard at developer.erebor.bank, and Fern-based developer documentation at docs.erebor.bank. The public developer docs are login-gated, so the machine-readable surface captured here is limited to what is observable without credentials.
image: https://erebor.bank/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.erebor.bank over HTTP.
  name: Erebor MCP Server
  slug: erebor
modified: '2026-10-06'
name: Erebor
nav: Providers
network: true
overview: 'Erebor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Digital Bank, and Stablecoins.


  Erebor''s developer surface includes engineering blog, documentation, API reference, signup flow, pricing, support, authentication, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 20.4
      score: 10.5
      weight: 0.15
    base: 16.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/erebor/erebor-2026-07-25T213607.png
security:
- kind: authentication
  name: Erebor Authentication
  slug: erebor-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Erebor Domain Security
  slug: erebor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: erebor
tags:
- Company
- Fintech
- Banking
- Digital Bank
- Stablecoins
- Cryptocurrency
- Payments
- Financial Services
website: https://erebor.bank
---
