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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/esimpass-com/llms/esimpass-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esimpass-com-llms.txt
- group: build
  href: https://artifacts.apis.io/esimpass-com/mcp/esimpass-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/esimpass-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/esimpass-com/mcp/esimpass-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/esimpass-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/esimpass-com/well-known/esimpass-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esimpass-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/esimpass-com/hosts/esimpass-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esimpass-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/esimpass-com/vendors/esimpass-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esimpass-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.esimpass.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esimpass.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.esimpass.com/en/blog
- group: auth
  href: https://artifacts.apis.io/esimpass-com/security/esimpass-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimpass-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.esimpass.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://esimpass.com/mcp
  - status: null
    url: https://www.esimpass.com/mcp
  - status: 200
    url: https://esimpass.com/
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: eSIMpass provides eSIM data plans for travelers, offering mobile data coverage in over 200 countries without the need for a physical SIM. Customers can purchase and install eSIMs via the website or app, manage plans, and enjoy roaming‑free connectivity. The service emphasizes easy activation, transparent pricing, and support for a wide range of compatible devices, targeting frequent travelers and digital nomads.
image: https://www.esimpass.com/images/guides/esim-setup-scanning.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.esimpass.com.
  name: eSIMpass MCP Server
  slug: esimpass-com-mcp-yml
modified: '2026-11-07'
name: eSIMpass
nav: Providers
network: true
overview: 'eSIMpass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Mobile, eSIM, Data Plans, and Consumer.


  eSIMpass'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eSIMpass Domain Security
  slug: esimpass-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esimpass-com
tags:
- Travel
- Mobile
- eSIM
- Data Plans
- Consumer
website: https://www.esimpass.com/
---
