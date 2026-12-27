---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Consumer Product Safety Commission Agentic Access
  operation_count: 1
  slug: consumer-product-safety-commission-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'OData web service exposing publicly published consumer product incident-report data submitted through SaferProducts.gov. Authenticated with a basic-auth header where the registered application key is '
  name: SaferProducts.gov OData API
  slug: saferproducts
- baseURL: https://www.saferproducts.gov/RestWebServices
  baseurl_source: declared
  description: The Recalls API from Consumer Product Safety Commission — 1 operation(s) for recalls.
  name: Consumer Product Safety Commission Recalls API
  slug: consumer-product-safety-commission-recalls-api
artifact_total: 13
collections:
- collection_type: open
  name: CPSC Recalls API
  slug: open-consumer-product-safety-commission-recalls-api
- collection_type: open
  name: CPSC Recalls API
  slug: open-cpsc-recalls
common:
- group: commercial
  href: https://artifacts.apis.io/consumer-product-safety-commission/plans/consumer-product-safety-commission-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/consumer-product-safety-commission-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/consumer-product-safety-commission/rate-limits/consumer-product-safety-commission-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/consumer-product-safety-commission-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/consumer-product-safety-commission/finops/consumer-product-safety-commission-finops.yml
  title: ''
  type: FinOps
  url: finops/consumer-product-safety-commission-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cpsc.gov/rss.xml
- group: agent
  href: https://artifacts.apis.io/consumer-product-safety-commission/agentic-access/consumer-product-safety-commission-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/consumer-product-safety-commission-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/consumer-product-safety-commission/security/consumer-product-safety-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consumer-product-safety-commission-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cpsc.gov/
- group: other
  title: ''
  type: Recalls
  url: https://www.cpsc.gov/Recalls
- group: other
  title: ''
  type: Data
  url: https://www.cpsc.gov/Data
- group: other
  title: ''
  type: SaferProducts.gov
  url: https://www.saferproducts.gov/
- group: other
  title: ''
  type: Public Search
  url: https://www.saferproducts.gov/PublicSearch
- group: docs
  title: ''
  type: Programmers Guide
  url: https://cpsc.gov/s3fs-public/RecallRetrievalWebServicesProgrammersGuide20180917.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cpsc.gov/Newsroom/Privacy-and-Security-Statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cpsc.gov/Newsroom/Privacy-and-Security-Statement
- group: design
  href: https://artifacts.apis.io/consumer-product-safety-commission/json-ld/consumer-product-safety-commission-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/consumer-product-safety-commission-context.jsonld
- group: docs
  href: https://artifacts.apis.io/consumer-product-safety-commission/json-schema/cpsc-recall-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cpsc-recall-schema.json
- group: design
  href: https://artifacts.apis.io/consumer-product-safety-commission/rules/consumer-product-safety-commission-rules.yml
  title: ''
  type: Spectral
  url: rules/consumer-product-safety-commission-rules.yml
created: '2024-12-25'
description: The U.S. Consumer Product Safety Commission (CPSC) is the federal agency responsible for protecting the public from unreasonable risks of injury or death associated with consumer products such as toys, household items, electronics, and furniture. CPSC publishes a public, unauthenticated Recalls Retrieval Web Service that exposes recall records (with products, hazards, manufacturers, retailers, distributors, importers, and remedies) in JSON or XML, plus the SaferProducts.gov OData service for incident-report data accessed by application key.
finops:
- has_sources: false
  method: generated
  name: Consumer Product Safety Commission Finops
  primary_unit: request
  service_category: API
  slug: consumer-product-safety-commission-finops
  template: true
json_schemas:
- name: CPSC Recall
  property_count: 21
  slug: cpsc-recall
jsonld:
- class_count: 0
  name: Consumer Product Safety Commission Context
  property_count: 3
  slug: consumer-product-safety-commission-context
layout: provider
modified: '2026-10-06'
name: Consumer Product Safety Commission
nav: Providers
network: true
overview: 'Consumer Product Safety Commission publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Recalls API, and 1 more. Tagged areas include Consumer Protection, Federal Government, Hazards, Open Data, and Product Safety.


  The Consumer Product Safety Commission catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
plans:
- name: Consumer Product Safety Commission Plans Pricing
  plan_count: 3
  slug: consumer-product-safety-commission-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Consumer Product Safety Commission Rate Limits
  slug: consumer-product-safety-commission-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Consumer Product Safety Commission — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: consumer-product-safety-commission-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Consumer Product Safety Commission API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 2
  slug: consumer-product-safety-commission-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 26.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.15
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.4
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/consumer-product-safety-commission/consumer-product-safety-commission-2026-06-20T174919.png
security:
- kind: domain-security
  name: Consumer Product Safety Commission Domain Security
  slug: consumer-product-safety-commission-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: consumer-product-safety-commission
tags:
- Consumer Protection
- Federal Government
- Hazards
- Open Data
- Product Safety
- Recalls
website: https://www.cpsc.gov/
---
