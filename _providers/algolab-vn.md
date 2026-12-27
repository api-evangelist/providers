---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing stock market data, AI signals, and related endpoints.
  name: Algolab API
  slug: algolab-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/algolab-vn/llms/algolab-vn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algolab-vn-llms.txt
- group: agent
  href: https://artifacts.apis.io/algolab-vn/mcp/algolab-vn-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algolab-vn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/algolab-vn/well-known/algolab-vn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/algolab-vn-well-known.yml
- group: other
  href: https://artifacts.apis.io/algolab-vn/hosts/algolab-vn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algolab-vn-hosts.yml
- group: other
  href: https://artifacts.apis.io/algolab-vn/vendors/algolab-vn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algolab-vn-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://algolab.vn/signup
- group: build
  title: ''
  type: SDKs
  url: https://algolab.vn/ticker/SDK
- group: company
  title: ''
  type: Newsroom
  url: https://algolab.vn/news
- group: auth
  href: https://artifacts.apis.io/algolab-vn/security/algolab-vn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algolab-vn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algolab.vn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://algolab.vn/docs
- group: docs
  title: ''
  type: APIReference
  url: https://algolab.vn/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://algolab.vn/docs
- group: operate
  title: ''
  type: Support
  url: https://algolab.vn/support
- group: company
  title: ''
  type: Blog
  url: https://algolab.vn/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://algolab.vn/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algolab.vn/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algolab.vn/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://algolab.vn/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/algolab
- group: commercial
  href: https://artifacts.apis.io/algolab-vn/terms/algolab-vn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algolab-vn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algolab-vn/privacy/algolab-vn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/algolab-vn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/algolab-vn/eligibility/algolab-vn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algolab-vn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/algolab-vn/ai-preferences/algolab-vn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/algolab-vn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/algolab-vn/data-license/algolab-vn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/algolab-vn-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: The API reference page is a JavaScript‑rendered SPA, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://algolab.vn/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Algolab provides Vietnamese stock market data, AI-driven investment signals, and analysis tools. It offers real-time prices, backtested buy/sell signals, VN-Index forecasts, analytical reports on 50 securities, and an AI assistant via MCP for Claude and ChatGPT. The platform serves investors with data, charts, and AI insights, operated by CTCP Tập đoàn Algospace.
image: https://algolab.vn/_next/image?url=%2Falgolab-logo.png&w=640&q=75
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.algolab.vn.
  name: Algolab MCP Server
  slug: algolab-vn-mcp-yml
modified: '2026-11-01'
name: Algolab
nav: Providers
network: true
overview: 'Algolab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Data, Artificial Intelligence, Vietnam, and Stock Market.


  Algolab''s developer surface includes signup flow, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 41.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.4
    discoverability: 76.7
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/algolab-vn/algolab-vn-2026-12-08T191955.png
security:
- kind: authentication
  name: Algolab Authentication
  slug: algolab-vn-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Algolab Domain Security
  slug: algolab-vn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: algolab-vn
tags:
- Finance
- Data
- Artificial Intelligence
- Vietnam
- Stock Market
website: https://algolab.vn/
---
