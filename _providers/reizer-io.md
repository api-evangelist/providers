---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/reizer-io/authentication/reizer-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reizer-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/reizer-io/llms/reizer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reizer-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/reizer-io/mcp/reizer-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reizer-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reizer-io/well-known/reizer-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reizer-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/reizer-io/hosts/reizer-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reizer-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/reizer-io/vendors/reizer-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reizer-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reizer-io/security/reizer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reizer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reizer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://reizer.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://reizer.io/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://reizer.io/docs/
- group: operate
  title: ''
  type: Support
  url: https://reizer.io/app/contact
- group: company
  title: ''
  type: Blog
  url: https://reizer.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://reizer.io/app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reizer.io/app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reizer.io/app/privacy
created: '2026-11-22'
description: REIzer provides an investor's workbench for real‑estate strategies, allowing users to paste Zillow, Redfin or Airbnb links and receive automated underwriting across STR, BRRRR, fix‑and‑flip, new construction, long‑term rental and multifamily. The platform offers free starter access, market‑trend heatmaps, and a suite of analytical tools to evaluate deals quickly and accurately.
image: https://reizer.io/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at reizer.io.
  name: REIzer MCP Server
  slug: reizer-io-mcp-yml
modified: '2026-11-22'
name: REIzer
nav: Providers
network: true
overview: 'REIzer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Investment, Analytics, and Fintech.


  REIzer''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: REIzer Authentication
  slug: reizer-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: REIzer Domain Security
  slug: reizer-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reizer-io
tags:
- Real Estate
- Investment
- Analytics
- Fintech
website: https://reizer.io/
---
