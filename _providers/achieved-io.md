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
- baseURL: https://api.achieved.io
  baseurl_source: declared
  description: 'Achieved.io API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Achieved.io API
  slug: achieved-io-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/achieved-io/capabilities/achieved-io-capability-edges.yml
  title: Achieved.io Business Capability Map
  type: CapabilityMap
  url: capabilities/achieved-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/achieved-io/plans/achieved-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/achieved-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/achieved-io/rules/achieved-io-rules.yml
  title: ''
  type: Spectral
  url: rules/achieved-io-rules.yml
- group: design
  href: https://artifacts.apis.io/achieved-io/json-ld/achieved-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/achieved-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/achieved-io/vocabulary/achieved-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/achieved-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/achieved-io/data-model/achieved-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/achieved-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/achieved-io/conformance/achieved-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/achieved-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/achieved-io/hosts/achieved-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/achieved-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/achieved-io/vendors/achieved-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/achieved-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://achieved.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://achieved.io/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://achieved.io/blog/five-minute-setup-simplicity-wins-investor-relations
- group: auth
  href: https://artifacts.apis.io/achieved-io/security/achieved-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/achieved-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://achieved.io/
- group: docs
  title: ''
  type: Documentation
  url: https://achieved.io/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://achieved.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://achieved.io/blog
- group: company
  title: ''
  type: About
  url: https://achieved.io/about
- group: operate
  title: ''
  type: Contact
  url: https://achieved.io/contact
coverage:
  checked: '2026-11-09'
  detail: API documentation page is a JavaScript‑rendered site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://achieved.io/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Achieved.io provides AI‑powered investor relations and reporting software for fund managers, operators, and investors. It centralizes communications, documents, and portal access into a single workflow, offering features such as customizable reporting, secure document sharing, and real‑time investor updates. The platform aims to streamline capital‑raising processes, improve transparency, and enhance stakeholder engagement through an intuitive web interface and robust API integrations.
json_schemas:
- name: GetApiV1AnalyticsResponse
  property_count: 4
  slug: achieved-io-get-api-v1-analytics-response
- name: GetApiV1InvestorsResponse
  property_count: 2
  slug: achieved-io-get-api-v1-investors-response
- name: PostApiV1CommunicationsRequest
  property_count: 5
  slug: achieved-io-post-api-v1-communications-request
- name: PostApiV1CommunicationsResponse
  property_count: 6
  slug: achieved-io-post-api-v1-communications-response
- name: PostApiV1DocumentsRequest
  property_count: 4
  slug: achieved-io-post-api-v1-documents-request
- name: PostApiV1DocumentsResponse
  property_count: 9
  slug: achieved-io-post-api-v1-documents-response
jsonld:
- class_count: 7
  name: Achieved Io Context
  property_count: 23
  slug: achieved-io-context
layout: provider
modified: '2026-11-09'
name: Achieved.io
nav: Providers
network: true
overview: 'Achieved.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investor Relations, Reporting, and Software-as-a-Service.


  The Achieved.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Achieved.io''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Achieved.io Plans Pricing
  plan_count: 3
  slug: achieved-io-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Achieved.io API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: achieved-io-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 30.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/achieved-io/achieved-io-2026-12-08T090927.png
security:
- kind: domain-security
  name: Achieved.io Domain Security
  slug: achieved-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: achieved-io
tags:
- Company
- Investor Relations
- Reporting
- Software-as-a-Service
website: https://achieved.io/
---
