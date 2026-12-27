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
    agent_skills: platform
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
  score: 9.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/infoaddict-com/llms/infoaddict-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infoaddict-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/infoaddict-com/mcp/infoaddict-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infoaddict-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infoaddict-com/well-known/infoaddict-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infoaddict-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/infoaddict-com/hosts/infoaddict-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infoaddict-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/infoaddict-com/vendors/infoaddict-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infoaddict-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/infoaddict-com/security/infoaddict-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infoaddict-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infoaddict.com/
- group: company
  title: ''
  type: Blog
  url: https://infoaddict.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infoaddict.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infoaddict.com/terms
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s site.
  evidence:
  - status: 200
    url: https://infoaddict.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InfoAddict is a personal brand and consultancy focused on AI, product, and technology. Through a portfolio of experiments, showcases, and writings, Dan Crane shares insights on applied AI, conversational products, and strategic technology implementation. The site features a blog, project showcases, a newsletter, and resources like llms.txt, reflecting a blend of thought leadership and practical development work.
image: https://infoaddict.com/static/dan-crane-headshot.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at infoaddict.com.
  name: InfoAddict MCP Server
  slug: infoaddict-com-mcp-yml
modified: '2026-11-12'
name: InfoAddict
nav: Providers
network: true
overview: 'InfoAddict is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Product, Technology, Consultancy, and Personal Brand.


  InfoAddict''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 11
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
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infoaddict-com/infoaddict-com-2026-12-08T220514.png
security:
- kind: domain-security
  name: InfoAddict Domain Security
  slug: infoaddict-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: infoaddict-com
tags:
- Artificial Intelligence
- Product
- Technology
- Consultancy
- Personal Brand
website: https://infoaddict.com/
---
