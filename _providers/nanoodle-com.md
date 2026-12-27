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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 14.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Nanoodle provides AI workflow tooling and Model Context Protocol (MCP) integration, enabling developers to build visual AI pipelines and connect agents to hosted workflows.
  name: Nanoodle API
  slug: nanoodle-api
- description: 'nanoodle API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: nanoodle API
  slug: nanoodle-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/nanoodle-com/capabilities/nanoodle-com-capability-edges.yml
  title: nanoodle Business Capability Map
  type: CapabilityMap
  url: capabilities/nanoodle-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/nanoodle-com/rules/nanoodle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nanoodle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nanoodle-com/json-ld/nanoodle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nanoodle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nanoodle-com/vocabulary/nanoodle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nanoodle-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nanoodle-com/data-model/nanoodle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nanoodle-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/nanoodle-com/cli/nanoodle-com-cli.yml
  title: ''
  type: CLI
  url: cli/nanoodle-com-cli.yml
- group: design
  href: https://artifacts.apis.io/nanoodle-com/conformance/nanoodle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanoodle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nanoodle-com/llms/nanoodle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanoodle-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nanoodle-com/hosts/nanoodle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nanoodle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nanoodle-com/vendors/nanoodle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nanoodle-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://nanoodle.com/changelog
- group: auth
  href: https://artifacts.apis.io/nanoodle-com/security/nanoodle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanoodle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanoodle.com/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 404
    url: https://api.nanoodle.com/openapi.json
  - status: 404
    url: https://api.nanoodle.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nanoodle provides AI workflow tooling and Model Context Protocol (MCP) integration, enabling developers to build visual AI pipelines with NanoGPT and connect agents to hosted workflows as tools. The platform offers a skill for terminal-based workflow design, supports multiple AI models, and hosts prebuilt skill libraries. Nanoodle aims to simplify AI application development through an intuitive web interface and robust API ecosystem.
image: https://nanoodle.com/og-card.png
json_schemas:
- name: PostCreatorsCheckRequest
  property_count: 3
  slug: nanoodle-com-post-creators-check-request
- name: PostCreatorsWorkflowsRequest
  property_count: 3
  slug: nanoodle-com-post-creators-workflows-request
jsonld:
- class_count: 2
  name: Nanoodle Com Context
  property_count: 3
  slug: nanoodle-com-context
layout: provider
modified: '2026-11-19'
name: nanoodle
nav: Providers
network: true
overview: 'nanoodle is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workflows, MCP, Tools, and Platform.


  The nanoodle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nanoodle''s developer surface includes CLI, changelog, and 11 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: nanoodle API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: nanoodle-com-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 18.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.59
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: nanoodle Domain Security
  slug: nanoodle-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nanoodle-com
tags:
- Artificial Intelligence
- Workflows
- MCP
- Tools
- Platform
website: https://nanoodle.com/
---
