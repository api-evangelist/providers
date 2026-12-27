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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Mark Cuban Cost Plus Drug Company
  name: Mark Cuban Cost Plus Drug API
  slug: mark-cuban-cost-plus-drug-api
- baseURL: https://api.costplusdrugs.com
  baseurl_source: declared
  description: Mark Cuban Cost Plus Drug Company API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Mark Cuban Cost Plus Drug Company API
  slug: mark-cuban-cost-plus-drug-company-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/rules/mark-cuban-cost-plus-drug-company-rules.yml
  title: ''
  type: Spectral
  url: rules/mark-cuban-cost-plus-drug-company-rules.yml
- group: design
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/json-ld/mark-cuban-cost-plus-drug-company-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mark-cuban-cost-plus-drug-company-context.jsonld
- group: design
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/vocabulary/mark-cuban-cost-plus-drug-company-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mark-cuban-cost-plus-drug-company-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/data-model/mark-cuban-cost-plus-drug-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mark-cuban-cost-plus-drug-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/conformance/mark-cuban-cost-plus-drug-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mark-cuban-cost-plus-drug-company-conformance.yml
- group: other
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/hosts/mark-cuban-cost-plus-drug-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mark-cuban-cost-plus-drug-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/vendors/mark-cuban-cost-plus-drug-company-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mark-cuban-cost-plus-drug-company-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.costplusdrugs.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.costplusdrugs.com/contact/support/
- group: start
  title: ''
  type: SignUp
  url: https://www.costplusdrugs.com/create-account/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.costplusdrugs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/mark-cuban-cost-plus-drug-company/security/mark-cuban-cost-plus-drug-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mark-cuban-cost-plus-drug-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.costplusdrugs.com/
created: '2026-12-15'
description: Mark Cuban Cost Plus Drug Company (MCCPDC) is a public benefit corporation that operates an online pharmacy offering prescription medications at cost-plus pricing. The company’s mission is to provide transparent, affordable access to safe medicines for all Americans, bypassing traditional pharmacy markups. It offers a searchable catalog of FDA‑approved drugs, a simple checkout experience, and tools for providers and patients to manage prescriptions, health profiles, and insurance information. The platform emphasizes privacy, HIPAA compliance, and a commitment to lower drug costs through direct sourcing and a cost‑plus model.
image: https://www.costplusdrugs.com/opengraph-image?e191278f3906d50a
json_schemas:
- name: GetPricelistCpdSearchResponse
  property_count: 1
  slug: mark-cuban-cost-plus-drug-company-get-pricelist-cpd-search-response
- name: GetPricelistCpdapnSearchResponse
  property_count: 1
  slug: mark-cuban-cost-plus-drug-company-get-pricelist-cpdapn-search-response
- name: GetPricelistTccSearchResponse
  property_count: 1
  slug: mark-cuban-cost-plus-drug-company-get-pricelist-tcc-search-response
jsonld:
- class_count: 3
  name: Mark Cuban Cost Plus Drug Company Context
  property_count: 0
  slug: mark-cuban-cost-plus-drug-company-context
layout: provider
modified: '2026-12-15'
name: Mark Cuban Cost Plus Drug Company
nav: Providers
network: true
overview: 'Mark Cuban Cost Plus Drug Company is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmacy, Healthcare, Cost-Plus Pricing, Prescription Drugs, and Transparency.


  The Mark Cuban Cost Plus Drug Company catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mark Cuban Cost Plus Drug Company''s developer surface includes support, signup flow, documentation, and 11 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Mark Cuban Cost Plus Drug Company API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: mark-cuban-cost-plus-drug-company-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mark Cuban Cost Plus Drug Company Domain Security
  slug: mark-cuban-cost-plus-drug-company-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mark-cuban-cost-plus-drug-company
tags:
- Pharmacy
- Healthcare
- Cost-Plus Pricing
- Prescription Drugs
- Transparency
website: https://www.costplusdrugs.com/
---
