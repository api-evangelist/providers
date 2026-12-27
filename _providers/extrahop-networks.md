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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for ExtraHop platforms, listed in the developer documentation.
  name: ExtraHop API
  slug: extrahop-api
- description: ExtraHop Networks API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: ExtraHop Networks API
  slug: extrahop-networks-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/extrahop-networks/capabilities/extrahop-networks-capability-edges.yml
  title: ExtraHop Networks Business Capability Map
  type: CapabilityMap
  url: capabilities/extrahop-networks-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/extrahop-networks/rules/extrahop-networks-rules.yml
  title: ''
  type: Spectral
  url: rules/extrahop-networks-rules.yml
- group: design
  href: https://artifacts.apis.io/extrahop-networks/json-ld/extrahop-networks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/extrahop-networks-context.jsonld
- group: design
  href: https://artifacts.apis.io/extrahop-networks/vocabulary/extrahop-networks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/extrahop-networks-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/extrahop-networks/data-model/extrahop-networks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/extrahop-networks-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.extrahop.com/
- group: design
  href: https://artifacts.apis.io/extrahop-networks/conformance/extrahop-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extrahop-networks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/extrahop-networks/llms/extrahop-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extrahop-networks-llms.txt
- group: agent
  href: https://artifacts.apis.io/extrahop-networks/well-known/extrahop-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extrahop-networks-well-known.yml
- group: other
  href: https://artifacts.apis.io/extrahop-networks/hosts/extrahop-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extrahop-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/extrahop-networks/vendors/extrahop-networks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/extrahop-networks-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.extrahop.com/products/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.extrahop.com/news
- group: start
  title: ''
  type: Login
  url: https://customer.extrahop.com/s/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.extrahop.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.extrahop.com/current/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.extrahop.com/current/rx360-setup-admin
- group: auth
  href: https://artifacts.apis.io/extrahop-networks/security/extrahop-networks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/extrahop-networks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/extrahop-networks/security/extrahop-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extrahop-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.extrahop.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.extrahop.com/current/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.extrahop.com/current/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.extrahop.com/current/api/
- group: company
  title: ''
  type: Blog
  url: https://www.extrahop.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.extrahop.com/customer-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.extrahop.com/terms-of-use
coverage:
  checked: '2026-12-01'
  detail: Docs site requires JavaScript rendering; no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://docs.extrahop.com/current/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: ExtraHop Networks provides real‑time network detection and response solutions that give enterprises visibility into traffic, threats, and performance across cloud, data‑center and edge environments. Their platform leverages AI‑driven analytics to surface anomalies, automate investigations and enable rapid response, helping organizations secure their digital infrastructure and optimize operations.
image: https://www.extrahop.com/opengraph-image.jpg
json_schemas:
- name: GetAlertsIdResponse
  property_count: 25
  slug: extrahop-networks-get-alerts-id-response
- name: GetAlertsResponse
  property_count: 25
  slug: extrahop-networks-get-alerts-response
- name: GetApiV1AppliancesResponse
  property_count: 25
  slug: extrahop-networks-get-api-v1-appliances-response
- name: GetAppliancesResponse
  property_count: 25
  slug: extrahop-networks-get-appliances-response
- name: PostAppliancesRequest
  property_count: 12
  slug: extrahop-networks-post-appliances-request
- name: PostApplicationsRequest
  property_count: 10
  slug: extrahop-networks-post-applications-request
jsonld:
- class_count: 49
  name: Extrahop Networks Context
  property_count: 111
  slug: extrahop-networks-context
layout: provider
modified: '2026-12-01'
name: ExtraHop Networks
nav: Providers
network: true
overview: 'ExtraHop Networks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Network Security, Real-Time Analytics, AI-Driven, and Cloud.


  The ExtraHop Networks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ExtraHop Networks'' developer surface includes changelog, getting-started guide, documentation, API reference, engineering blog, support, and 20 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: ExtraHop Networks API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 2
  slug: extrahop-networks-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.81
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ExtraHop Networks Domain Security
  slug: extrahop-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ExtraHop Networks Trust Center
  slug: extrahop-networks-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP, CSA STAR, FIPS 140
slug: extrahop-networks
tags:
- Company
- Network Security
- Real-Time Analytics
- AI-Driven
- Cloud
- Enterprise
website: https://www.extrahop.com
---
