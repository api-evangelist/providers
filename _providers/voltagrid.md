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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Voltagrid Agentic Access
  operation_count: 1
  slug: voltagrid-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: http://api.prod.voltagrid.com/v1
  baseurl_source: declared
  description: The Telemetry API from Voltagrid, for telemetry.
  name: Voltagrid Telemetry API
  slug: voltagrid-telemetry-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/voltagrid/vendors/voltagrid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voltagrid-vendors.yml
- group: agent
  href: https://artifacts.apis.io/voltagrid/agentic-access/voltagrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voltagrid-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/voltagrid/rules/voltagrid-rules.yml
  title: ''
  type: Spectral
  url: rules/voltagrid-rules.yml
- group: design
  href: https://artifacts.apis.io/voltagrid/json-ld/voltagrid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voltagrid-context.jsonld
- group: design
  href: https://artifacts.apis.io/voltagrid/vocabulary/voltagrid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voltagrid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voltagrid/data-model/voltagrid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voltagrid-data-model.yml
- group: operate
  href: https://artifacts.apis.io/voltagrid/changelog/voltagrid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voltagrid-changelog.yml
- group: design
  href: https://artifacts.apis.io/voltagrid/conformance/voltagrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voltagrid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voltagrid/llms/voltagrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voltagrid-llms.txt
- group: other
  href: https://artifacts.apis.io/voltagrid/hosts/voltagrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voltagrid-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://voltagrid.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.voltagrid.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.voltagrid.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.voltagrid.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.voltagrid.com/
- group: auth
  href: https://artifacts.apis.io/voltagrid/authentication/voltagrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voltagrid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voltagrid/security/voltagrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltagrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voltagrid.com
created: '2026-12-17'
description: Voltagrid (styled as VoltaGrid) provides a cloud‑based platform for managing and optimizing distributed energy resources, including solar, battery storage, and electric vehicle charging. Their API enables developers to retrieve real‑time grid data, submit load‑balancing commands, and integrate IoT devices for smart energy management. The company focuses on sustainability, grid resilience, and offering tools for utilities and enterprises to build energy‑aware applications.
json_schemas:
- name: Summary
  property_count: 3
  slug: voltagrid-summary
jsonld:
- class_count: 1
  name: Voltagrid Context
  property_count: 3
  slug: voltagrid-context
layout: provider
modified: '2026-12-17'
name: Voltagrid
nav: Providers
network: true
overview: 'Voltagrid publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Telemetry API. Tagged areas include Company, Energy, IoT, Sustainability, and Grid.


  The Voltagrid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voltagrid''s developer surface includes changelog, API reference, getting-started guide, documentation, authentication, and 13 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Voltagrid API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: voltagrid-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    base: 35.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.51
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 39.5
    discoverability: 71.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Voltagrid Authentication
  slug: voltagrid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Voltagrid Domain Security
  slug: voltagrid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: voltagrid
tags:
- Company
- Energy
- IoT
- Sustainability
- Grid
website: https://voltagrid.com
---
