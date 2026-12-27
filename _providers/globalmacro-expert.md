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
- description: API providing macroeconomic data, FX rates, commodities, and AI economy metrics as documented.
  name: Global Macro Expert API
  slug: global-macro-expert-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/globalmacro-expert/security/globalmacro-expert-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/globalmacro-expert-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/globalmacro-expert/llms/globalmacro-expert-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globalmacro-expert-llms.txt
- group: agent
  href: https://artifacts.apis.io/globalmacro-expert/mcp/globalmacro-expert-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/globalmacro-expert-mcp.yml
- group: auth
  href: https://artifacts.apis.io/globalmacro-expert/well-known/globalmacro-expert-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/globalmacro-expert-security.txt
- group: agent
  href: https://artifacts.apis.io/globalmacro-expert/well-known/globalmacro-expert-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/globalmacro-expert-well-known.yml
- group: other
  href: https://artifacts.apis.io/globalmacro-expert/hosts/globalmacro-expert-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalmacro-expert-hosts.yml
- group: other
  href: https://artifacts.apis.io/globalmacro-expert/vendors/globalmacro-expert-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globalmacro-expert-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://globalmacro.expert/intelligence/news/
- group: start
  title: ''
  type: Login
  url: https://globalmacro.expert/login/
- group: auth
  href: https://artifacts.apis.io/globalmacro-expert/security/globalmacro-expert-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/globalmacro-expert-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/globalmacro-expert/security/globalmacro-expert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalmacro-expert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globalmacro.expert/
- group: docs
  title: ''
  type: Documentation
  url: https://globalmacro.expert/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://globalmacro.expert/docs/getting-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globalmacro.expert/docs/terms/
- group: operate
  title: ''
  type: Contact
  url: https://globalmacro.expert/docs/contact/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://globalmacro.expert/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Global Macro Expert, operated by Siller Advisory (SILLER HANDELS GmbH), provides official macro and market data including GDP, inflation, foreign exchange rates, interest rates, bond yields, equities, commodities, and AI economy metrics. Data is sourced from official statistics and updated daily, available for free download in Excel and CSV formats. The platform also offers documentation, methodology, licensing information, and contact points for editorial and data inquiries.
image: https://globalmacro.expert/og/home.png?d=2026-11-10
layout: provider
mcp_servers:
- description: Remote MCP server at globalmacro.expert.
  name: Global Macro Expert MCP Server
  slug: globalmacro-expert-mcp-yml
modified: '2026-11-10'
name: Global Macro Expert
nav: Providers
network: true
overview: 'Global Macro Expert is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Macro, Data, Finance, and Economics.


  Global Macro Expert''s developer surface includes documentation, getting-started guide, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/globalmacro-expert/globalmacro-expert-2026-12-08T212528.png
security:
- kind: domain-security
  name: Global Macro Expert Domain Security
  slug: globalmacro-expert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Global Macro Expert Vulnerability Disclosure
  slug: globalmacro-expert-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: globalmacro-expert
tags:
- Company
- Macro
- Data
- Finance
- Economics
website: https://globalmacro.expert/
---
