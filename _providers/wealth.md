---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    event_surface_described: documented
    idempotency: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for the Advisor resources of the Wealth.com platform, letting connected systems programmatically manage clients, assets, documents, contacts, quizzes and AI notes, with webhooks for client, d
  name: Wealth.com Advisor API
  slug: wealthcom-advisor-api
- description: Remote Model Context Protocol server (Streamable HTTP) connecting an advisor's Wealth.com book of clients to AI assistants such as Claude and ChatGPT; OAuth 2.0 against identity.wealth.com, documented
  name: Wealth MCP
  slug: wealth-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/wealth/rate-limits/wealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wealth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wealth/plans/wealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wealth-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wealth/components/wealth-components.yml
  title: ''
  type: Components
  url: components/wealth-components.yml
- group: design
  href: https://artifacts.apis.io/wealth/conventions/wealth-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wealth-conventions.yml
- group: design
  href: https://artifacts.apis.io/wealth/conventions/wealth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wealth-conventions.yml
- group: start
  href: https://artifacts.apis.io/wealth/sandbox/wealth-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wealth-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.wealth.com/
- group: auth
  href: https://artifacts.apis.io/wealth/authentication/wealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wealth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wealth/scopes/wealth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wealth-scopes.yml
- group: design
  href: https://artifacts.apis.io/wealth/lifecycle/wealth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wealth-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wealth/errors/wealth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wealth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wealth/conformance/wealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wealth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wealth/llms/wealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wealth-llms.txt
- group: agent
  href: https://artifacts.apis.io/wealth/mcp/wealth-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wealth-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wealth/well-known/wealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/wealth/hosts/wealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wealth-hosts.yml
- group: build
  href: https://artifacts.apis.io/wealth/integrations/wealth-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wealth-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wealth/vendors/wealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wealth-vendors.yml
- group: build
  href: https://artifacts.apis.io/wealth/packages/wealth-packages.yml
  title: ''
  type: SDKs
  url: packages/wealth-packages.yml
- group: build
  href: https://artifacts.apis.io/wealth/packages/wealth-packages.yml
  title: ''
  type: Packages
  url: packages/wealth-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wealth.com/
- group: auth
  href: https://artifacts.apis.io/wealth/security/wealth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wealth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wealth/security/wealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wealth.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wealth.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.wealth.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.wealth.com/resources
- group: company
  title: ''
  type: Newsroom
  url: https://www.wealth.com/newsroom
- group: build
  title: ''
  type: Integrations
  url: https://www.wealth.com/integrations
- group: auth
  title: ''
  type: Security
  url: https://www.wealth.com/privacy-and-security
- group: start
  title: ''
  type: Login
  url: https://identity.wealth.com/u/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/wearewealth
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://forgeglobal.com/wealth_stock/
coverage:
  checked: '2026-12-24'
  detail: developer.wealth.com documents the Advisor API (base advisor-api.wealth.com/v1) as server-rendered HTML reference pages with no OpenAPI/llms.txt behind them (developer.wealth.com/openapi.json and /llms.txt 404), the API host answers 403 "Missing Authentication Token" for every discovery path, and the documented MCP server at mcp.wealth.com/mcp returns 401 to anonymous initialize/tools/list.
  evidence:
  - status: 200
    url: https://developer.wealth.com/advisor/client
  - status: 404
    url: https://developer.wealth.com/openapi.json
  - status: 404
    url: https://developer.wealth.com/llms.txt
  - status: 403
    url: https://advisor-api.wealth.com/openapi.json
  - status: 401
    url: https://mcp.wealth.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Wealth.com (legal entity Wealth Inc., founded 2020 by Rei Carvalho, Rafael Loureiro and Tim White) builds an AI-powered estate and tax planning platform for financial advisors, wealth management firms, private wealth teams, attorneys, IMOs and trust companies. The platform generates estate documents, analyzes tax returns and includes the Ester Intelligence assistant, with integrations to advisor systems; its integrations page says enterprise firms can use an Advisors API for programmatic access, though no public API documentation was found. The company is privately held and its shares are listed on the Forge Global secondary market.
image: https://cdn.prod.website-files.com/6aacdecdf5750be5d28f3dcf/6aacdecdf5750be5d28f3e3f_Wealth_OpenGraph_2.jpg
layout: provider
mcp_servers:
- description: Wealth.com's hosted remote MCP server connecting an advisor's Wealth.com book of clients to AI assistants (Claude, ChatGPT). Tool list is the provider's own documented table; the live tools/list is be
  name: Wealth MCP
  slug: wealth-mcp
modified: '2026-12-24'
name: Wealth.com
nav: Providers
network: true
overview: 'Wealth.com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Estate Planning, Tax Planning, Wealth Management, and Financial Advisors.


  Wealth.com''s developer surface includes sandbox, authentication, pricing, support, engineering blog, and 31 more developer resources.'
plans:
- name: Wealth.com Plans Pricing
  plan_count: 3
  slug: wealth-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Wealth.com Rate Limits
  slug: wealth-rate-limits
scopes:
- name: Wealth.com Scopes
  scope_count: 3
  slug: wealth-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.53
      facet: regulatory
      mean: 15.1
      score: 38.6
      weight: 0.15
    base: 39.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 76.7
    operational_transparency: 50.0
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
    score: 38.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wealth.com Authentication
  slug: wealth-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Wealth.com Domain Security
  slug: wealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wealth.com Trust Center
  slug: wealth-trust-center
  summary_line: SOC 2, PCI DSS
slug: wealth
tags:
- Company
- Estate Planning
- Tax Planning
- Wealth Management
- Financial Advisors
- Fintech
- Artificial Intelligence
website: https://www.wealth.com/
---
