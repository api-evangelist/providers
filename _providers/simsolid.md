---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://eu.buildingx.siemens.com
  baseurl_source: declared
  description: Simcenter Simsolid API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Simcenter Simsolid API
  slug: simsolid-api
artifact_total: 13
asyncapis:
- description: ''
  name: Simsolid Webhooks
  slug: simsolid-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/simsolid/well-known/simsolid-productcert-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simsolid-productcert-security.txt
- group: design
  href: https://artifacts.apis.io/simsolid/rules/simsolid-rules.yml
  title: ''
  type: Spectral
  url: rules/simsolid-rules.yml
- group: design
  href: https://artifacts.apis.io/simsolid/json-ld/simsolid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simsolid-context.jsonld
- group: design
  href: https://artifacts.apis.io/simsolid/vocabulary/simsolid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simsolid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/simsolid/asyncapi/simsolid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/simsolid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/simsolid/data-model/simsolid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simsolid-data-model.yml
- group: operate
  href: https://artifacts.apis.io/simsolid/changelog/simsolid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simsolid-changelog.yml
- group: design
  href: https://artifacts.apis.io/simsolid/conventions/simsolid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simsolid-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://productcert.siemens.com/advisory-policy/
- group: auth
  href: https://artifacts.apis.io/simsolid/authentication/simsolid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simsolid-authentication.yml
- group: operate
  href: https://artifacts.apis.io/simsolid/lifecycle/simsolid-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/simsolid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simsolid/lifecycle/simsolid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simsolid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simsolid/conformance/simsolid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simsolid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simsolid/llms/simsolid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simsolid-llms.txt
- group: auth
  href: https://artifacts.apis.io/simsolid/well-known/simsolid-xcelerator-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simsolid-xcelerator-security.txt
- group: auth
  href: https://artifacts.apis.io/simsolid/well-known/simsolid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simsolid-security.txt
- group: agent
  href: https://artifacts.apis.io/simsolid/well-known/simsolid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simsolid-well-known.yml
- group: other
  href: https://artifacts.apis.io/simsolid/hosts/simsolid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simsolid-hosts.yml
- group: other
  href: https://artifacts.apis.io/simsolid/vendors/simsolid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simsolid-vendors.yml
- group: build
  href: https://artifacts.apis.io/simsolid/packages/simsolid-packages.yml
  title: ''
  type: SDKs
  url: packages/simsolid-packages.yml
- group: build
  href: https://artifacts.apis.io/simsolid/packages/simsolid-packages.yml
  title: ''
  type: Packages
  url: packages/simsolid-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.siemens.com/en-us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siemens.com/en-us/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.siemens.com/en-us/products/polarion/polarion-x/plans-pricing/
- group: other
  title: ''
  type: Leadership
  url: https://www.siemens.com/en-us/company/leadership/management-germany/
- group: company
  title: ''
  type: Blog
  url: https://blog.siemens.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.siemens.com/building-x-openness/api/accounts-api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.internal.siemens.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/siemens
- group: auth
  href: https://artifacts.apis.io/simsolid/security/simsolid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simsolid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simsolid/security/simsolid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simsolid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.siemens.com/en-us/products/simcenter/mechanical-simulation/simsolid/
created: '2026-11-30'
description: Simcenter Simsolid, part of Siemens Digital Industries Software, provides high‑performance simulation solutions for mechanical engineering. It enables rapid, accurate analysis of linear and nonlinear statics, thermal, modal, fatigue, and dynamic scenarios across diverse industries. The platform integrates with major CAD and PLM systems, offering extensive material libraries and contact modeling capabilities, helping engineers accelerate design validation and optimization.
image: https://images.sw.cdn.siemens.com/siemens-disw-assets/public/3pn9qlVYQ7laSXe3CoBQbP/en-US/simcenter-simsolid-key-visual-og-1200x630.jpg?auto=format%2Ccompress&w=1200&h=630&fit=crop&crop=faces%2Cedges&q=60
json_schemas:
- name: PostApiOpennessStreamingV1PartitionsPartitionStreamsTypeAlar
  property_count: 4
  slug: simsolid-post-api-openness-streaming-v1-partitions-partition-streams-type-alar
- name: PostApiOpennessStreamingV1PartitionsPartitionStreamsTypePoin
  property_count: 4
  slug: simsolid-post-api-openness-streaming-v1-partitions-partition-streams-type-poin
- name: PostApiOpennessStreamingV1PartitionsPartitionStreamsTypePoin2
  property_count: 8
  slug: simsolid-post-api-openness-streaming-v1-partitions-partition-streams-type-poin2
- name: PostTestAlarmWebhookRequest
  property_count: 4
  slug: simsolid-post-test-alarm-webhook-request
- name: PostTestWebhookRequest
  property_count: 4
  slug: simsolid-post-test-webhook-request
- name: PostTestWebhookResponse
  property_count: 3
  slug: simsolid-post-test-webhook-response
jsonld:
- class_count: 22
  name: Simsolid Context
  property_count: 20
  slug: simsolid-context
layout: provider
modified: '2026-11-30'
name: Simcenter Simsolid
nav: Providers
network: true
overview: 'Simcenter Simsolid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Simulation, Structural-Analysis, CAD integration, and mechanical simulation.


  The Simcenter Simsolid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Simcenter Simsolid''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 26 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Simcenter Simsolid API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: simsolid-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 34.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.08
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 42.9
  previous_composite: 37.1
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Simcenter Simsolid Authentication
  slug: simsolid-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Simcenter Simsolid Domain Security
  slug: simsolid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Simcenter Simsolid Vulnerability Disclosure
  slug: simsolid-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: simsolid
tags:
- Simulation
- Structural-Analysis
- CAD integration
- mechanical simulation
website: https://www.siemens.com/en-us/products/simcenter/mechanical-simulation/simsolid/
---
