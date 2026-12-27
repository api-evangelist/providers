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
  score: 14.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vaguslab-net/llms/vaguslab-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaguslab-net-llms.txt
- group: other
  href: https://artifacts.apis.io/vaguslab-net/a2a/vaguslab-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vaguslab-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vaguslab-net/mcp/vaguslab-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vaguslab-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vaguslab-net/well-known/vaguslab-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vaguslab-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/vaguslab-net/hosts/vaguslab-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaguslab-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaguslab-net/vendors/vaguslab-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vaguslab-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaguslab.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaguslab.net/privacy/
- group: auth
  href: https://artifacts.apis.io/vaguslab-net/security/vaguslab-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaguslab-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaguslab.net/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://vaguslab.net/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vagus Lab is a research and review platform focused on vagus nerve stimulation (VNS) devices and their applications for stress, mood, sleep, cognition, and health. The site provides detailed comparisons, guides, and articles on VNS technologies, covering topics such as device performance, clinical evidence, and user experiences, aiming to help consumers and clinicians make informed decisions.
image: https://vaguslab.net/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at vaguslab.net.
  name: Vagus Lab MCP Server
  slug: vaguslab-net-mcp-yml
modified: '2026-11-27'
name: Vagus Lab
nav: Providers
network: true
overview: Vagus Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Medical Devices, Research, Reviews, and Vagus Nerve Stimulation.
random_paper: 25
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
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
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vagus Lab Domain Security
  slug: vaguslab-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vaguslab-net
tags:
- Health
- Medical Devices
- Research
- Reviews
- Vagus Nerve Stimulation
website: https://vaguslab.net/
---
