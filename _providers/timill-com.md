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
    operation_distinctiveness: na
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://your-domain.com
  baseurl_source: declared
  description: Timill API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Timill API
  slug: timill-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/timill-com/plans/timill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/timill-com/rules/timill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/timill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/timill-com/json-ld/timill-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/timill-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/timill-com/vocabulary/timill-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/timill-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/timill-com/data-model/timill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timill-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/timill-com/conformance/timill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timill-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timill-com/llms/timill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timill-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/timill-com/well-known/timill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/timill-com/hosts/timill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timill-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timill.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timill.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://timill.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://timill.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.timill.com/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.timill.com/
- group: auth
  href: https://artifacts.apis.io/timill-com/security/timill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timill.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation is publicly accessible but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after exhaustive probing.
  evidence:
  - status: 404
    url: https://docs.timill.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Timill provides a work management platform that offers a live view of people, data, and daily work across manufacturing, field service, engineering, and professional services. Built and hosted in Finland, it enables organizations to define custom item types, link processes, and share dashboards in real time, supporting use cases such as non‑conformance handling, work orders, production tracking, equipment maintenance, client onboarding, and EPC project management.
image: https://timill.com/og/default.png
json_schemas:
- name: GetApiItemsResponse
  property_count: 6
  slug: timill-com-get-api-items-response
- name: PostApiFormsFormIdSubmitRequest
  property_count: 2
  slug: timill-com-post-api-forms-form-id-submit-request
- name: PostApiV1ItemsRequest
  property_count: 2
  slug: timill-com-post-api-v1-items-request
- name: PostGroupsGroupidWebhooksRequest
  property_count: 3
  slug: timill-com-post-groups-groupid-webhooks-request
jsonld:
- class_count: 4
  name: Timill Com Context
  property_count: 13
  slug: timill-com-context
layout: provider
modified: '2026-11-26'
name: Timill
nav: Providers
network: true
overview: 'Timill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Work Management, Manufacturing, Field Service Management, Engineering, and Professional Services.


  The Timill catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Timill''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Timill Plans Pricing
  plan_count: 7
  slug: timill-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Timill API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: timill-com-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 31.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Timill Domain Security
  slug: timill-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: timill-com
tags:
- Work Management
- Manufacturing
- Field Service Management
- Engineering
- Professional Services
website: https://timill.com/
---
