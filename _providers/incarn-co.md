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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.incarn.co
  baseurl_source: declared
  description: 'incarn-co API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: incarn-co API
  slug: incarn-co-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/incarn-co/capabilities/incarn-co-capability-edges.yml
  title: incarn-co Business Capability Map
  type: CapabilityMap
  url: capabilities/incarn-co-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/incarn-co/plans/incarn-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incarn-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/incarn-co/rules/incarn-co-rules.yml
  title: ''
  type: Spectral
  url: rules/incarn-co-rules.yml
- group: design
  href: https://artifacts.apis.io/incarn-co/json-ld/incarn-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/incarn-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/incarn-co/vocabulary/incarn-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/incarn-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/incarn-co/data-model/incarn-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/incarn-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/incarn-co/conformance/incarn-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incarn-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/incarn-co/llms/incarn-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incarn-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/incarn-co/well-known/incarn-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incarn-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/incarn-co/hosts/incarn-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incarn-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/incarn-co/vendors/incarn-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incarn-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incarn.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incarn.co/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.incarn.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.incarn.co/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.incarn.co/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.incarn.co/developers
- group: company
  title: ''
  type: Blog
  url: https://www.incarn.co/blog
- group: auth
  href: https://artifacts.apis.io/incarn-co/security/incarn-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incarn-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incarn.co/
created: '2026-11-12'
description: 'incarn-co is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.incarn.co/og/default.jpg
json_schemas:
- name: GetV1AnimationsIdResponse
  property_count: 2
  slug: incarn-co-get-v1-animations-id-response
- name: PostV1AnimationsRequest
  property_count: 3
  slug: incarn-co-post-v1-animations-request
- name: PostV1AnimationsResponse
  property_count: 2
  slug: incarn-co-post-v1-animations-response
jsonld:
- class_count: 3
  name: Incarn Co Context
  property_count: 6
  slug: incarn-co-context
layout: provider
modified: '2026-11-12'
name: incarn-co
nav: Providers
network: true
overview: 'incarn-co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The incarn-co catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  incarn-co''s developer surface includes pricing, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: incarn-co Plans Pricing
  plan_count: 8
  slug: incarn-co-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: incarn-co API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: incarn-co-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 28.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 29.4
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incarn-co/incarn-co-2026-12-08T220258.png
security:
- kind: domain-security
  name: incarn-co Domain Security
  slug: incarn-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: incarn-co
tags:
- Company
website: https://incarn.co/
---
