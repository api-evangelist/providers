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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    operation_distinctiveness: mostly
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
  score: 20.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Tandem Engine tools and commands.
  name: Tandem Engine API
  slug: tandem-engine-api
- baseURL: https://test.tandem.ac
  baseurl_source: declared
  description: Tandem API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tandem API
  slug: tandem-ac-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/tandem-ac/capabilities/tandem-ac-capability-edges.yml
  title: Tandem Business Capability Map
  type: CapabilityMap
  url: capabilities/tandem-ac-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tandem-ac/rules/tandem-ac-rules.yml
  title: ''
  type: Spectral
  url: rules/tandem-ac-rules.yml
- group: design
  href: https://artifacts.apis.io/tandem-ac/json-ld/tandem-ac-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tandem-ac-context.jsonld
- group: design
  href: https://artifacts.apis.io/tandem-ac/vocabulary/tandem-ac-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tandem-ac-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tandem-ac/data-model/tandem-ac-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tandem-ac-data-model.yml
- group: build
  href: https://artifacts.apis.io/tandem-ac/cli/tandem-ac-cli.yml
  title: ''
  type: CLI
  url: cli/tandem-ac-cli.yml
- group: auth
  href: https://artifacts.apis.io/tandem-ac/authentication/tandem-ac-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tandem-ac-authentication.yml
- group: design
  href: https://artifacts.apis.io/tandem-ac/conformance/tandem-ac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tandem-ac-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tandem-ac/llms/tandem-ac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tandem-ac-llms.txt
- group: agent
  href: https://artifacts.apis.io/tandem-ac/mcp/tandem-ac-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tandem-ac-mcp.yml
- group: other
  href: https://artifacts.apis.io/tandem-ac/hosts/tandem-ac-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tandem-ac-hosts.yml
- group: other
  href: https://artifacts.apis.io/tandem-ac/vendors/tandem-ac-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tandem-ac-vendors.yml
- group: build
  href: https://artifacts.apis.io/tandem-ac/packages/tandem-ac-packages.yml
  title: ''
  type: SDKs
  url: packages/tandem-ac-packages.yml
- group: build
  href: https://artifacts.apis.io/tandem-ac/packages/tandem-ac-packages.yml
  title: ''
  type: Packages
  url: packages/tandem-ac-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tandem.ac/reference/tools/
- group: auth
  href: https://artifacts.apis.io/tandem-ac/security/tandem-ac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tandem-ac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tandem.ac/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tandem.ac/
- group: company
  title: ''
  type: Blog
  url: https://tandem.ac/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/frumu-ai
created: '2026-11-26'
description: Tandem provides a governance runtime that controls AI agents when they interact with real tools, code, customer data, and production systems. It enforces scope, data access, tool policies, and human‑in‑the‑loop approvals, while recording audit evidence for each action. The platform is open‑core, self‑hostable, and licensed for commercial production use by Frumu LTD.
image: https://tandem.ac/og-image.png?v=2
json_schemas:
- name: GetAgentTeamApprovalsResponse
  property_count: 2
  slug: tandem-ac-get-agent-team-approvals-response
- name: GetAgentTeamMissionsResponse
  property_count: 10
  slug: tandem-ac-get-agent-team-missions-response
- name: PostAgentTeamSpawnRequest
  property_count: 7
  slug: tandem-ac-post-agent-team-spawn-request
- name: PostAgentTeamSpawnResponse
  property_count: 10
  slug: tandem-ac-post-agent-team-spawn-response
- name: PostMemoryImportRequest
  property_count: 6
  slug: tandem-ac-post-memory-import-request
- name: PostMemoryImportResponse
  property_count: 4
  slug: tandem-ac-post-memory-import-response
jsonld:
- class_count: 18
  name: Tandem Ac Context
  property_count: 46
  slug: tandem-ac-context
layout: provider
mcp_servers:
- description: Remote MCP server at tandem.ac.
  name: Tandem MCP Server
  slug: tandem-ac-mcp-yml
modified: '2026-11-26'
name: Tandem
nav: Providers
network: true
overview: 'Tandem is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Governance, Runtime, Audit, Enterprise AI, and Tool Access.


  The Tandem catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tandem''s developer surface includes CLI, authentication, API reference, documentation, engineering blog, and 15 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Tandem API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 3
  slug: tandem-ac-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 26.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.72
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 25.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tandem Authentication
  slug: tandem-ac-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tandem Domain Security
  slug: tandem-ac-domain-security
  summary_line: TLSv1.3
slug: tandem-ac
tags:
- AI Governance
- Runtime
- Audit
- Enterprise AI
- Tool Access
website: https://tandem.ac/
---
