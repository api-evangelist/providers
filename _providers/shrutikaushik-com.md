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
- description: API for Shruti Kaushik services, providing AI‑driven marketing and research tools.
  name: Shruti Kaushik API
  slug: shruti-kaushik-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/shrutikaushik-com/llms/shrutikaushik-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shrutikaushik-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shrutikaushik-com/mcp/shrutikaushik-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shrutikaushik-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/shrutikaushik-com/hosts/shrutikaushik-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shrutikaushik-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shrutikaushik-com/vendors/shrutikaushik-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shrutikaushik-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://shrutikaushik.com/press
- group: auth
  href: https://artifacts.apis.io/shrutikaushik-com/security/shrutikaushik-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shrutikaushik-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shrutikaushik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shrutikaushik.com/services
- group: docs
  title: ''
  type: APIReference
  url: https://shrutikaushik.com/services
- group: start
  title: ''
  type: GettingStarted
  url: https://shrutikaushik.com/about
- group: operate
  title: ''
  type: Support
  url: https://shrutikaushik.com/contact
- group: company
  title: ''
  type: Blog
  url: https://shrutikaushik.com/writing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shrutikaushik.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shrutikaushin.com/privacy
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the provider's hosts.
  evidence:
  - status: 200
    url: https://shrutikaushik.com/services
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shruti Kaushik is a founder‑led GTM specialist offering AI‑driven marketing, research, and consulting services. She runs Klype AI and Wise Mango, providing B2B founders with LinkedIn, Reddit, and AI search visibility, fractional GTM leadership, and AI content governance. Her site showcases services, case studies, research, and press mentions across Forbes, BusinessWorld, and Times of India.
image: https://shrutikaushik.com/opengraph-image?0836c13ac75ffcbc
layout: provider
mcp_servers:
- description: Remote MCP server at shrutikaushik.com.
  name: Shruti Kaushik MCP Server
  slug: shrutikaushik-com-mcp-yml
modified: '2026-11-24'
name: Shruti Kaushik
nav: Providers
network: true
overview: 'Shruti Kaushik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Founder, Go-To-Market, Artificial Intelligence, Marketing, and Consulting.


  Shruti Kaushik''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 16.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shruti Kaushik Domain Security
  slug: shrutikaushik-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: shrutikaushik-com
tags:
- Founder
- Go-To-Market
- Artificial Intelligence
- Marketing
- Consulting
website: https://shrutikaushik.com/
---
