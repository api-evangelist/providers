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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/foldlaboratories-com/llms/foldlaboratories-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foldlaboratories-com-llms.txt
- group: other
  href: https://artifacts.apis.io/foldlaboratories-com/a2a/foldlaboratories-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/foldlaboratories-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/foldlaboratories-com/mcp/foldlaboratories-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foldlaboratories-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/foldlaboratories-com/well-known/foldlaboratories-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foldlaboratories-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/foldlaboratories-com/hosts/foldlaboratories-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foldlaboratories-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/foldlaboratories-com/vendors/foldlaboratories-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foldlaboratories-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foldlaboratories.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foldlaboratories.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://studio.foldlaboratories.com/signin
- group: auth
  href: https://artifacts.apis.io/foldlaboratories-com/security/foldlaboratories-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foldlaboratories-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foldlaboratories.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://foldlaboratories.com/mcp
  - status: null
    url: https://api.foldlaboratories.com/mcp
  - status: 200
    url: https://foldlaboratories.com/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: Fold Laboratories is an agent-native marketplace for original art from galleries and independent artists. Buyers’ AI agents search the catalogue directly, and purchases complete in chat or on a checkout page. The platform connects artists, buyers, and agents, offering a curated selection of works and seamless AI-driven transactions.
image: https://foldlaboratories.com/opengraph-image.png?10c2fb3327b8481a
layout: provider
mcp_servers:
- description: Remote MCP server at foldlaboratories.com.
  name: Fold Laboratories MCP Server
  slug: foldlaboratories-com-mcp-yml
modified: '2026-11-08'
name: Fold Laboratories
nav: Providers
network: true
overview: Fold Laboratories is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Art, Marketplace, Artificial Intelligence, Agents, and Original-Art.
random_paper: 32
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.46
  coverage:
    artifact_dirs: 9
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
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/foldlaboratories-com/foldlaboratories-com-2026-12-08T210321.png
security:
- kind: domain-security
  name: Fold Laboratories Domain Security
  slug: foldlaboratories-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: foldlaboratories-com
tags:
- Art
- Marketplace
- Artificial Intelligence
- Agents
- Original-Art
- Company
website: https://foldlaboratories.com/
---
