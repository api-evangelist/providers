---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Fyrn integration platform
  name: Fyrn REST API
  slug: fyrn-rest-api
- baseURL: https://api.fyrn.dev/api/v1
  baseurl_source: declared
  description: 'Fyrn API as documented publicly: 94 operations. Contract generated from the documentation by API Evangelist (2026-10-18); not the provider''s own document.'
  name: Fyrn API
  slug: fyrn-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/fyrn/plans/fyrn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fyrn-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fyrn/rules/fyrn-rules.yml
  title: ''
  type: Spectral
  url: rules/fyrn-rules.yml
- group: design
  href: https://artifacts.apis.io/fyrn/json-ld/fyrn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fyrn-context.jsonld
- group: design
  href: https://artifacts.apis.io/fyrn/vocabulary/fyrn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fyrn-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fyrn/data-model/fyrn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fyrn-data-model.yml
- group: build
  href: https://artifacts.apis.io/fyrn/cli/fyrn-cli.yml
  title: ''
  type: CLI
  url: cli/fyrn-cli.yml
- group: auth
  href: https://artifacts.apis.io/fyrn/authentication/fyrn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fyrn-authentication.yml
- group: design
  href: https://artifacts.apis.io/fyrn/conformance/fyrn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fyrn-conformance.yml
- group: other
  href: https://artifacts.apis.io/fyrn/hosts/fyrn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fyrn-hosts.yml
- group: other
  href: https://artifacts.apis.io/fyrn/vendors/fyrn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fyrn-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fyrn/security/fyrn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fyrn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fyrn.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fyrn.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fyrn.ai/reference/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fyrn.ai/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://fyrn.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fyrn.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.fyrn.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fyrn.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fyrn.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/fyrn/terms/fyrn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fyrn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fyrn/privacy/fyrn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fyrn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fyrn/eligibility/fyrn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fyrn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fyrn/data-license/fyrn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fyrn-data-license.yml
coverage:
  checked: '2026-10-18'
  detail: Docs are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.fyrn.ai/reference/api-reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-17'
description: Fyrn is an AI‑first enterprise integration platform that enables users to describe integration workflows in natural language, automatically generating declarative YAML configurations that connect SaaS applications, databases, and services. The platform’s self‑healing runtime monitors API changes, auto‑fixes mappings, and ensures continuous operation without manual intervention. Featuring a CLI‑first developer experience, version‑controlled configurations, and robust security controls, Fyrn aims to simplify complex integrations for enterprises, reducing development time and operational overhead.
image: https://fyrn.ai/images/og-default.png
json_schemas:
- name: GetApiV1FlowsResponse
  property_count: 7
  slug: fyrn-get-api-v1-flows-response
- name: PostApiV1AiGenerateAdapterRequest
  property_count: 3
  slug: fyrn-post-api-v1-ai-generate-adapter-request
- name: PostApiV1AiGenerateFlowRequest
  property_count: 4
  slug: fyrn-post-api-v1-ai-generate-flow-request
- name: PostApiV1ConnectorsInstancesRequest
  property_count: 4
  slug: fyrn-post-api-v1-connectors-instances-request
- name: PostApiV1FlowsRequest
  property_count: 3
  slug: fyrn-post-api-v1-flows-request
- name: PutApiV1FlowsIdRequest
  property_count: 5
  slug: fyrn-put-api-v1-flows-id-request
jsonld:
- class_count: 19
  name: Fyrn Context
  property_count: 29
  slug: fyrn-context
layout: provider
modified: '2026-10-17'
name: Fyrn
nav: Providers
network: true
overview: 'Fyrn is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Artificial Intelligence, Automation, Enterprise, and Platform.


  The Fyrn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fyrn''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Fyrn Plans Pricing
  plan_count: 4
  slug: fyrn-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Fyrn API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: fyrn-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 38.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.94
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.0
    catalog_earned_first_party: 12.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 19.7
    contract_quality: 30.1
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 38.9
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fyrn/fyrn-2026-11-03T132439.png
security:
- kind: authentication
  name: Fyrn Authentication
  slug: fyrn-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fyrn Domain Security
  slug: fyrn-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fyrn
tags:
- Integration
- Artificial Intelligence
- Automation
- Enterprise
- Platform
- Company
website: https://fyrn.ai/
---
