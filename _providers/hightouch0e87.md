---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hightouch provides a REST API to manage sources, models, destinations, syncs and other resources.
  name: Hightouch REST API
  slug: hightouch-rest-api
- baseURL: https://api.hightouch.com
  baseurl_source: declared
  description: Hightouch API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Hightouch API
  slug: hightouch0e87-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/hightouch0e87/rules/hightouch0e87-rules.yml
  title: ''
  type: Spectral
  url: rules/hightouch0e87-rules.yml
- group: design
  href: https://artifacts.apis.io/hightouch0e87/json-ld/hightouch0e87-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hightouch0e87-context.jsonld
- group: design
  href: https://artifacts.apis.io/hightouch0e87/vocabulary/hightouch0e87-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hightouch0e87-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hightouch0e87/data-model/hightouch0e87-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hightouch0e87-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hightouch.com/platform/security
- group: auth
  href: https://artifacts.apis.io/hightouch0e87/authentication/hightouch0e87-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hightouch0e87-authentication.yml
- group: design
  href: https://artifacts.apis.io/hightouch0e87/conformance/hightouch0e87-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hightouch0e87-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hightouch0e87/llms/hightouch0e87-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hightouch0e87-llms.txt
- group: other
  href: https://artifacts.apis.io/hightouch0e87/a2a/hightouch0e87-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hightouch0e87-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hightouch0e87/well-known/hightouch0e87-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hightouch0e87-well-known.yml
- group: other
  href: https://artifacts.apis.io/hightouch0e87/hosts/hightouch0e87-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hightouch0e87-hosts.yml
- group: other
  href: https://artifacts.apis.io/hightouch0e87/vendors/hightouch0e87-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hightouch0e87-vendors.yml
- group: build
  href: https://artifacts.apis.io/hightouch0e87/packages/hightouch0e87-packages.yml
  title: ''
  type: SDKs
  url: packages/hightouch0e87-packages.yml
- group: build
  href: https://artifacts.apis.io/hightouch0e87/packages/hightouch0e87-packages.yml
  title: ''
  type: Packages
  url: packages/hightouch0e87-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hightouch.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.hightouch.com/signup
- group: auth
  title: ''
  type: Security
  url: https://hightouch.com/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hightouch.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://hightouch.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://hightouch.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hightouch.com/login?redirect=/getting-started/welcome
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.hightouch.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://hightouch.com/blog/category/all/page/1
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hightouch.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hightouch.com/api-reference
- group: auth
  href: https://artifacts.apis.io/hightouch0e87/security/hightouch0e87-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hightouch0e87-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hightouch0e87/security/hightouch0e87-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hightouch0e87-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hightouch.com
coverage:
  checked: '2026-12-03'
  detail: The provider's documentation lists a Base URL but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is publicly available.
  evidence:
  - status: 200
    url: https://docs.hightouch.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hightouch provides a customer data platform that enables marketers to activate their data across advertising, email, and other channels. The platform offers reverse ETL, identity resolution, and AI-driven personalization, helping businesses deliver targeted experiences at scale. Founded to bridge the gap between data warehouses and marketing tools, Hightouch empowers teams to sync data in real time and build data-driven campaigns without engineering overhead.
image: https://hightouch.com/assets/meta.png
json_schemas:
- name: GetDecisionEngineFlowFlowidResponse
  property_count: 9
  slug: hightouch0e87-get-decision-engine-flow-flowid-response
- name: GetModelsModelidSizeJobidResponse
  property_count: 5
  slug: hightouch0e87-get-models-modelid-size-jobid-response
- name: PatchDecisionEngineFlowFlowidMessagesMessageidRequest
  property_count: 6
  slug: hightouch0e87-patch-decision-engine-flow-flowid-messages-messageid-request
- name: PatchDecisionEngineFlowFlowidMessagesMessageidResponse
  property_count: 12
  slug: hightouch0e87-patch-decision-engine-flow-flowid-messages-messageid-response
- name: PostDecisionEngineFlowFlowidMessagesRequest
  property_count: 6
  slug: hightouch0e87-post-decision-engine-flow-flowid-messages-request
- name: PostDecisionEngineFlowFlowidMessagesResponse
  property_count: 12
  slug: hightouch0e87-post-decision-engine-flow-flowid-messages-response
jsonld:
- class_count: 16
  name: Hightouch0E87 Context
  property_count: 25
  slug: hightouch0e87-context
layout: provider
modified: '2026-12-03'
name: Hightouch
nav: Providers
network: true
overview: 'Hightouch is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Data Platform, Marketing, Reverse ETL, Artificial Intelligence, and Data Integration.


  The Hightouch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hightouch''s developer surface includes authentication, signup flow, pricing, getting-started guide, changelog, engineering blog, documentation, and 21 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Hightouch API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: hightouch0e87-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hightouch0e87/hightouch0e87-2026-12-08T214643.png
security:
- kind: authentication
  name: Hightouch Authentication
  slug: hightouch0e87-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hightouch Domain Security
  slug: hightouch0e87-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hightouch Trust Center
  slug: hightouch0e87-trust-center
  summary_line: SOC 2, ISO 27001
slug: hightouch0e87
tags:
- Customer Data Platform
- Marketing
- Reverse ETL
- Artificial Intelligence
- Data Integration
website: https://hightouch.com
---
