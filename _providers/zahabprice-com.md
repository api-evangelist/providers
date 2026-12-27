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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/zahabprice-com/security/zahabprice-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zahabprice-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/zahabprice-com/llms/zahabprice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zahabprice-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zahabprice-com/mcp/zahabprice-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zahabprice-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zahabprice-com/well-known/zahabprice-com-zahabprice-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zahabprice-com-zahabprice-security.txt
- group: auth
  href: https://artifacts.apis.io/zahabprice-com/well-known/zahabprice-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zahabprice-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zahabprice-com/well-known/zahabprice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zahabprice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zahabprice-com/hosts/zahabprice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zahabprice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zahabprice-com/vendors/zahabprice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zahabprice-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zahabprice.com/ar/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zahabprice.com/ar/privacy
- group: start
  title: ''
  type: Login
  url: https://www.zahabprice.com/my-account/login
- group: auth
  href: https://artifacts.apis.io/zahabprice-com/security/zahabprice-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zahabprice-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zahabprice-com/security/zahabprice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zahabprice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zahabprice.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://zahabprice.com/mcp
  - status: null
    url: https://www.zahabprice.com/mcp
  - status: 200
    url: https://zahabprice.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Zahab Price provides real-time gold and precious metal price data across Arab and European markets. The site offers calculators for gold value, selling, buying, zakat, and installment plans, as well as currency conversion tools. It updates prices every minute, displaying global benchmarks from LBMA and COMEX, and includes market news, alerts, and a disclaimer that information is for informational purposes only.
image: https://www.zahabprice.com/storage/og-images/og-hub-ar.png?v=1774356474
layout: provider
mcp_servers:
- description: Remote MCP server at www.zahabprice.com.
  name: Zahab Price MCP Server
  slug: zahabprice-com-mcp-yml
modified: '2026-11-28'
name: Zahab Price
nav: Providers
network: true
overview: Zahab Price is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Precious Metals, Market Data, Calculators, and Arabic.
random_paper: 13
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 20.6
      score: 21.8
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zahab Price Domain Security
  slug: zahabprice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zahab Price Vulnerability Disclosure
  slug: zahabprice-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zahabprice-com
tags:
- Finance
- Precious Metals
- Market Data
- Calculators
- Arabic
website: https://zahabprice.com/
---
