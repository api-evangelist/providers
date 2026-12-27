---
access_model:
  confidence: high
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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Anonymous remote MCP server (Streamable HTTP) that lists BaseEdge Labs TradingView strategies, finds presets by strategy, instrument and timeframe, explains a preset and returns download links for its
  name: BaseEdge Labs Catalog MCP
  slug: catalog-mcp
- description: Anonymous remote MCP server (Streamable HTTP) that lists the BaseEdge Labs products on sale with their plans, prices, free trials, checkout links, risk disclosures and policy links. It never takes a p
  name: BaseEdge Labs Store MCP
  slug: store-mcp
- description: OAuth-protected remote MCP server (Streamable HTTP, scope mcp:read) that serves everything the Catalog does plus the presets of the strategies the signed-in user holds a license for. Read-only; cannot
  name: BaseEdge Labs Account MCP
  slug: account-mcp
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/baseedgelabs-ai/plans/baseedgelabs-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baseedgelabs-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/baseedgelabs-ai/changelog/baseedgelabs-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/baseedgelabs-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/baseedgelabs-ai/conventions/baseedgelabs-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/baseedgelabs-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/baseedgelabs-ai/authentication/baseedgelabs-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baseedgelabs-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/baseedgelabs-ai/scopes/baseedgelabs-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/baseedgelabs-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/baseedgelabs-ai/lifecycle/baseedgelabs-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/baseedgelabs-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/baseedgelabs-ai/conformance/baseedgelabs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/baseedgelabs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/baseedgelabs-ai/llms/baseedgelabs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baseedgelabs-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/baseedgelabs-ai/well-known/baseedgelabs-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/baseedgelabs-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/baseedgelabs-ai/well-known/baseedgelabs-ai-cdn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/baseedgelabs-ai-cdn-security.txt
- group: auth
  href: https://artifacts.apis.io/baseedgelabs-ai/well-known/baseedgelabs-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/baseedgelabs-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/baseedgelabs-ai/well-known/baseedgelabs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baseedgelabs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/baseedgelabs-ai/hosts/baseedgelabs-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/baseedgelabs-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/baseedgelabs-ai/integrations/baseedgelabs-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/baseedgelabs-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/baseedgelabs-ai/vendors/baseedgelabs-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/baseedgelabs-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/baseedgelabs-ai/packages/baseedgelabs-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/baseedgelabs-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/baseedgelabs-ai/packages/baseedgelabs-ai-packages.yml
  title: ''
  type: Packages
  url: packages/baseedgelabs-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.baseedgelabs.ai
- group: auth
  title: ''
  type: Security
  url: https://baseedgelabs.ai/security
- group: auth
  href: https://artifacts.apis.io/baseedgelabs-ai/security/baseedgelabs-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/baseedgelabs-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/baseedgelabs-ai/security/baseedgelabs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baseedgelabs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baseedgelabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://baseedgelabs.ai/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://baseedgelabs.ai/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://baseedgelabs.ai/store
- group: operate
  title: ''
  type: Support
  url: https://baseedgelabs.ai/support
- group: start
  title: ''
  type: Login
  url: https://app.baseedgelabs.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://app.baseedgelabs.ai/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baseedgelabs.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baseedgelabs.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://baseedgelabs.ai/notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BaseEdgeLabs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://baseedgelabs.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://baseedgelabs.ai/mcp
  - status: 401
    url: https://app.baseedgelabs.ai/mcp
  - status: 403
    url: https://status.baseedgelabs.ai/mcp
  - status: 200
    url: https://baseedgelabs.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'BaseEdge Labs (BaseEdge Labs LLC, an Alabama company operating BaseEdgeLabs.ai) publishes automated trading strategies and indicators for TradingView, the HyperNull browser extension for saving and applying TradingView strategy settings, a trade simulator, and research and education on how the strategies trade. For AI assistants it runs remote MCP servers over Streamable HTTP: an anonymous Catalog server that lists strategies and exports free presets, an anonymous Store server that lists products, plans, prices and policies, and an OAuth-protected Account server that adds the presets of licensed strategies.'
image: https://baseedgelabs.ai/og/site.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at baseedgelabs.ai over streamable HTTP; 7 tools listed.
  name: BaseEdge Labs MCP servers
  slug: baseedgelabs-catalog
modified: '2026-12-24'
name: BaseEdge Labs
nav: Providers
network: true
overview: 'BaseEdge Labs is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, TradingView, Trading Strategies, and MCP.


  BaseEdge Labs'' developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, signup flow, and 26 more developer resources.'
plans:
- name: BaseEdge Labs Plans Pricing
  plan_count: 9
  slug: baseedgelabs-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: BaseEdge Labs Rate Limits
  slug: baseedgelabs-ai-rate-limits
scopes:
- name: BaseEdge Labs Scopes
  scope_count: 2
  slug: baseedgelabs-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 20.6
      score: 48.9
      weight: 0.15
    base: 37.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.19
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 90.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 48.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BaseEdge Labs Authentication
  slug: baseedgelabs-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BaseEdge Labs Domain Security
  slug: baseedgelabs-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BaseEdge Labs Vulnerability Disclosure
  slug: baseedgelabs-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: baseedgelabs-ai
tags:
- Company
- Trading
- TradingView
- Trading Strategies
- MCP
- Browser Extension
- Fintech
website: https://baseedgelabs.ai/
---
