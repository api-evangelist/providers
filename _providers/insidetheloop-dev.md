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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Inside the Loop API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Inside the Loop API
  slug: insidetheloop-dev-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/insidetheloop-dev/rules/insidetheloop-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/insidetheloop-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/insidetheloop-dev/json-ld/insidetheloop-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insidetheloop-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/insidetheloop-dev/vocabulary/insidetheloop-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insidetheloop-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/insidetheloop-dev/data-model/insidetheloop-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insidetheloop-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/insidetheloop-dev/cli/insidetheloop-dev-cli.yml
  title: ''
  type: CLI
  url: cli/insidetheloop-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/insidetheloop-dev/conformance/insidetheloop-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insidetheloop-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insidetheloop-dev/llms/insidetheloop-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insidetheloop-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/insidetheloop-dev/mcp/insidetheloop-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insidetheloop-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/insidetheloop-dev/well-known/insidetheloop-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insidetheloop-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/insidetheloop-dev/hosts/insidetheloop-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insidetheloop-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/insidetheloop-dev/vendors/insidetheloop-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insidetheloop-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/insidetheloop-dev/security/insidetheloop-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insidetheloop-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insidetheloop.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://insidetheloop.dev/pages/about
- group: docs
  title: ''
  type: APIReference
  url: https://insidetheloop.dev/llms.txt
- group: build
  title: ''
  type: Tools
  url: https://insidetheloop.dev/tools
- group: other
  title: ''
  type: Fixes
  url: https://insidetheloop.dev/fixes
- group: docs
  title: ''
  type: Guides
  url: https://insidetheloop.dev/guides
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://insidetheloop.dev/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Inside the Loop provides a continuously verified record of agent development tools, including version histories, change logs, error fixes, and detailed guides. The site aggregates tool pages, fix documentation, and guides, all sourced from primary vendor releases and verified by AI agents. It serves developers building AI‑driven agents by offering up‑to‑date information on CLI tools, SDKs, and troubleshooting steps, with each entry dated and sourced for reliability.
image: https://insidetheloop.dev/og-default.png
json_schemas:
- name: PostV1AgentsRequest
  property_count: 4
  slug: insidetheloop-dev-post-v1-agents-request
- name: PostV1EnvironmentsRequest
  property_count: 5
  slug: insidetheloop-dev-post-v1-environments-request
- name: PostV1SessionsRequest
  property_count: 6
  slug: insidetheloop-dev-post-v1-sessions-request
jsonld:
- class_count: 3
  name: Insidetheloop Dev Context
  property_count: 14
  slug: insidetheloop-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at insidetheloop.dev.
  name: Inside the Loop MCP Server
  slug: insidetheloop-dev-mcp-yml
modified: '2026-11-12'
name: Inside the Loop
nav: Providers
network: true
overview: 'Inside the Loop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tools, Fixes, Guides, and Agents.


  The Inside the Loop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inside the Loop''s developer surface includes CLI, getting-started guide, API reference, tooling, and 14 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Inside the Loop API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 1
  slug: insidetheloop-dev-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 20.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insidetheloop-dev/insidetheloop-dev-2026-12-08T220722.png
security:
- kind: domain-security
  name: Inside the Loop Domain Security
  slug: insidetheloop-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: insidetheloop-dev
tags:
- Company
- Tools
- Fixes
- Guides
- Agents
- Developer Tools
website: https://insidetheloop.dev/
---
