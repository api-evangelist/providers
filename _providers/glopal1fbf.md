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
    event_surface_described: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Glopal1fbf API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: Glopal1fbf API
  slug: glopal1fbf-api
artifact_total: 11
asyncapis:
- description: ''
  name: Glopal1Fbf Webhooks
  slug: glopal1fbf-webhooks
common:
- group: design
  href: https://artifacts.apis.io/glopal1fbf/rules/glopal1fbf-rules.yml
  title: ''
  type: Spectral
  url: rules/glopal1fbf-rules.yml
- group: design
  href: https://artifacts.apis.io/glopal1fbf/json-ld/glopal1fbf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/glopal1fbf-context.jsonld
- group: design
  href: https://artifacts.apis.io/glopal1fbf/vocabulary/glopal1fbf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glopal1fbf-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/glopal1fbf/asyncapi/glopal1fbf-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/glopal1fbf-webhooks.yml
- group: design
  href: https://artifacts.apis.io/glopal1fbf/data-model/glopal1fbf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glopal1fbf-data-model.yml
- group: operate
  href: https://artifacts.apis.io/glopal1fbf/changelog/glopal1fbf-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/glopal1fbf-changelog.yml
- group: design
  href: https://artifacts.apis.io/glopal1fbf/conformance/glopal1fbf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glopal1fbf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glopal1fbf/llms/glopal1fbf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glopal1fbf-llms.txt
- group: agent
  href: https://artifacts.apis.io/glopal1fbf/well-known/glopal1fbf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glopal1fbf-well-known.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.glopal.com/getting-started/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.glopal.com/
- group: other
  href: https://artifacts.apis.io/glopal1fbf/hosts/glopal1fbf-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/glopal1fbf-hosts.yml
- group: other
  href: https://artifacts.apis.io/glopal1fbf/vendors/glopal1fbf-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/glopal1fbf-vendors.yml
- group: auth
  href: https://artifacts.apis.io/glopal1fbf/security/glopal1fbf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glopal1fbf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glopal.com
coverage:
  checked: '2026-12-22'
  detail: Docs at https://docs.glopal.com/ provide information but no OpenAPI/AsyncAPI/GraphQL spec was found
  evidence:
  - status: 200
    url: https://docs.glopal.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: 'Glopal1fbf is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: PostV2EmailStoreidAliasRequest
  property_count: 4
  slug: glopal1fbf-post-v2-email-storeid-alias-request
- name: PostV2EmailStoreidAliasResponse
  property_count: 2
  slug: glopal1fbf-post-v2-email-storeid-alias-response
- name: PostV2LocalizationStoreidLocalizeRequest
  property_count: 5
  slug: glopal1fbf-post-v2-localization-storeid-localize-request
- name: PostV2OrdersStoreidOrderidCancelRequest
  property_count: 2
  slug: glopal1fbf-post-v2-orders-storeid-orderid-cancel-request
- name: PostV2OrdersStoreidOrderidRefundQuoteRequest
  property_count: 3
  slug: glopal1fbf-post-v2-orders-storeid-orderid-refund-quote-request
- name: PostV2OrdersStoreidOrderidRefundRequest
  property_count: 4
  slug: glopal1fbf-post-v2-orders-storeid-orderid-refund-request
jsonld:
- class_count: 10
  name: Glopal1Fbf Context
  property_count: 19
  slug: glopal1fbf-context
layout: provider
modified: '2026-12-02'
name: Glopal1fbf
nav: Providers
network: true
overview: 'Glopal1fbf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Glopal1fbf catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Glopal1fbf''s developer surface includes changelog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Glopal1fbf API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: glopal1fbf-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 22.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 20.4
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 20.9
    discoverability: 42.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glopal1fbf/glopal1fbf-2026-12-08T212539.png
security:
- kind: domain-security
  name: Glopal1fbf Domain Security
  slug: glopal1fbf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glopal1fbf
tags:
- Company
website: https://www.glopal.com
---
