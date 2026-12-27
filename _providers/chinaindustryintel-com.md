---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public-beta, read-only remote MCP server (Streamable HTTP, no API key) exposing selected China Industry Intel article summaries, their disclosed sources and company identity links. Listed in the offic
  name: China Industry Intel MCP Server
  slug: industry-intel-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/chinaindustryintel-com/rate-limits/chinaindustryintel-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chinaindustryintel-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chinaindustryintel-com/plans/chinaindustryintel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chinaindustryintel-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chinaindustryintel-com/conventions/chinaindustryintel-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chinaindustryintel-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chinaindustryintel-com/authentication/chinaindustryintel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chinaindustryintel-com-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mcp.chinaindustryintel.com/health
- group: design
  href: https://artifacts.apis.io/chinaindustryintel-com/lifecycle/chinaindustryintel-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chinaindustryintel-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chinaindustryintel-com/conformance/chinaindustryintel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chinaindustryintel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chinaindustryintel-com/llms/chinaindustryintel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chinaindustryintel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/chinaindustryintel-com/mcp/chinaindustryintel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chinaindustryintel-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/chinaindustryintel-com/hosts/chinaindustryintel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chinaindustryintel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chinaindustryintel-com/vendors/chinaindustryintel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chinaindustryintel-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chinaindustryintel-com/security/chinaindustryintel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinaindustryintel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chinaindustryintel.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.chinaindustryintel.com/developers/mcp/
- group: operate
  title: ''
  type: Support
  url: https://chinaindustryintel.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chinaindustryintel.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://chinaindustryintel.com/about/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chinaindustryintel.com/llms.txt
- group: other
  href: https://artifacts.apis.io/chinaindustryintel-com/privacy/chinaindustryintel-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chinaindustryintel-com-privacy-policy.yml
created: '2026-11-03'
description: 'China Industry Intel (CII) is an independent English-language media and intelligence platform covering China''s industrial economy: AI, semiconductors, EVs and batteries, energy, robotics, manufacturing, healthcare and biotech, supply chains, trade and markets, with daily analysis, a company directory, guides and tools, and a weekly brief. It publishes a public-beta, read-only remote MCP server (Streamable HTTP, no API key) at mcp.chinaindustryintel.com that exposes selected article summaries, disclosed sources and company identity links to AI agents.'
image: https://chinaindustryintel.com/wp-content/uploads/2026/08/cii-home-og-20260802.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chinaindustryintel.com over streamable HTTP; 3 tools listed.
  name: China Industry Intel
  slug: china-industry-intel
modified: '2026-11-03'
name: China Industry Intel
nav: Providers
network: true
overview: 'China Industry Intel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, China, Industry Intelligence, Media, and Market Research.


  China Industry Intel''s developer surface includes authentication, support, and 17 more developer resources.'
plans:
- name: China Industry Intel Plans Pricing
  plan_count: 1
  slug: chinaindustryintel-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: China Industry Intel Rate Limits
  slug: chinaindustryintel-com-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 26.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chinaindustryintel-com/chinaindustryintel-com-2026-12-08T195936.png
security:
- kind: authentication
  name: China Industry Intel Authentication
  slug: chinaindustryintel-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: China Industry Intel Domain Security
  slug: chinaindustryintel-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chinaindustryintel-com
tags:
- Company
- China
- Industry Intelligence
- Media
- Market Research
- Supply Chain
- MCP
website: https://chinaindustryintel.com/
---
