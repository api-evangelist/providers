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
- acting_count: 1
  human_in_the_loop: 0
  name: US Patent and Trademark Office Agentic Access
  operation_count: 41
  slug: us-patent-and-trademark-office-agentic-access
  summary_line: 41 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: Access bulk raw public data from the Chief Economist office
  name: US Patent and Trademark Office Bulk Datasets API
  slug: us-patent-and-trademark-office-bulk-datasets-api
- baseURL: https://tsdrapi.uspto.gov
  baseurl_source: spec
  description: Retrieve trademark case documents and images
  name: US Patent and Trademark Office Case Documents API
  slug: us-patent-and-trademark-office-case-documents-api
- baseURL: https://tsdrapi.uspto.gov
  baseurl_source: spec
  description: Retrieve trademark case status and metadata
  name: US Patent and Trademark Office Case Status API
  slug: us-patent-and-trademark-office-case-status-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: Search and retrieve patent application data
  name: US Patent and Trademark Office Patent Search API
  slug: us-patent-and-trademark-office-patent-search-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: Search and retrieve petition decision records
  name: US Patent and Trademark Office Petition Decisions API
  slug: us-patent-and-trademark-office-petition-decisions-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: All public decisions filed in PTAB Appeals
  name: US Patent and Trademark Office PTAB Appeals API
  slug: us-patent-and-trademark-office-ptab-appeals-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: All public decisions filed in PTAB Interferences
  name: US Patent and Trademark Office PTAB Interferences API
  slug: us-patent-and-trademark-office-ptab-interferences-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: All public decisions filed in PTAB Trials
  name: US Patent and Trademark Office PTAB Trials Decisions API
  slug: us-patent-and-trademark-office-ptab-trials-decisions-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: All public documents filed in PTAB Trials
  name: US Patent and Trademark Office PTAB Trials Documents API
  slug: us-patent-and-trademark-office-ptab-trials-documents-api
- baseURL: https://api.uspto.gov
  baseurl_source: spec
  description: All public PTAB Trial proceedings
  name: US Patent and Trademark Office PTAB Trials Proceedings API
  slug: us-patent-and-trademark-office-ptab-trials-proceedings-api
artifact_total: 37
collections:
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets API
  slug: open-us-patent-and-trademark-office-bulk-datasets-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets Case Documents API
  slug: open-us-patent-and-trademark-office-case-documents-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets Case Status API
  slug: open-us-patent-and-trademark-office-case-status-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets Patent Search API
  slug: open-us-patent-and-trademark-office-patent-search-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets Petition Decisions API
  slug: open-us-patent-and-trademark-office-petition-decisions-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets PTAB Appeals API
  slug: open-us-patent-and-trademark-office-ptab-appeals-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets PTAB Interferences API
  slug: open-us-patent-and-trademark-office-ptab-interferences-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets PTAB Trials Decisions API
  slug: open-us-patent-and-trademark-office-ptab-trials-decisions-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets PTAB Trials Documents API
  slug: open-us-patent-and-trademark-office-ptab-trials-documents-api
- collection_type: open
  name: USPTO Open Data Portal Bulk Datasets PTAB Trials Proceedings API
  slug: open-us-patent-and-trademark-office-ptab-trials-proceedings-api
- collection_type: open
  name: USPTO Open Data Portal API
  slug: open-uspto-open-data-portal
- collection_type: open
  name: USPTO Trademark Status and Document Retrieval API
  slug: open-uspto-tsdr
common:
- group: commercial
  href: https://artifacts.apis.io/us-patent-and-trademark-office/plans/us-patent-and-trademark-office-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-patent-and-trademark-office-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-patent-and-trademark-office/rate-limits/us-patent-and-trademark-office-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-patent-and-trademark-office-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-patent-and-trademark-office/finops/us-patent-and-trademark-office-finops.yml
  title: ''
  type: FinOps
  url: finops/us-patent-and-trademark-office-finops.yml
- group: agent
  href: https://artifacts.apis.io/us-patent-and-trademark-office/agentic-access/us-patent-and-trademark-office-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-patent-and-trademark-office-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-patent-and-trademark-office/security/us-patent-and-trademark-office-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-patent-and-trademark-office-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/us-patent-and-trademark-office/authentication/us-patent-and-trademark-office-authentication.yml
  title: ''
  type: Authentication
  url: authentication/us-patent-and-trademark-office-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uspto.gov/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/USPTO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uspto
created: '2024-12-03'
description: The US Patent and Trademark Office (USPTO) is responsible for granting patents and registering trademarks to protect intellectual property in the United States. The USPTO examines patent applications to determine if an invention is new, non-obvious, and useful, and grants patents to those that meet the criteria. They also register trademarks, which are words, phrases, symbols, or designs that distinguish goods or services of one entity from another. The USPTO Open Data Portal provides free programmatic access to patent applications, PTAB trial proceedings, petition decisions, trademark status, and bulk datasets.
examples:
- key_count: 2
  name: Uspto Get Ptab Proceeding Example
  slug: uspto-get-ptab-proceeding-example
- key_count: 2
  name: Uspto Get Trademark Case Status Example
  slug: uspto-get-trademark-case-status-example
- key_count: 2
  name: Uspto Search Patent Applications Example
  slug: uspto-search-patent-applications-example
finops:
- has_sources: false
  method: generated
  name: US Patent and Trademark Office Finops
  primary_unit: request
  service_category: API
  slug: us-patent-and-trademark-office-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-patent-and-trademark-office.png
json_schemas:
- name: USPTO Patent Application
  property_count: 12
  slug: uspto-patent-application
- name: USPTO Trademark Case
  property_count: 11
  slug: uspto-trademark-case
json_structures:
- name: Uspto Patent Application Structure
  property_count: 0
  slug: uspto-patent-application-structure
jsonld:
- class_count: 3
  name: Us Patent And Trademark Office Context
  property_count: 21
  slug: us-patent-and-trademark-office-context
layout: provider
modified: '2026-05-19'
name: US Patent and Trademark Office
nav: Providers
network: true
overview: 'US Patent and Trademark Office publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Bulk Datasets API, Case Documents API, Case Status API, and 7 more. Tagged areas include Federal Government, Patents, Trademarks, Intellectual Property, and Open Data.


  The US Patent and Trademark Office catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  US Patent and Trademark Office''s developer surface includes authentication, engineering blog, and 7 more developer resources.'
plans:
- name: US Patent and Trademark Office Plans Pricing
  plan_count: 3
  slug: us-patent-and-trademark-office-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: US Patent and Trademark Office Rate Limits
  slug: us-patent-and-trademark-office-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: US Patent and Trademark Office — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: us-patent-and-trademark-office-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: US Patent and Trademark Office — uspto rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: uspto-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 13.3
      score: 14.6
      weight: 0.15
    base: 26.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 17
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.5
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/us-patent-and-trademark-office/us-patent-and-trademark-office-2026-06-20T200649.png
security:
- kind: authentication
  name: US Patent and Trademark Office Authentication
  slug: us-patent-and-trademark-office-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: US Patent and Trademark Office Domain Security
  slug: us-patent-and-trademark-office-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: us-patent-and-trademark-office
tags:
- Federal Government
- Patents
- Trademarks
- Intellectual Property
- Open Data
---
