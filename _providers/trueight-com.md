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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Trueight platform providing access to its services.
  name: Trueight API
  slug: trueight-api
- baseURL: https://api.trueight.com
  baseurl_source: declared
  description: trueight-com API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: trueight-com API
  slug: trueight-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/trueight-com/plans/trueight-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trueight-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trueight-com/rules/trueight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trueight-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trueight-com/json-ld/trueight-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trueight-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trueight-com/vocabulary/trueight-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trueight-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trueight-com/data-model/trueight-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trueight-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trueight-com/conformance/trueight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trueight-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trueight-com/llms/trueight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trueight-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trueight-com/well-known/trueight-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trueight-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trueight-com/hosts/trueight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trueight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trueight-com/vendors/trueight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trueight-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trueight.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trueight.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trueight.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://api.trueight.com/api/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.trueight.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.trueight.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.trueight.com/api/redoc
- group: auth
  href: https://artifacts.apis.io/trueight-com/security/trueight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trueight.com/
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite accessible documentation pages.
  evidence:
  - status: 404
    url: https://api.trueight.com/openapi.json
  - status: 404
    url: https://api.trueight.com/openapi.yaml
  - status: 404
    url: https://api.trueight.com/swagger.json
  - status: 404
    url: https://api.trueight.com/v1/openapi.json
  - status: 404
    url: https://api.trueight.com/api-docs
  - status: 404
    url: https://api.trueight.com/docs
  - status: 404
    url: https://api.trueight.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Tru8 provides an evidence research infrastructure that decomposes claims or questions into checkable elements, retrieves evidence from published sources, and returns a signed, organized evidence record. It is intended for researchers, journalists, analysts, and developers who need to present an evidence trail rather than a simple verdict. The service operates via a web interface and an API, offering free trials and per‑call pricing.
image: https://www.trueight.com/api/og/default
json_schemas:
- name: GetAgentHealthResponse
  property_count: 3
  slug: trueight-com-get-agent-health-response
- name: PostAgentBatchRequest
  property_count: 2
  slug: trueight-com-post-agent-batch-request
- name: PostAgentCheckResponse
  property_count: 2
  slug: trueight-com-post-agent-check-response
- name: PostAgentFullRequest
  property_count: 3
  slug: trueight-com-post-agent-full-request
- name: PostAgentQuickRequest
  property_count: 3
  slug: trueight-com-post-agent-quick-request
- name: PostApiV1WebhooksRequest
  property_count: 2
  slug: trueight-com-post-api-v1-webhooks-request
jsonld:
- class_count: 18
  name: Trueight Com Context
  property_count: 16
  slug: trueight-com-context
layout: provider
modified: '2026-11-27'
name: trueight-com
nav: Providers
network: true
overview: 'trueight-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Evidence Research, AI Agents, and Developers.


  The trueight-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  trueight-com''s developer surface includes pricing, documentation, engineering blog, API reference, and 15 more developer resources.'
plans:
- name: trueight-com Plans Pricing
  plan_count: 2
  slug: trueight-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: trueight-com API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 2
  slug: trueight-com-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 30.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 30.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: trueight-com Domain Security
  slug: trueight-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trueight-com
tags:
- Evidence Research
- AI Agents
- Developers
website: https://trueight.com/
---
