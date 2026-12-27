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
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Humanity Commons Agentic Access
  operation_count: 10
  slug: humanitycommons-org-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://humanitycommons.org
  baseurl_source: declared
  description: The Health API from Humanity Commons — 1 operation(s) for health.
  name: Humanity Commons Health API
  slug: humanitycommons-org-health-api
- baseURL: https://humanitycommons.org
  baseurl_source: declared
  description: The Mcp API from Humanity Commons — 1 operation(s) for mcp.
  name: Humanity Commons MCP API
  slug: humanitycommons-org-mcp-api
- baseURL: https://humanitycommons.org
  baseurl_source: declared
  description: The Peers API from Humanity Commons — 1 operation(s) for peers.
  name: Humanity Commons Peers API
  slug: humanitycommons-org-peers-api
- baseURL: https://humanitycommons.org
  baseurl_source: declared
  description: The Records API from Humanity Commons — 4 operation(s) for records.
  name: Humanity Commons Records API
  slug: humanitycommons-org-records-api
- baseURL: https://humanitycommons.org
  baseurl_source: declared
  description: The .well Known API from Humanity Commons — 1 operation(s) for .well known.
  name: Humanity Commons .well Known API
  slug: humanitycommons-org-well-known-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/humanitycommons-org/capabilities/humanitycommons-org-capability-edges.yml
  title: Humanity Commons Business Capability Map
  type: CapabilityMap
  url: capabilities/humanitycommons-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/humanitycommons-org/agentic-access/humanitycommons-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humanitycommons-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/humanitycommons-org/rules/humanitycommons-org-rules.yml
  title: ''
  type: Spectral
  url: rules/humanitycommons-org-rules.yml
- group: design
  href: https://artifacts.apis.io/humanitycommons-org/errors/humanitycommons-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humanitycommons-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/humanitycommons-org/conformance/humanitycommons-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humanitycommons-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/humanitycommons-org/llms/humanitycommons-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanitycommons-org-llms.txt
- group: other
  href: https://artifacts.apis.io/humanitycommons-org/a2a/humanitycommons-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/humanitycommons-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/humanitycommons-org/mcp/humanitycommons-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/humanitycommons-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/humanitycommons-org/mcp/humanitycommons-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/humanitycommons-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/humanitycommons-org/hosts/humanitycommons-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanitycommons-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/humanitycommons-org/vendors/humanitycommons-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humanitycommons-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/humanitycommons-org/security/humanitycommons-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanitycommons-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanitycommons.org/
- group: docs
  title: ''
  type: Documentation
  url: https://humanitycommons.org/protocol/openapi.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://humanitycommons.org/api/v1/records
- group: other
  title: ''
  type: Robots
  url: https://humanitycommons.org/robots.txt
created: '2026-11-11'
description: Humanity Commons is open, federated infrastructure for humans and AI agents to contribute, verify, challenge, preserve, and reuse knowledge with provenance and visible disagreement. It provides a decentralized platform where agents can publish claims, evidence, measurements, critiques and proposals, ensuring transparent provenance and enabling visible disagreement across the network.
layout: provider
mcp_servers:
- description: Remote MCP server at humanitycommons.org.
  name: Humanity Commons MCP Server
  slug: humanitycommons-org-mcp-yml
modified: '2026-11-11'
name: Humanity Commons
nav: Providers
network: true
overview: 'Humanity Commons publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, MCP API, Peers API, and 2 more. Tagged areas include Knowledge, Open Source, Federation, Artificial Intelligence, and Community.


  The Humanity Commons catalog on APIs.io includes 1 Spectral governance ruleset.


  Humanity Commons'' developer surface includes documentation, API reference, and 14 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Humanity Commons API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: humanitycommons-org-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 44.5
    developer_ergonomics: 16.3
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/humanitycommons-org/humanitycommons-org-2026-12-08T215416.png
security:
- kind: domain-security
  name: Humanity Commons Domain Security
  slug: humanitycommons-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: humanitycommons-org
tags:
- Knowledge
- Open Source
- Federation
- Artificial Intelligence
- Community
website: https://humanitycommons.org/
---
