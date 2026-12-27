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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Clippy Agentic Access
  operation_count: 10
  slug: useclippy-cc-agentic-access
  summary_line: 10 operations · 7 acting
api_count: 1
apis:
- baseURL: https://useclippy.cc
  baseurl_source: declared
  description: Read, post, edit, delete clipboard items
  name: Clippy Items API
  slug: useclippy-cc-items-api
- baseURL: https://useclippy.cc
  baseurl_source: declared
  description: Image streaming
  name: Clippy Media API
  slug: useclippy-cc-media-api
- baseURL: https://useclippy.cc
  baseurl_source: declared
  description: Create rooms, probe status, set/remove passwords
  name: Clippy Rooms API
  slug: useclippy-cc-rooms-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/useclippy-cc/agentic-access/useclippy-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/useclippy-cc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/useclippy-cc/rules/useclippy-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/useclippy-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/useclippy-cc/json-ld/useclippy-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useclippy-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/useclippy-cc/vocabulary/useclippy-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useclippy-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/useclippy-cc/data-model/useclippy-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useclippy-cc-data-model.yml
- group: design
  href: https://artifacts.apis.io/useclippy-cc/errors/useclippy-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useclippy-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useclippy-cc/conformance/useclippy-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useclippy-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useclippy-cc/llms/useclippy-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useclippy-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/useclippy-cc/mcp/useclippy-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/useclippy-cc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/useclippy-cc/well-known/useclippy-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useclippy-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/useclippy-cc/hosts/useclippy-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useclippy-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/useclippy-cc/vendors/useclippy-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useclippy-cc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/useclippy-cc/security/useclippy-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useclippy-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useclippy.cc/
created: '2026-11-27'
description: Clippy provides a cross‑device clipboard sharing service that lets users copy text, links, images and files on one screen and instantly access them on another. The web app offers room‑based collaboration without requiring sign‑up, supporting real‑time syncing, file uploads up to 10 MB, and optional password protection for private rooms. It targets individuals and teams needing seamless transfer of snippets across multiple devices.
image: https://useclippy.cc/brand-logo-256.png
json_schemas:
- name: ItemListResponse
  property_count: 4
  slug: useclippy-cc-item-list-response
- name: Item
  property_count: 10
  slug: useclippy-cc-item
- name: OkResponse
  property_count: 1
  slug: useclippy-cc-ok-response
- name: RoomCreated
  property_count: 2
  slug: useclippy-cc-room-created
jsonld:
- class_count: 4
  name: Useclippy Cc Context
  property_count: 17
  slug: useclippy-cc-context
layout: provider
mcp_servers:
- description: Remote MCP server at useclippy.cc.
  name: Clippy MCP Server
  slug: useclippy-cc-mcp-yml
modified: '2026-11-27'
name: Clippy
nav: Providers
network: true
overview: 'Clippy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Items API, Media API, and Rooms API. Tagged areas include Clipboard, Collaboration, Real-Time, File Sharing, and Productivity.


  The Clippy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Clippy API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 2
  slug: useclippy-cc-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Clippy Domain Security
  slug: useclippy-cc-domain-security
  summary_line: TLSv1.3
slug: useclippy-cc
tags:
- Clipboard
- Collaboration
- Real-Time
- File Sharing
- Productivity
website: https://useclippy.cc/
---
