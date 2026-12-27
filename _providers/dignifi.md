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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 14.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer portal for DigniFi providing API documentation and resources.
  name: DigniFi API
  slug: dignifi-api-2
- description: DigniFi API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: DigniFi API
  slug: dignifi-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/dignifi/rules/dignifi-rules.yml
  title: ''
  type: Spectral
  url: rules/dignifi-rules.yml
- group: design
  href: https://artifacts.apis.io/dignifi/json-ld/dignifi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dignifi-context.jsonld
- group: design
  href: https://artifacts.apis.io/dignifi/vocabulary/dignifi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dignifi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dignifi/data-model/dignifi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dignifi-data-model.yml
- group: design
  href: https://artifacts.apis.io/dignifi/conformance/dignifi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dignifi-conformance.yml
- group: other
  href: https://artifacts.apis.io/dignifi/hosts/dignifi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dignifi-hosts.yml
- group: other
  href: https://artifacts.apis.io/dignifi/vendors/dignifi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dignifi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dignifi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dignifi.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.dignifi.com/media/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dignifi.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dignifi.com/category/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.dignifi.com/
- group: auth
  href: https://artifacts.apis.io/dignifi/security/dignifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dignifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dignifi.com
coverage:
  checked: '2026-11-30'
  detail: Developer portal provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://developer.dignifi.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DigniFi offers financing products, including installment loans and revolving lines of credit, for automotive, powersport, and RV dealerships and their customers. The platform enables dealers to provide fast, accessible financing for vehicle purchases, repairs, and upgrades, while consumers can pre‑qualify without affecting their credit score. All credit products are issued by WebBank.
image: https://www.dignifi.com/wp-content/uploads/2024/10/Family-In-Car_iStock-807410230_CMYK-scaled-e1728663186351.jpg
json_schemas:
- name: GetApiV1StatusResponse
  property_count: 3
  slug: dignifi-get-api-v1-status-response
- name: GetPartnersAccountsMerchantsResponse
  property_count: 2
  slug: dignifi-get-partners-accounts-merchants-response
- name: PostApiV1EstimatesRequest
  property_count: 4
  slug: dignifi-post-api-v1-estimates-request
- name: PostApiV1EstimatesResponse
  property_count: 10
  slug: dignifi-post-api-v1-estimates-response
- name: PostOauth2TokenRequest
  property_count: 4
  slug: dignifi-post-oauth2-token-request
- name: PostOauth2TokenResponse
  property_count: 3
  slug: dignifi-post-oauth2-token-response
jsonld:
- class_count: 6
  name: Dignifi Context
  property_count: 22
  slug: dignifi-context
layout: provider
modified: '2026-11-30'
name: DigniFi
nav: Providers
network: true
overview: 'DigniFi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Financing, Consumer Loans, Powersport, and RV.


  The DigniFi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DigniFi''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: DigniFi API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: dignifi-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.51
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DigniFi Domain Security
  slug: dignifi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dignifi
tags:
- Automotive
- Financing
- Consumer Loans
- Powersport
- RV
website: https://www.dignifi.com
---
