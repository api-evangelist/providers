---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public mortgage calculators and rate snapshots accessible via the MCP endpoint.
  name: HomeMortgageOnline API
  slug: homemortgageonline-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/homemortgageonline-com/llms/homemortgageonline-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homemortgageonline-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/homemortgageonline-com/mcp/homemortgageonline-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/homemortgageonline-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/homemortgageonline-com/hosts/homemortgageonline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homemortgageonline-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/homemortgageonline-com/vendors/homemortgageonline-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homemortgageonline-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/homemortgageonline-com/security/homemortgageonline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homemortgageonline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homemortgageonline.com/
- group: company
  title: ''
  type: Blog
  url: https://homemortgageonline.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homemortgageonline.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homemortgageonline.com/terms
- group: company
  title: ''
  type: About
  url: https://homemortgageonline.com/about
created: '2026-11-11'
description: HomeMortgageOnline provides free public mortgage rate snapshots, calculators, and guides to help consumers understand current mortgage rates before contacting lenders. The site publishes weekly U.S. mortgage benchmarks sourced from Freddie Mac, along with tools for payment, affordability, closing‑cost, PMI, and tax calculations, all without requiring an account. It aims to be a transparent rate desk for first‑time homebuyers and anyone comparing loan offers.
image: https://homemortgageonline.com/assets/logo-lockup.png
layout: provider
mcp_servers:
- description: Remote MCP server at homemortgageonline.com.
  name: HomeMortgageOnline MCP Server
  slug: homemortgageonline-com-mcp-yml
modified: '2026-11-11'
name: HomeMortgageOnline
nav: Providers
network: true
overview: 'HomeMortgageOnline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mortgage Rates, Payment Calculator, Affordability Tool, Closing Cost Guide, and First‑time Buyer.


  HomeMortgageOnline''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homemortgageonline-com/homemortgageonline-com-2026-12-08T214907.png
security:
- kind: domain-security
  name: HomeMortgageOnline Domain Security
  slug: homemortgageonline-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homemortgageonline-com
tags:
- Mortgage Rates
- Payment Calculator
- Affordability Tool
- Closing Cost Guide
- First‑time Buyer
- Refinance
website: https://homemortgageonline.com/
---
