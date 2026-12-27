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
    auth_clarity: bearer
    cli: na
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Refetch provides web fetching, markdown conversion, JSON‑LD extraction, search and company news endpoints as documented at https://www.refetch.cloud/docs.
  name: Refetch API
  slug: refetch-api
- description: 'Refetch API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Refetch API
  slug: refetch-cloud-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/refetch-cloud/capabilities/refetch-cloud-capability-edges.yml
  title: Refetch Business Capability Map
  type: CapabilityMap
  url: capabilities/refetch-cloud-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/refetch-cloud/vendors/refetch-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/refetch-cloud-vendors.yml
- group: design
  href: https://artifacts.apis.io/refetch-cloud/rules/refetch-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/refetch-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/refetch-cloud/json-ld/refetch-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/refetch-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/refetch-cloud/vocabulary/refetch-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/refetch-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/refetch-cloud/data-model/refetch-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/refetch-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/refetch-cloud/conformance/refetch-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/refetch-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/refetch-cloud/llms/refetch-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/refetch-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/refetch-cloud/hosts/refetch-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/refetch-cloud-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.refetch.cloud/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.refetch.cloud/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.refetch.cloud/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.refetch.cloud/docs
- group: auth
  href: https://artifacts.apis.io/refetch-cloud/security/refetch-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refetch-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://refetch.cloud/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages provide only HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.refetch.cloud/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Refetch provides reliable web fetching services for AI agents and automation. It offers endpoints to retrieve web pages as raw HTML, clean Markdown, or JSON‑LD, as well as search APIs for news and web content. The service routes requests through a globally distributed infrastructure, handling retries and block detection while keeping the caller’s IP hidden. Documentation is available at the root path, and usage, limits, and pricing information are exposed via dedicated endpoints.
json_schemas:
- name: GetResponse
  property_count: 8
  slug: refetch-cloud-get-response
jsonld:
- class_count: 1
  name: Refetch Cloud Context
  property_count: 6
  slug: refetch-cloud-context
layout: provider
modified: '2026-11-22'
name: Refetch
nav: Providers
network: true
overview: 'Refetch is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Web Fetching, Automation, and Data Extraction.


  The Refetch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Refetch''s developer surface includes pricing, documentation, and 13 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Refetch API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: refetch-cloud-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.79
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Refetch Domain Security
  slug: refetch-cloud-domain-security
  summary_line: TLSv1.3
slug: refetch-cloud
tags:
- Company
- Artificial Intelligence
- Web Fetching
- Automation
- Data Extraction
website: https://refetch.cloud/
---
