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
    agent_card: conformant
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP access for Neura Relay allowing review of AI-agent actions before execution.
  name: Neura Relay MCP
  slug: neura-relay-mcp
- description: 'Neura Relay API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Neura Relay API
  slug: neurarelay-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/neurarelay-com/rules/neurarelay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/neurarelay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/neurarelay-com/json-ld/neurarelay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neurarelay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/neurarelay-com/vocabulary/neurarelay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neurarelay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neurarelay-com/data-model/neurarelay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neurarelay-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/neurarelay-com/conformance/neurarelay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neurarelay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neurarelay-com/llms/neurarelay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neurarelay-com-llms.txt
- group: other
  href: https://artifacts.apis.io/neurarelay-com/a2a/neurarelay-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/neurarelay-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/neurarelay-com/well-known/neurarelay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neurarelay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/neurarelay-com/hosts/neurarelay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neurarelay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/neurarelay-com/vendors/neurarelay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neurarelay-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/neurarelay-com/packages/neurarelay-com-packages.yml
  title: ''
  type: Packages
  url: packages/neurarelay-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neurarelay.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.neurarelay.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neurarelay.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.neurarelay.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/neurarelay-com/security/neurarelay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurarelay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neurarelay.com/
coverage:
  checked: '2026-11-19'
  detail: MCP documentation is a JavaScript-rendered page with no machine‑readable OpenAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.neurarelay.com/developers/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Neura Relay provides a control system for AI actions, allowing operators, organizations, and builders to review and manage consequential AI decisions before execution. The platform offers tools for identity, policy, context evidence, and runtime enforcement, enabling transparent, accountable AI deployments across enterprises.
json_schemas:
- name: PostMcpRequest
  property_count: 5
  slug: neurarelay-com-post-mcp-request
jsonld:
- class_count: 1
  name: Neurarelay Com Context
  property_count: 5
  slug: neurarelay-com-context
layout: provider
modified: '2026-11-19'
name: Neura Relay
nav: Providers
network: true
overview: 'Neura Relay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Control, Platform, Enterprise, and Neura Relay.


  The Neura Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Neura Relay API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: neurarelay-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 19.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 20.6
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neura Relay Domain Security
  slug: neurarelay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neurarelay-com
tags:
- Artificial Intelligence
- Control
- Platform
- Enterprise
- Neura Relay
website: https://neurarelay.com/
---
