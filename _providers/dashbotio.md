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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.dimensionlabs.io
  baseurl_source: declared
  description: Dimension Labs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Dimension Labs API
  slug: dashbotio-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/dashbotio/plans/dashbotio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dashbotio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dashbotio/rules/dashbotio-rules.yml
  title: ''
  type: Spectral
  url: rules/dashbotio-rules.yml
- group: design
  href: https://artifacts.apis.io/dashbotio/json-ld/dashbotio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dashbotio-context.jsonld
- group: design
  href: https://artifacts.apis.io/dashbotio/vocabulary/dashbotio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dashbotio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dashbotio/data-model/dashbotio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dashbotio-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dimensionlabs.io/security
- group: design
  href: https://artifacts.apis.io/dashbotio/conformance/dashbotio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dashbotio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dashbotio/llms/dashbotio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dashbotio-llms.txt
- group: other
  href: https://artifacts.apis.io/dashbotio/hosts/dashbotio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dashbotio-hosts.yml
- group: other
  href: https://artifacts.apis.io/dashbotio/vendors/dashbotio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dashbotio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dimensionlabs.io/terms-of-service-policy
- group: auth
  title: ''
  type: Security
  url: https://www.dimensionlabs.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dimensionlabs.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dimensionlabs.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dimensionlabs.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.dimensionlabs.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dimensionlabs.io/get-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dimensionlabs.io/
- group: auth
  href: https://artifacts.apis.io/dashbotio/security/dashbotio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dashbotio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dashbotio/security/dashbotio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dashbotio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dimensionlabs.io
coverage:
  checked: '2026-11-30'
  detail: Provider documentation is HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 200
    url: https://docs.dimensionlabs.io/api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Dimension Labs provides AI analytics agents that read and interpret customer conversations across channels. Their platform joins conversation data with user actions to surface insights, predict churn, and recommend product improvements. Offering integrations, security compliance (SOC 2 Type II, ISO 27001, GDPR), and a suite of industry‑specific solutions, Dimension Labs serves contact centers, agencies, and enterprises seeking data‑driven customer intelligence.
image: https://www.dimensionlabs.io/og/default.jpg?v=2026-10-12b
json_schemas:
- name: GetExportResponse
  property_count: 1
  slug: dashbotio-get-export-response
- name: GetIndexResponse
  property_count: 1
  slug: dashbotio-get-index-response
- name: PostLandingRequest
  property_count: 7
  slug: dashbotio-post-landing-request
- name: PostTrackRequest
  property_count: 8
  slug: dashbotio-post-track-request
- name: PostTrackResponse
  property_count: 8
  slug: dashbotio-post-track-response
- name: PostTrackhistoricalRequest
  property_count: 6
  slug: dashbotio-post-trackhistorical-request
jsonld:
- class_count: 6
  name: Dashbotio Context
  property_count: 16
  slug: dashbotio-context
layout: provider
modified: '2026-11-30'
name: Dimension Labs
nav: Providers
network: true
overview: 'Dimension Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, Customer Intelligence, and Software-as-a-Service.


  The Dimension Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dimension Labs'' developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Dimension Labs Plans Pricing
  plan_count: 5
  slug: dashbotio-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Dimension Labs API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: dashbotio-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 39.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.32
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dimension Labs Domain Security
  slug: dashbotio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Dimension Labs Trust Center
  slug: dashbotio-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: dashbotio
tags:
- Company
- Artificial Intelligence
- Analytics
- Customer Intelligence
- Software-as-a-Service
website: https://www.dimensionlabs.io
---
