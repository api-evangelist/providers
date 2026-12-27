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
    agent_card: flavored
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
    event_surface_described: verified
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'IonLuz API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: IonLuz API
  slug: ionluz-com-br-api
artifact_total: 10
asyncapis:
- description: ''
  name: Ionluz Com Br Webhooks
  slug: ionluz-com-br-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ionluz-com-br/capabilities/ionluz-com-br-capability-edges.yml
  title: IonLuz Business Capability Map
  type: CapabilityMap
  url: capabilities/ionluz-com-br-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ionluz-com-br/rules/ionluz-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/ionluz-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/ionluz-com-br/json-ld/ionluz-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ionluz-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/ionluz-com-br/vocabulary/ionluz-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ionluz-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ionluz-com-br/asyncapi/ionluz-com-br-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ionluz-com-br-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ionluz-com-br/data-model/ionluz-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ionluz-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/ionluz-com-br/conformance/ionluz-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ionluz-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ionluz-com-br/llms/ionluz-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ionluz-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/ionluz-com-br/a2a/ionluz-com-br-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ionluz-com-br-a2a.yml
- group: other
  href: https://artifacts.apis.io/ionluz-com-br/hosts/ionluz-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ionluz-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/ionluz-com-br/vendors/ionluz-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ionluz-com-br-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://app.ionluz.com.br/llms.txt
- group: auth
  href: https://artifacts.apis.io/ionluz-com-br/security/ionluz-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ionluz-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ionluz.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://ionluz.com.br/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://ionluz.com.br/precos/
- group: operate
  title: ''
  type: Support
  url: https://ionluz.com.br/ajuda/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.ionluz.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.ionluz.com.br/privacidade
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.ionluz.com.br/api/mcp
  - status: 200
    url: https://ionluz.com.br/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: IonLuz provides an automated solar quotation platform for integrators, offering a white‑label solution that generates proposals, simulates savings, and integrates via a REST API and MCP tools. The service includes customizable pricing tables, AI‑assisted support, and webhooks for lead creation, proposal opening, and acceptance. It targets solar installers seeking to streamline client estimates and embed the quoting engine into their websites or CRMs.
image: https://ionluz.com.br/assets/img/og-card.png
json_schemas:
- name: PostApiV1LeadsRequest
  property_count: 10
  slug: ionluz-com-br-post-api-v1-leads-request
- name: PostApiV1QuoteRequest
  property_count: 3
  slug: ionluz-com-br-post-api-v1-quote-request
- name: PostHooksIonluzRequest
  property_count: 4
  slug: ionluz-com-br-post-hooks-ionluz-request
- name: PostHooksIonluzResponse
  property_count: 2
  slug: ionluz-com-br-post-hooks-ionluz-response
- name: PostV1LeadsResponse
  property_count: 5
  slug: ionluz-com-br-post-v1-leads-response
jsonld:
- class_count: 5
  name: Ionluz Com Br Context
  property_count: 20
  slug: ionluz-com-br-context
layout: provider
modified: '2026-11-12'
name: IonLuz
nav: Providers
network: true
overview: 'IonLuz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Automation, Quotes, and Integrator.


  The IonLuz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  IonLuz''s developer surface includes API reference, documentation, pricing, support, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: IonLuz API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: ionluz-com-br-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 26.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 26.8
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
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ionluz-com-br/ionluz-com-br-2026-12-08T221148.png
security:
- kind: domain-security
  name: IonLuz Domain Security
  slug: ionluz-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ionluz-com-br
tags:
- Solar
- Automation
- Quotes
- Integrator
website: https://ionluz.com.br/
---
