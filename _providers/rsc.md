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
    agentic_access: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: RSC Agentic Access
  operation_count: 16
  slug: rsc-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.rsc.org/compounds/v1
  baseurl_source: declared
  description: Search and filter chemical compounds by various properties.
  name: RSC Filter API
  slug: rsc-filter-api
- baseURL: https://api.rsc.org/compounds/v1
  baseurl_source: declared
  description: Look up reference data such as available data sources.
  name: RSC Lookups API
  slug: rsc-lookups-api
- baseURL: https://api.rsc.org/compounds/v1
  baseurl_source: declared
  description: Retrieve compound record details, images, and molecular files.
  name: RSC Records API
  slug: rsc-records-api
- baseURL: https://api.rsc.org/compounds/v1
  baseurl_source: declared
  description: Chemical format conversion and validation utilities.
  name: RSC Tools API
  slug: rsc-tools-api
artifact_total: 23
collections:
- collection_type: open
  name: RSC ChemSpider Compounds API
  slug: open-rsc-chemspider-compounds
- collection_type: open
  name: RSC ChemSpider Compounds Filter API
  slug: open-rsc-filter-api
- collection_type: open
  name: RSC ChemSpider Compounds Filter Lookups API
  slug: open-rsc-lookups-api
- collection_type: open
  name: RSC ChemSpider Compounds Filter Records API
  slug: open-rsc-records-api
- collection_type: open
  name: RSC ChemSpider Compounds Filter Tools API
  slug: open-rsc-tools-api
common:
- group: commercial
  href: https://artifacts.apis.io/rsc/plans/rsc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rsc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rsc/rate-limits/rsc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rsc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rsc/finops/rsc-finops.yml
  title: ''
  type: FinOps
  url: finops/rsc-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.rsc.org/news
- group: company
  title: ''
  type: Website
  url: https://rsc.org
- group: agent
  href: https://artifacts.apis.io/rsc/agentic-access/rsc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rsc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rsc/security/rsc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rsc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rsc/authentication/rsc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rsc-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rsc-equipment-rental
- group: start
  title: ''
  type: Portal
  url: https://developer.rsc.org/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.rsc.org/
- group: start
  title: ''
  type: Signup
  url: https://developer.rsc.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rsc.org/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rsc.org/help-legal/legal/privacy/
- group: other
  href: https://artifacts.apis.io/rsc/privacy/rsc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rsc-privacy-policy.yml
created: '2025-03-01'
description: The Royal Society of Chemistry (RSC) provides developer APIs through its ChemSpider platform, enabling programmatic access to one of the world's largest chemistry databases with over 88 million unique chemical compounds. The APIs support compound search, structure retrieval, format conversion, and data enrichment for cheminformatics applications.
examples:
- key_count: 2
  name: RSC Convert Chemical Format Example
  slug: rsc-convert-chemical-format-example
- key_count: 2
  name: RSC Filter By Name Example
  slug: rsc-filter-by-name-example
- key_count: 2
  name: RSC Get Record Details Example
  slug: rsc-get-record-details-example
finops:
- has_sources: false
  method: generated
  name: RSC Finops
  primary_unit: request
  service_category: API
  slug: rsc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rsc.png
json_schemas:
- name: ChemSpider Compound
  property_count: 14
  slug: rsc-compound
json_structures:
- name: RSC Compound Structure
  property_count: 0
  slug: rsc-compound-structure
jsonld:
- class_count: 5
  name: Rsc Context
  property_count: 15
  slug: rsc-context
layout: provider
modified: '2026-10-06'
name: RSC
nav: Providers
network: true
overview: 'RSC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Filter API, Lookups API, Records API, and 1 more. Tagged areas include Chemistry, Cheminformatics, Chemical Data, and Science.


  The RSC catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RSC''s developer surface includes engineering blog, authentication, developer portal, signup flow, and 11 more developer resources.'
plans:
- name: RSC Plans Pricing
  plan_count: 3
  slug: rsc-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: RSC Rate Limits
  slug: rsc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RSC — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rsc-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: RSC API Rules
  rule_count: 18
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 14
  slug: rsc-spectral-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 13.6
    contract_quality: 66.1
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rsc/rsc-2026-08-17T081644.png
security:
- kind: authentication
  name: RSC Authentication
  slug: rsc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RSC Domain Security
  slug: rsc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rsc
tags:
- Chemistry
- Cheminformatics
- Chemical Data
- Science
website: https://rsc.org
---
