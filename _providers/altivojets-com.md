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
- description: API for accessing flight data, pricing estimates, and aircraft information. Documentation is at the developer portal but no machine‑readable spec was found.
  name: Altivo Jets API
  slug: altivo-jets-api
- description: 'Altivo Jets API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: Altivo Jets API
  slug: altivojets-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/altivojets-com/capabilities/altivojets-com-capability-edges.yml
  title: Altivo Jets Business Capability Map
  type: CapabilityMap
  url: capabilities/altivojets-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/altivojets-com/rules/altivojets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/altivojets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/altivojets-com/json-ld/altivojets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/altivojets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/altivojets-com/vocabulary/altivojets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/altivojets-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/altivojets-com/data-model/altivojets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altivojets-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/altivojets-com/conformance/altivojets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altivojets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/altivojets-com/llms/altivojets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altivojets-com-llms.txt
- group: other
  href: https://artifacts.apis.io/altivojets-com/hosts/altivojets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altivojets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/altivojets-com/vendors/altivojets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/altivojets-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://altivojets.com/ar-ae/pricing-and-fees/
- group: auth
  href: https://artifacts.apis.io/altivojets-com/security/altivojets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altivojets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://altivojets.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://altivojets.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://altivojets.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://altivojets.com/developers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altivojets.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altivojets.com/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://altivojets.com/developers/
- group: commercial
  href: https://artifacts.apis.io/altivojets-com/terms/altivojets-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altivojets-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altivojets-com/privacy/altivojets-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altivojets-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altivojets-com/eligibility/altivojets-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altivojets-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/altivojets-com/ai-preferences/altivojets-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/altivojets-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/altivojets-com/data-license/altivojets-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altivojets-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec was discoverable on api.altivojets.com or altivojets.com.
  evidence:
  - status: 0
    url: https://api.altivojets.com/openapi.json
  - status: 404
    url: https://altivojets.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Altivo Jets is a private jet and helicopter charter broker operating in 12 countries. It offers licensed operators, instant quotes, and a free public MCP server for AI assistants to access live empty‑leg data, pricing estimates, and aircraft information. The company provides a multilingual web portal, detailed guides on charter flights, and a developer portal for API access.
image: https://altivojets.com/images/wm/jet-runway.jpg
json_schemas:
- name: GetApiV1EstimateResponse
  property_count: 6
  slug: altivojets-com-get-api-v1-estimate-response
- name: GetApiV1LegsResponse
  property_count: 1
  slug: altivojets-com-get-api-v1-legs-response
- name: GetMcpResponse
  property_count: 1
  slug: altivojets-com-get-mcp-response
- name: PostApiV1QuotesRequest
  property_count: 10
  slug: altivojets-com-post-api-v1-quotes-request
- name: PostApiV1QuotesResponse
  property_count: 2
  slug: altivojets-com-post-api-v1-quotes-response
jsonld:
- class_count: 5
  name: Altivojets Com Context
  property_count: 20
  slug: altivojets-com-context
layout: provider
modified: '2026-11-01'
name: Altivo Jets
nav: Providers
network: true
overview: 'Altivo Jets is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, Charter, Private-Jet, and Helicopter.


  The Altivo Jets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Altivo Jets'' developer surface includes pricing, documentation, API reference, and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Altivo Jets API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: altivojets-com-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 27.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/altivojets-com/altivojets-com-2026-12-08T192038.png
security:
- kind: domain-security
  name: Altivo Jets Domain Security
  slug: altivojets-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: altivojets-com
tags:
- Aviation
- Charter
- Private-Jet
- Helicopter
website: https://altivojets.com/
---
