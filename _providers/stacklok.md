---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 2
  name: Stacklok Agentic Access
  operation_count: 82
  slug: stacklok-agentic-access
  summary_line: 82 operations · 38 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The clients API from Stacklok — 5 operation(s) for clients.
  name: Stacklok Clients API
  slug: stacklok-clients-api
- description: The discovery API from Stacklok — 1 operation(s) for discovery.
  name: Stacklok Discovery API
  slug: stacklok-discovery-api
- description: The groups API from Stacklok — 2 operation(s) for groups.
  name: Stacklok Groups API
  slug: stacklok-groups-api
- description: The logs API from Stacklok — 2 operation(s) for logs.
  name: Stacklok Logs API
  slug: stacklok-logs-api
- description: The registry API from Stacklok — 10 operation(s) for registry.
  name: Stacklok Registry API
  slug: stacklok-registry-api
- description: The registry-servers API from Stacklok — 2 operation(s) for registry-servers.
  name: Stacklok Registry Servers API
  slug: stacklok-registry-servers-api
- description: The registry-skills API from Stacklok — 2 operation(s) for registry-skills.
  name: Stacklok Registry Skills API
  slug: stacklok-registry-skills-api
- description: The secrets API from Stacklok — 4 operation(s) for secrets.
  name: Stacklok Secrets API
  slug: stacklok-secrets-api
- description: The skills API from Stacklok — 12 operation(s) for skills.
  name: Stacklok Skills API
  slug: stacklok-skills-api
- description: The system API from Stacklok — 3 operation(s) for system.
  name: Stacklok System API
  slug: stacklok-system-api
- description: The version API from Stacklok — 1 operation(s) for version.
  name: Stacklok Version API
  slug: stacklok-version-api
- description: The workloads API from Stacklok — 13 operation(s) for workloads.
  name: Stacklok Workloads API
  slug: stacklok-workloads-api
- description: The Entries API from Stacklok — 3 operation(s) for entries.
  name: Stacklok Entries API
  slug: stacklok-entries-api
- description: The Me API from Stacklok — 1 operation(s) for me.
  name: Stacklok Me API
  slug: stacklok-me-api
- description: The Registries API from Stacklok — 3 operation(s) for registries.
  name: Stacklok Registries API
  slug: stacklok-registries-api
- description: The Sources API from Stacklok — 3 operation(s) for sources.
  name: Stacklok Sources API
  slug: stacklok-sources-api
artifact_total: 35
collections:
- collection_type: open
  name: ToolHive Registry clients API
  slug: open-stacklok-clients-api
- collection_type: open
  name: ToolHive Registry clients discovery API
  slug: open-stacklok-discovery-api
- collection_type: open
  name: ToolHive Registry clients groups API
  slug: open-stacklok-groups-api
- collection_type: open
  name: ToolHive Registry clients logs API
  slug: open-stacklok-logs-api
- collection_type: open
  name: ToolHive clients registry API
  slug: open-stacklok-registry-api
- collection_type: open
  name: ToolHive Registry clients registry-servers API
  slug: open-stacklok-registry-servers-api
- collection_type: open
  name: ToolHive Registry clients registry-skills API
  slug: open-stacklok-registry-skills-api
- collection_type: open
  name: ToolHive Registry clients secrets API
  slug: open-stacklok-secrets-api
- collection_type: open
  name: ToolHive Registry clients skills API
  slug: open-stacklok-skills-api
- collection_type: open
  name: ToolHive Registry clients system API
  slug: open-stacklok-system-api
- collection_type: open
  name: ToolHive Registry clients v1 API
  slug: open-stacklok-v1-api
- collection_type: open
  name: ToolHive Registry clients version API
  slug: open-stacklok-version-api
- collection_type: open
  name: ToolHive Registry clients workloads API
  slug: open-stacklok-workloads-api
common:
- group: auth
  href: https://artifacts.apis.io/stacklok/security/stacklok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stacklok-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://stacklok.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://stacklok.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/stacklok/capabilities/stacklok-capability-edges.yml
  title: Stacklok Business Capability Map
  type: CapabilityMap
  url: capabilities/stacklok-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stacklok/skills/stacklok-discover-and-run-mcp-server.md
  title: ''
  type: AgentSkill
  url: skills/stacklok-discover-and-run-mcp-server.md
- group: agent
  href: https://artifacts.apis.io/stacklok/mcp/stacklok-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stacklok-mcp.yml
- group: other
  href: https://artifacts.apis.io/stacklok/overlays/stacklok-registry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stacklok-registry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/stacklok/a2a/stacklok-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/stacklok-a2a.yml
- group: company
  title: ''
  type: Website
  url: https://www.stacklok.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.stacklok.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://stacklok.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: 'Stacklok is a company surfaced as a portfolio company of accel, bain-capital-ventures and added to the API Evangelist network as a stub for enrichment. Sector: open-source. This profile is a lead awaiting the enrichment pipeline.'
layout: provider
modified: '2026-10-06'
name: Stacklok
nav: Providers
network: true
overview: 'Stacklok publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Clients API, Discovery API, Groups API, and 13 more. Tagged areas include Company, Open Source, and A2A.


  The Stacklok catalog on APIs.io includes 1 Spectral governance ruleset.


  Stacklok''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Stacklok API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 11
  slug: stacklok-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 22.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 28
    catalog_earned: 24.5
    catalog_earned_first_party: 0.0
    catalog_gap: 90.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 52.8
    developer_ergonomics: 13.4
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 22.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/stacklok/stacklok-2026-09-02T160704.png
security:
- kind: authentication
  name: Stacklok Authentication
  slug: stacklok-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Stacklok Domain Security
  slug: stacklok-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Discover and run an MCP server with ToolHive
  slug: stacklok-discover-and-run-mcp-server
  url: https://artifacts.apis.io/stacklok/skills/stacklok-discover-and-run-mcp-server.md
- name: Publish and govern an MCP registry entry
  slug: stacklok-publish-registry-entry
  url: https://artifacts.apis.io/stacklok/skills/stacklok-publish-registry-entry.md
slug: stacklok
tags:
- Company
- Open Source
- A2A
website: https://www.stacklok.com/
---
