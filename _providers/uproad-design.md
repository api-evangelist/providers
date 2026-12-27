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
    auth_clarity: served
    cli: half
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/uproad-design/cli/uproad-design-cli.yml
  title: ''
  type: CLI
  url: cli/uproad-design-cli.yml
- group: agent
  href: https://artifacts.apis.io/uproad-design/mcp/uproad-design-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uproad-design-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uproad-design/well-known/uproad-design-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uproad-design-well-known.yml
- group: other
  href: https://artifacts.apis.io/uproad-design/hosts/uproad-design-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uproad-design-hosts.yml
- group: other
  href: https://artifacts.apis.io/uproad-design/vendors/uproad-design-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uproad-design-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uproad.design/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uproad.design/privacy
- group: start
  title: ''
  type: Login
  url: https://uproad.design/login
- group: docs
  title: ''
  type: Documentation
  url: https://uproad.design/docs
- group: company
  title: ''
  type: Blog
  url: https://uproad.design/blog
- group: auth
  href: https://artifacts.apis.io/uproad-design/security/uproad-design-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uproad-design-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uproad.design/
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation at https://uproad.design/en/docs is HTML only and contains no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 404
    url: https://uproad.design/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Uproad provides a rapid prototype proof‑of‑concept platform that lets product managers and developers upload a single HTML file, generate a shareable URL, collect feedback directly on the page, iterate instantly, and decide without building full applications. The service integrates with AI tools like Claude and ChatGPT, supports team collaboration, and offers password‑protected links for secure review.
image: https://uproad.design/og-image.svg
layout: provider
mcp_servers:
- description: Remote MCP server at uproad.design.
  name: Uproad MCP Server
  slug: uproad-design-mcp-yml
modified: '2026-11-27'
name: Uproad
nav: Providers
network: true
overview: 'Uproad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Prototyping, Collaboration, Feedback, and Product Management.


  Uproad''s developer surface includes CLI, documentation, engineering blog, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 14.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 20.9
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uproad Domain Security
  slug: uproad-design-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uproad-design
tags:
- Artificial Intelligence
- Prototyping
- Collaboration
- Feedback
- Product Management
website: https://uproad.design/
---
