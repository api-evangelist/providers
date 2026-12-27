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
    pagination_ratio: partial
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'smm.guide API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: smm.guide API
  slug: smm-guide-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/smm-guide/rules/smm-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/smm-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/smm-guide/json-ld/smm-guide-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smm-guide-context.jsonld
- group: design
  href: https://artifacts.apis.io/smm-guide/vocabulary/smm-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smm-guide-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smm-guide/data-model/smm-guide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smm-guide-data-model.yml
- group: design
  href: https://artifacts.apis.io/smm-guide/conformance/smm-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smm-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smm-guide/llms/smm-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smm-guide-llms.txt
- group: other
  href: https://artifacts.apis.io/smm-guide/hosts/smm-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smm-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/smm-guide/vendors/smm-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smm-guide-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smm.guide/terms/
- group: operate
  title: ''
  type: Support
  url: https://smm.guide/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smm.guide/privacy/
- group: start
  title: ''
  type: Login
  url: https://smm.guide/login/
- group: company
  title: ''
  type: Blog
  url: https://smm.guide/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://smm.guide/developers/
- group: auth
  href: https://artifacts.apis.io/smm-guide/security/smm-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smm-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smm.guide/
created: '2026-11-24'
description: smm.guide is an independent catalog of the SMM industry that tracks panels, tools, payment gateways, hosting, registrars, proxies, VPNs and SMS verification services. It aggregates public data, review platform ratings, and price lists to provide transparent, up-to-date information on over 11,000 panels and 119 tools, updating counts hourly.
image: https://smm.guide/og/page/home.png
json_schemas:
- name: GetMarketsResponse
  property_count: 1
  slug: smm-guide-get-markets-response
- name: GetPanelsPanelResponse
  property_count: 18
  slug: smm-guide-get-panels-panel-response
- name: GetPanelsPanelServicesResponse
  property_count: 5
  slug: smm-guide-get-panels-panel-services-response
- name: GetPanelsResponse
  property_count: 5
  slug: smm-guide-get-panels-response
- name: GetPlatformsResponse
  property_count: 1
  slug: smm-guide-get-platforms-response
- name: GetStatsResponse
  property_count: 5
  slug: smm-guide-get-stats-response
jsonld:
- class_count: 6
  name: Smm Guide Context
  property_count: 28
  slug: smm-guide-context
layout: provider
modified: '2026-11-24'
name: smm.guide
nav: Providers
network: true
overview: 'smm.guide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Marketing, SMM, Panels, and Catalog.


  The smm.guide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  smm.guide''s developer surface includes support, engineering blog, API reference, and 13 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: smm.guide API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: smm-guide-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 24.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.31
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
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
security:
- kind: domain-security
  name: smm.guide Domain Security
  slug: smm-guide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smm-guide
tags:
- Social Media
- Marketing
- SMM
- Panels
- Catalog
website: https://smm.guide/
---
