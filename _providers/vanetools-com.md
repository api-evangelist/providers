---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: VaneTools provides a curated directory of AI tools accessible via its API.
  name: VaneTools API
  slug: vanetools-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vanetools-com/plans/vanetools-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vanetools-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vanetools-com/llms/vanetools-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanetools-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vanetools-com/mcp/vanetools-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vanetools-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/vanetools-com/hosts/vanetools-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vanetools-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vanetools-com/vendors/vanetools-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vanetools-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://vanetools.com/categories/coding/plans
- group: docs
  title: ''
  type: Documentation
  url: https://vanetools.com/categories/coding/guides
- group: auth
  href: https://artifacts.apis.io/vanetools-com/security/vanetools-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanetools-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vanetools.com/
- group: docs
  title: ''
  type: APIReference
  url: https://vanetools.com/mcp-servers
- group: company
  title: ''
  type: Blog
  url: https://vanetools.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vanetools.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vanetools.com/terms
coverage:
  checked: '2026-11-27'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common endpoints.
  evidence:
  - status: 406
    url: https://vanetools.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: VaneTools is an AI tools directory that aggregates and curates thousands of AI-powered applications, services, and developer tools across more than 20 categories. It aims to make it easy for users worldwide to discover the right AI tool for their specific needs, offering bilingual support in English and Chinese and transparent data sourcing.
image: https://vanetools.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at vanetools.com.
  name: VaneTools MCP Server
  slug: vanetools-com-mcp-yml
modified: '2026-11-27'
name: VaneTools
nav: Providers
network: true
overview: 'VaneTools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Tools, and Marketplace.


  VaneTools'' developer surface includes pricing, documentation, API reference, engineering blog, and 9 more developer resources.'
plans:
- name: VaneTools Plans Pricing
  plan_count: 12
  slug: vanetools-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VaneTools Domain Security
  slug: vanetools-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vanetools-com
tags:
- Artificial Intelligence
- Directory
- Tools
- Marketplace
website: https://vanetools.com/
---
