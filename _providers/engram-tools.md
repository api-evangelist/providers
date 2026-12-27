---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Engram API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Engram API
  slug: engram-tools-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/engram-tools/capabilities/engram-tools-capability-edges.yml
  title: Engram Business Capability Map
  type: CapabilityMap
  url: capabilities/engram-tools-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/engram-tools/plans/engram-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engram-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/engram-tools/rules/engram-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/engram-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/engram-tools/json-ld/engram-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/engram-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/engram-tools/vocabulary/engram-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/engram-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/engram-tools/data-model/engram-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/engram-tools-data-model.yml
- group: design
  href: https://artifacts.apis.io/engram-tools/conformance/engram-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/engram-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/engram-tools/llms/engram-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engram-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/engram-tools/well-known/engram-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/engram-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/engram-tools/hosts/engram-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engram-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/engram-tools/vendors/engram-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engram-tools-vendors.yml
- group: build
  href: https://artifacts.apis.io/engram-tools/packages/engram-tools-packages.yml
  title: ''
  type: SDKs
  url: packages/engram-tools-packages.yml
- group: build
  href: https://artifacts.apis.io/engram-tools/packages/engram-tools-packages.yml
  title: ''
  type: Packages
  url: packages/engram-tools-packages.yml
- group: auth
  href: https://artifacts.apis.io/engram-tools/security/engram-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engram-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engram.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://engram.tools/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://engram.tools/en
- group: commercial
  title: ''
  type: Pricing
  url: https://engram.tools/en#pricing
- group: operate
  title: ''
  type: Support
  url: https://engram.tools/en#support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engram.tools/privacy
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://engram.tools/en/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Engram provides AI agents with persistent, searchable memory across sessions, teams, and repositories. It offers MCP tools for storing context, retrieving proven decisions, and integrating with various LLMs, enabling agents to maintain continuity and improve productivity.
image: https://engram.tools/api/og?v=share-20260622
json_schemas:
- name: GetApiV1CapabilitiesResponse
  property_count: 4
  slug: engram-tools-get-api-v1-capabilities-response
jsonld:
- class_count: 1
  name: Engram Tools Context
  property_count: 4
  slug: engram-tools-context
layout: provider
modified: '2026-11-06'
name: Engram
nav: Providers
network: true
overview: 'Engram is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, MCP, Tools, and Agents.


  The Engram catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Engram''s developer surface includes documentation, pricing, support, and 17 more developer resources.'
plans:
- name: Engram Plans Pricing
  plan_count: 4
  slug: engram-tools-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Engram API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: engram-tools-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 26.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.82
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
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
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Engram Domain Security
  slug: engram-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: engram-tools
tags:
- Artificial Intelligence
- Memory
- MCP
- Tools
- Agents
website: https://engram.tools/
---
