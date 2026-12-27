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
    agent_card: near-conformant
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only trust check API providing trustDecision for AI agents.
  name: AgentTrust API
  slug: agenttrust-api
- description: 'AgentTrust API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: AgentTrust API
  slug: getagenttrust-com-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/getagenttrust-com/capabilities/getagenttrust-com-capability-edges.yml
  title: AgentTrust Business Capability Map
  type: CapabilityMap
  url: capabilities/getagenttrust-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/getagenttrust-com/rules/getagenttrust-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getagenttrust-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getagenttrust-com/json-ld/getagenttrust-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getagenttrust-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getagenttrust-com/vocabulary/getagenttrust-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getagenttrust-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getagenttrust-com/data-model/getagenttrust-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getagenttrust-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getagenttrust-com/conformance/getagenttrust-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getagenttrust-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getagenttrust-com/llms/getagenttrust-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getagenttrust-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getagenttrust-com/a2a/getagenttrust-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getagenttrust-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/getagenttrust-com/hosts/getagenttrust-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getagenttrust-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getagenttrust-com/vendors/getagenttrust-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getagenttrust-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getagenttrust-com/packages/getagenttrust-com-packages.yml
  title: ''
  type: Packages
  url: packages/getagenttrust-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@getagenttrust/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getagenttrust.com/privacy
- group: start
  title: ''
  type: Login
  url: https://getagenttrust.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://getagenttrust.com/docs
- group: auth
  href: https://artifacts.apis.io/getagenttrust-com/security/getagenttrust-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getagenttrust-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getagenttrust.com/
created: '2026-11-09'
description: AgentTrust provides trust infrastructure for AI agents, offering a read‑only, no‑API‑key trust check that returns a machine‑readable trustDecision based on observed reliability evidence. It helps developers verify agent endpoints before invocation, ensuring reliability and security through transparent trust metrics and evidence.
json_schemas:
- name: GetApiMcpResponse
  property_count: 1
  slug: getagenttrust-com-get-api-mcp-response
- name: GetApiV1AgentsResponse
  property_count: 19
  slug: getagenttrust-com-get-api-v1-agents-response
- name: PostApiMcpPublicRequest
  property_count: 4
  slug: getagenttrust-com-post-api-mcp-public-request
jsonld:
- class_count: 3
  name: Getagenttrust Com Context
  property_count: 23
  slug: getagenttrust-com-context
layout: provider
modified: '2026-11-09'
name: AgentTrust
nav: Providers
network: true
overview: 'AgentTrust is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trust, Infrastructure, Security, and Monitoring.


  The AgentTrust catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentTrust''s developer surface includes documentation and 16 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: AgentTrust API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: getagenttrust-com-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 15.1
      score: 7.1
      weight: 0.15
    base: 20.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 19.0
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
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getagenttrust-com/getagenttrust-com-2026-12-08T211939.png
security:
- kind: domain-security
  name: AgentTrust Domain Security
  slug: getagenttrust-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getagenttrust-com
tags:
- Artificial Intelligence
- Trust
- Infrastructure
- Security
- Monitoring
- Company
website: https://getagenttrust.com/
---
