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
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Open for Agents platform, covering WordPress, Shopify, and Any‑Web integrations.
  name: Open for Agents API
  slug: open-for-agents-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/openforagents-com/llms/openforagents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openforagents-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openforagents-com/mcp/openforagents-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openforagents-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openforagents-com/well-known/openforagents-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openforagents-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openforagents-com/hosts/openforagents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openforagents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openforagents-com/vendors/openforagents-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openforagents-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openforagents.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/openforagents-com/security/openforagents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openforagents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openforagents.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openforagents.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.openforagents.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openforagents.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openforagents.com/terms
coverage:
  checked: '2026-11-20'
  detail: Documentation is public but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.openforagents.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Open for Agents builds tools that make WordPress, Shopify, and any‑web sites usable by AI agents. Operated by Enoki Limited in New Zealand, the platform offers a WordPress plugin, a Shopify app, and an Any‑Web preview to let site owners expose explicit capabilities, control what agents can see, and keep visitors in charge of changes. It provides documentation, demos, and a live assistant to showcase agent‑ready features, aiming to improve how AI agents interact with web content.
image: https://www.openforagents.com/og?variant=home
layout: provider
mcp_servers:
- description: Remote MCP server at demo.openforagents.com.
  name: Open for Agents MCP Server
  slug: openforagents-com-mcp-yml
modified: '2026-11-19'
name: Open for Agents
nav: Providers
network: true
overview: 'Open for Agents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, WordPress, Shopify, and Web.


  Open for Agents'' developer surface includes getting-started guide, documentation, engineering blog, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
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
  name: Open for Agents Domain Security
  slug: openforagents-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openforagents-com
tags:
- Company
- Artificial Intelligence
- WordPress
- Shopify
- Web
website: https://openforagents.com/
---
