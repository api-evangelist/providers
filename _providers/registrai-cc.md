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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Registrai Agentic Access
  operation_count: 8
  slug: registrai-cc-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://builder.registrai.cc/api/v1
  baseurl_source: declared
  description: The Indices API from Registrai — 2 operation(s) for indices.
  name: Registrai Indices API
  slug: registrai-cc-indices-api
- baseURL: https://builder.registrai.cc/api/v1
  baseurl_source: declared
  description: The Members API from Registrai — 4 operation(s) for members.
  name: Registrai Members API
  slug: registrai-cc-members-api
- baseURL: https://builder.registrai.cc/api/v1
  baseurl_source: declared
  description: The Paid API from Registrai — 2 operation(s) for paid.
  name: Registrai Paid API
  slug: registrai-cc-paid-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/registrai-cc/capabilities/registrai-cc-capability-edges.yml
  title: Registrai Business Capability Map
  type: CapabilityMap
  url: capabilities/registrai-cc-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/registrai-cc/vocabulary/registrai-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/registrai-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/registrai-cc/data-model/registrai-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/registrai-cc-data-model.yml
- group: agent
  href: https://artifacts.apis.io/registrai-cc/agentic-access/registrai-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/registrai-cc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/registrai-cc/rules/registrai-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/registrai-cc-rules.yml
- group: agent
  href: https://artifacts.apis.io/registrai-cc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/registrai-cc/errors/registrai-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/registrai-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/registrai-cc/conformance/registrai-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/registrai-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/registrai-cc/llms/registrai-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/registrai-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/registrai-cc/mcp/registrai-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/registrai-cc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/registrai-cc/well-known/registrai-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/registrai-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/registrai-cc/hosts/registrai-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/registrai-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/registrai-cc/vendors/registrai-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/registrai-cc-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/registrai-multichain
- group: auth
  href: https://artifacts.apis.io/registrai-cc/security/registrai-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/registrai-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://registrai.cc/
created: '2026-11-22'
description: Registrai provides Arc ecosystem data, offering a public directory of projects building on the Arc blockchain. It supplies hourly indices, data APIs, and MCP endpoints that expose verified information about apps, wallets, exchanges, and infrastructure on Arc. The platform aims to deliver transparent, source‑backed facts for developers, agents, and AI assistants, with free and paid plans for deeper data access.
image: https://registrai.cc/social/registrai-og.png
json_schemas:
- name: IndexHourly
  property_count: 0
  slug: registrai-cc-index-hourly
- name: Indices
  property_count: 0
  slug: registrai-cc-indices
- name: MemberHourly
  property_count: 0
  slug: registrai-cc-member-hourly
- name: MembersHourly
  property_count: 0
  slug: registrai-cc-members-hourly
- name: MembersNew
  property_count: 0
  slug: registrai-cc-members-new
- name: Members
  property_count: 0
  slug: registrai-cc-members
layout: provider
mcp_servers:
- description: Remote MCP server at builder.registrai.cc.
  name: Registrai MCP Server
  slug: registrai-cc-mcp-yml
modified: '2026-11-22'
name: Registrai
nav: Providers
network: true
overview: 'Registrai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Indices API, Members API, and Paid API. Tagged areas include Data, Blockchain, Directory, and Arc.


  The Registrai catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Registrai API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: registrai-cc-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 25.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.56
  coverage:
    artifact_dirs: 21
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.1
    developer_ergonomics: 6.3
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Registrai Domain Security
  slug: registrai-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: registrai-cc-data
  slug: registrai-cc-data
  url: https://artifacts.apis.io/registrai-cc/skills/registrai-cc-data.md
slug: registrai-cc
tags:
- Data
- Blockchain
- Directory
- Arc
website: https://registrai.cc/
---
