---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cited, confidence‑stamped patent intelligence over US university TTO out‑licensing.
  name: IPNEX API
  slug: ipnex-api
- description: 'IPNEX API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: IPNEX API
  slug: ipnex-ai-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/ipnex-ai/capabilities/ipnex-ai-capability-edges.yml
  title: IPNEX Business Capability Map
  type: CapabilityMap
  url: capabilities/ipnex-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ipnex-ai/plans/ipnex-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipnex-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ipnex-ai/rules/ipnex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ipnex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ipnex-ai/json-ld/ipnex-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipnex-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipnex-ai/vocabulary/ipnex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipnex-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ipnex-ai/data-model/ipnex-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipnex-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ipnex-ai/conformance/ipnex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipnex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipnex-ai/llms/ipnex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipnex-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ipnex-ai/hosts/ipnex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipnex-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipnex-ai/vendors/ipnex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipnex-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ipnex-ai/security/ipnex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipnex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipnex.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipnex.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipnex.ai/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://ipnex.ai/pricing
created: '2026-11-12'
description: IPNEX provides AI‑driven licensable US university patent intelligence. It surfaces cited patent data, confidence scores and licensing availability, helping founders and investors assess university IP before costly legal work. The platform offers searchable catalogs, pricing plans, and a live MCP interface for AI agents.
json_schemas:
- name: PostAskRequest
  property_count: 1
  slug: ipnex-ai-post-ask-request
- name: PostMcpRequest
  property_count: 4
  slug: ipnex-ai-post-mcp-request
jsonld:
- class_count: 2
  name: Ipnex Ai Context
  property_count: 5
  slug: ipnex-ai-context
layout: provider
modified: '2026-11-12'
name: IPNEX
nav: Providers
network: true
overview: 'IPNEX is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Patents, Licensing, and University.


  The IPNEX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IPNEX''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: IPNEX Plans Pricing
  plan_count: 4
  slug: ipnex-ai-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: IPNEX API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: ipnex-ai-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 18.4
      score: 12.2
      weight: 0.15
    base: 24.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 23.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipnex-ai/ipnex-ai-2026-12-08T221219.png
security:
- kind: domain-security
  name: IPNEX Domain Security
  slug: ipnex-ai-domain-security
  summary_line: TLSv1.3
slug: ipnex-ai
tags:
- Company
- Artificial Intelligence
- Patents
- Licensing
- University
website: https://ipnex.ai/
---
