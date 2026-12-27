---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for partners (B2B marketplaces, payroll and gig platforms) to onboard clients, run underwriting, request and track cash advance, salary advance, inventory finance and factoring loans, manage '
  name: Dayra API
  slug: dayra-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/dayra/components/dayra-components.yml
  title: ''
  type: Components
  url: components/dayra-components.yml
- group: operate
  href: https://artifacts.apis.io/dayra/changelog/dayra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dayra-changelog.yml
- group: design
  href: https://artifacts.apis.io/dayra/conventions/dayra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dayra-conventions.yml
- group: start
  href: https://artifacts.apis.io/dayra/sandbox/dayra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dayra-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/dayra/authentication/dayra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dayra-authentication.yml
- group: design
  href: https://artifacts.apis.io/dayra/lifecycle/dayra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dayra-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/dayra/llms/dayra-product-guides-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dayra-product-guides-llms.txt
- group: agent
  href: https://artifacts.apis.io/dayra/llms/dayra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dayra-llms.txt
- group: agent
  href: https://artifacts.apis.io/dayra/mcp/dayra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dayra-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dayra/well-known/dayra-app-dover-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dayra-app-dover-com-security.txt
- group: agent
  href: https://artifacts.apis.io/dayra/well-known/dayra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dayra-well-known.yml
- group: other
  href: https://artifacts.apis.io/dayra/hosts/dayra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dayra-hosts.yml
- group: build
  href: https://artifacts.apis.io/dayra/integrations/dayra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dayra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dayra/vendors/dayra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dayra-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dayra/security/dayra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dayra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dayra.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dayra.co/product-guides
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dayra.co/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dayra.co/product-guides/getting-started/client-onboarding
- group: start
  title: ''
  type: Login
  url: https://dashboard.dayra.co/
- group: operate
  title: ''
  type: Support
  url: https://dayra.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dayra.co/privacy
- group: company
  title: ''
  type: Careers
  url: https://app.dover.com/jobs/dayra
coverage:
  checked: '2026-12-15'
  detail: Dayra documents ~55 REST endpoints (base https://api.dayra.co, testing https://api.testdayra.com) only as GitBook prose at docs.dayra.co/api-docs; no OpenAPI/AsyncAPI is published on the docs or either API host, whose spec paths all return a JSON 404 route-not-found.
  evidence:
  - status: 200
    url: https://docs.dayra.co/api-docs
  - status: 200
    url: https://docs.dayra.co/api-docs/llms-full.txt
  - status: 404
    url: https://api.dayra.co/openapi.json
  - status: 404
    url: https://api.testdayra.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Dayra (Dayra for Microfinance) is Egypt's first embedded digital microfinance platform, licensed and regulated by the Egyptian Financial Regulatory Authority. It lets B2B marketplaces, gig-worker platforms, logistics networks and payment gateways launch their own lending programs through APIs, offering B2B Buy Now Pay Later, working capital, early income access and capex financing underwritten on platform transaction data. Backed by Y Combinator.
image: https://dayra.co/ogdayra.png?v=2
layout: provider
mcp_servers:
- description: Dayra's documentation (GitBook) advertises a hosted MCP server in its llms.txt ("Agents can also search and read this documentation through its MCP server"). Each GitBook space serves its own endpoint
  name: Dayra Docs MCP Servers
  slug: dayra-docs-mcp-servers
modified: '2026-12-15'
name: Dayra
nav: Providers
network: true
overview: 'Dayra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Microfinance, Embedded Finance, and Lending.


  Dayra''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 16 more developer resources.'
plans:
- name: Dayra Plans Pricing
  plan_count: 0
  slug: dayra-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Dayra Rate Limits
  slug: dayra-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 24.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dayra Authentication
  slug: dayra-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dayra Domain Security
  slug: dayra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dayra
tags:
- Company
- Fintech
- Microfinance
- Embedded Finance
- Lending
- Buy Now Pay Later
- Earned Wage Access
- Egypt
website: https://dayra.co/
---
