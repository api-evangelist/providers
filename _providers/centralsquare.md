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
- description: API for CentralSquare Fusion services, providing endpoints for barcode scanning, inventory, payments, and other public safety workflows.
  name: CentralSquare Fusion API
  slug: centralsquare-fusion-api
- description: 'CentralSquare Technologies API as documented publicly: 38 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: CentralSquare Technologies API
  slug: centralsquare-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/centralsquare/rules/centralsquare-rules.yml
  title: ''
  type: Spectral
  url: rules/centralsquare-rules.yml
- group: design
  href: https://artifacts.apis.io/centralsquare/json-ld/centralsquare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/centralsquare-context.jsonld
- group: design
  href: https://artifacts.apis.io/centralsquare/vocabulary/centralsquare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/centralsquare-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/centralsquare/data-model/centralsquare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/centralsquare-data-model.yml
- group: design
  href: https://artifacts.apis.io/centralsquare/conformance/centralsquare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centralsquare-conformance.yml
- group: agent
  href: https://artifacts.apis.io/centralsquare/well-known/centralsquare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centralsquare-well-known.yml
- group: other
  href: https://artifacts.apis.io/centralsquare/hosts/centralsquare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centralsquare-hosts.yml
- group: other
  href: https://artifacts.apis.io/centralsquare/vendors/centralsquare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/centralsquare-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.centralsquare.com/news-and-events/press/centralsquare-skydio-dfr-cad-integration
- group: start
  title: ''
  type: GettingStarted
  url: https://api.centralsquare.com/Fusion/Suite/NaviLine/GettingStarted
- group: auth
  href: https://artifacts.apis.io/centralsquare/security/centralsquare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centralsquare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://centralsquare.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.centralsquare.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.centralsquare.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.centralsquare.com/privacy-policy
coverage:
  checked: '2026-11-15'
  detail: API documentation is served as HTML/JS without a machine‑readable OpenAPI or GraphQL schema, only a minimal GraphQL introspection response.
  evidence:
  - status: 200
    url: https://api.centralsquare.com/Fusion/Suite/NaviLine/GettingStarted
  - status: 200
    url: https://media.centralsquare.com/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: CentralSquare Technologies provides public sector safety and administration software, delivering cloud‑based solutions for emergency response, asset management, and citizen services. With over 40 years serving U.S. cities and counties, the company supports call handling, dispatch, payments, resource planning, and analytics, helping agencies improve efficiency and public safety.
image: https://media.centralsquare.com/wp-content/uploads/CentralSquare_2025_Icon_Orange.png
json_schemas:
- name: GetFusionservicesV2NavilineCrmContactContactidResponse
  property_count: 36
  slug: centralsquare-get-fusionservices-v2-naviline-crm-contact-contactid-response
- name: GetFusionservicesV3NavilineWorkordersTaskinfoResponse
  property_count: 50
  slug: centralsquare-get-fusionservices-v3-naviline-workorders-taskinfo-response
- name: PostFusionservicesV2NavilineCrmCallResponse
  property_count: 46
  slug: centralsquare-post-fusionservices-v2-naviline-crm-call-response
- name: PostFusionservicesV3NavilineTaxAccountinquiryResponse
  property_count: 33
  slug: centralsquare-post-fusionservices-v3-naviline-tax-accountinquiry-response
- name: PostFusionservicesV3NavilineTaxHistoryResponse
  property_count: 27
  slug: centralsquare-post-fusionservices-v3-naviline-tax-history-response
- name: PostFusionservicesV3NavilineTaxMasteraccountResponse
  property_count: 16
  slug: centralsquare-post-fusionservices-v3-naviline-tax-masteraccount-response
jsonld:
- class_count: 39
  name: Centralsquare Context
  property_count: 314
  slug: centralsquare-context
layout: provider
modified: '2026-11-15'
name: CentralSquare Technologies
nav: Providers
network: true
overview: 'CentralSquare Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Safety, Cloud Software, Government, and Asset Management.


  The CentralSquare Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CentralSquare Technologies'' developer surface includes getting-started guide and 14 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: CentralSquare Technologies API Rules
  rule_count: 36
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 3
  slug: centralsquare-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 13.3
      score: 20.9
      weight: 0.15
    base: 23.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CentralSquare Technologies Domain Security
  slug: centralsquare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: centralsquare
tags:
- Company
- Public Safety
- Cloud Software
- Government
- Asset Management
website: https://centralsquare.com/
---
