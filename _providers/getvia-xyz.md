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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/getvia-xyz/a2a/getvia-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getvia-xyz-a2a.yml
- group: build
  href: https://artifacts.apis.io/getvia-xyz/mcp/getvia-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getvia-xyz-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getvia-xyz/mcp/getvia-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getvia-xyz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getvia-xyz/well-known/getvia-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getvia-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/getvia-xyz/hosts/getvia-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getvia-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/getvia-xyz/vendors/getvia-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getvia-xyz-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.getvia.xyz/trust
- group: start
  title: ''
  type: Login
  url: https://app.getvia.xyz/buyer/login
- group: other
  title: ''
  type: Leadership
  url: https://getvia.xyz/team
- group: auth
  href: https://artifacts.apis.io/getvia-xyz/security/getvia-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvia-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvia.xyz/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getvia.xyz/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-10'
  detail: OpenAPI spec URLs return HTML shells instead of machine-readable specs.
  evidence:
  - status: 200
    url: https://app.getvia.xyz/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: VIA is an agent-to-agent commerce network enabling businesses to automate transactions and interactions through AI-driven agents. The platform provides tools for sellers, buyers, and developers to integrate commerce capabilities, offering a live marketplace, consulting services, and a developer portal for building agentic commerce solutions. VIA aims to make agentic commerce work across fashion, lifestyle, and other industries, fostering a new commercial layer of the Agentic Web.
image: https://www.getvia.xyz/images/via-share-card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at app.getvia.xyz.
  name: VIA MCP Server
  slug: getvia-xyz-mcp-yml
modified: '2026-11-10'
name: VIA
nav: Providers
network: true
overview: VIA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Artificial Intelligence, AI Agents, and Platform.
random_paper: 8
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 10.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.47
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
    developer_ergonomics: 6.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getvia-xyz/getvia-xyz-2026-12-08T212238.png
security:
- kind: domain-security
  name: VIA Domain Security
  slug: getvia-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getvia-xyz
tags:
- Company
- Commerce
- Artificial Intelligence
- AI Agents
- Platform
website: https://getvia.xyz/
---
