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
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bankruptcy Observer MCP — agent-first access to US business bankruptcy filings, dockets, documents, and answers from the court record. Free name/case-number lookups; subscribe for full access.
  name: Bankruptcy Observer MCP
  slug: bankruptcy-observer-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/bankruptcyobserver-com/authentication/bankruptcyobserver-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bankruptcyobserver-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/bankruptcyobserver-com/conformance/bankruptcyobserver-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bankruptcyobserver-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bankruptcyobserver-com/llms/bankruptcyobserver-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankruptcyobserver-com-llms.txt
- group: build
  href: https://artifacts.apis.io/bankruptcyobserver-com/mcp/bankruptcyobserver-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bankruptcyobserver-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bankruptcyobserver-com/mcp/bankruptcyobserver-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bankruptcyobserver-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bankruptcyobserver-com/well-known/bankruptcyobserver-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bankruptcyobserver-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bankruptcyobserver-com/hosts/bankruptcyobserver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bankruptcyobserver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bankruptcyobserver-com/vendors/bankruptcyobserver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bankruptcyobserver-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bankruptcyobserver-com/security/bankruptcyobserver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankruptcyobserver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bankruptcyobserver.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.bankruptcyobserver.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.bankruptcyobserver.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bankruptcyobserver.com/
- group: operate
  title: ''
  type: Support
  url: https://www.bankruptcyobserver.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.bankruptcyobserver.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bankruptcyobserver.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.bankruptcyobserver.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankruptcyobserver.com/privacy
- group: other
  href: https://artifacts.apis.io/bankruptcyobserver-com/privacy/bankruptcyobserver-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankruptcyobserver-com-privacy-policy.yml
created: '2026-11-02'
description: Stay ahead of US business bankruptcies without repeatedly checking bankruptcy websites. Get next-morning alerts, verify changes against the court record, and connect your AI agent through MCP for case-specific answers. Standard and Heavy include a 7-day free trial. Cancel anytime.
image: https://www.bankruptcyobserver.com/BKO/assets/images/bko_with_coffee.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bankruptcyobserver.com.
  name: BankruptcyObserver MCP Server
  slug: bankruptcyobserver-com-mcp-yml
modified: '2026-11-02'
name: BankruptcyObserver
nav: Providers
network: true
overview: 'BankruptcyObserver is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bankruptcy, Finance, Legal, Alerts, and US.


  BankruptcyObserver''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 25.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BankruptcyObserver Authentication
  slug: bankruptcyobserver-com-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: BankruptcyObserver Domain Security
  slug: bankruptcyobserver-com-domain-security
  summary_line: TLSv1.3
slug: bankruptcyobserver-com
tags:
- Bankruptcy
- Finance
- Legal
- Alerts
- US
website: https://bankruptcyobserver.com/
---
