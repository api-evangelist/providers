---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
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
    openapi_examples: verified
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Consumer Financial Protection Bureau (CFPB) Agentic Access
  operation_count: 26
  slug: cfpb-agentic-access
  summary_line: 26 operations · 5 acting
api_count: 3
apis:
- baseURL: https://ffiec.cfpb.gov/v2/data-browser-api
  baseurl_source: contract
  description: Aggregated HMDA data reports
  name: Consumer Financial Protection Bureau (CFPB) Aggregations API
  slug: cfpb-aggregations-api
- baseURL: https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/
  baseurl_source: declared
  conformant_ops: 1
  description: These endpoints provide access to consumer complaints
  name: Consumer Financial Protection Bureau (CFPB) Complaints API
  slug: cfpb-complaints-api
- baseURL: https://ffiec.cfpb.gov/v2/data-browser-api
  baseurl_source: contract
  description: HMDA data as CSV downloads
  name: Consumer Financial Protection Bureau (CFPB) CSV API
  slug: cfpb-csv-api
- baseURL: https://ffiec.cfpb.gov
  baseurl_source: contract
  description: Submission edit and validation reports
  name: Consumer Financial Protection Bureau (CFPB) Edits API
  slug: cfpb-edits-api
- baseURL: https://ffiec.cfpb.gov/v2/data-browser-api
  baseurl_source: contract
  description: HMDA filing institution information
  name: Consumer Financial Protection Bureau (CFPB) Filers API
  slug: cfpb-filers-api
- baseURL: https://ffiec.cfpb.gov
  baseurl_source: contract
  description: HMDA filing management
  name: Consumer Financial Protection Bureau (CFPB) Filings API
  slug: cfpb-filings-api
- baseURL: https://ffiec.cfpb.gov
  baseurl_source: contract
  description: Service health check
  name: Consumer Financial Protection Bureau (CFPB) Health API
  slug: cfpb-health-api
- baseURL: https://ffiec.cfpb.gov
  baseurl_source: contract
  description: Financial institution information
  name: Consumer Financial Protection Bureau (CFPB) Institutions API
  slug: cfpb-institutions-api
- baseURL: https://ffiec.cfpb.gov
  baseurl_source: contract
  description: HMDA data submission management
  name: Consumer Financial Protection Bureau (CFPB) Submissions API
  slug: cfpb-submissions-api
- baseURL: https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/
  baseurl_source: declared
  description: These endpoints provide access aggregated consumer complaint data
  name: Consumer Financial Protection Bureau (CFPB) Trends API
  slug: cfpb-trends-api
- baseURL: https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/
  baseurl_source: declared
  description: These endpoints support the typeahead boxes in the UI
  name: Consumer Financial Protection Bureau (CFPB) Typeahead API
  slug: cfpb-typeahead-api
artifact_total: 34
collections:
- collection_type: open
  name: Consumer Complaint Database Aggregations API
  slug: open-cfpb-aggregations-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Complaints API
  slug: open-cfpb-complaints-api
- collection_type: open
  name: Consumer Complaint Database Aggregations CSV API
  slug: open-cfpb-csv-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Edits API
  slug: open-cfpb-edits-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Filers API
  slug: open-cfpb-filers-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Filings API
  slug: open-cfpb-filings-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Health API
  slug: open-cfpb-health-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Institutions API
  slug: open-cfpb-institutions-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Submissions API
  slug: open-cfpb-submissions-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Trends API
  slug: open-cfpb-trends-api
- collection_type: open
  name: Consumer Complaint Database Aggregations Typeahead API
  slug: open-cfpb-typeahead-api
common:
- group: other
  href: https://artifacts.apis.io/cfpb/capabilities/cfpb-capability-edges.yml
  title: Consumer Financial Protection Bureau (CFPB) Business Capability Map
  type: CapabilityMap
  url: capabilities/cfpb-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cfpb/ccdb5-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/cfpb/ccdb5-api/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cfpb/ccdb5-api/blob/main/CONTRIBUTING.md
- group: commercial
  title: CC0-1.0
  type: License
  url: https://github.com/cfpb/ccdb5-api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/cfpb/agentic-access/cfpb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cfpb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cfpb/security/cfpb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cfpb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cfpb/authentication/cfpb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cfpb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.consumerfinance.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://cfpb.github.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cfpb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/consumer-financial-protection-bureau/
- group: company
  title: ''
  type: Blog
  url: https://www.consumerfinance.gov/about-us/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.consumerfinance.gov/data-research/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.consumerfinance.gov/
- group: other
  title: ''
  type: X
  url: https://twitter.com/CFPB
- group: commercial
  href: https://artifacts.apis.io/cfpb/plans/cfpb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cfpb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cfpb/rate-limits/cfpb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cfpb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cfpb/finops/cfpb-finops.yml
  title: ''
  type: FinOps
  url: finops/cfpb-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.consumerfinance.gov/about-us/newsroom/feed/
created: '2026-06-13'
description: The Consumer Financial Protection Bureau (CFPB) provides public REST APIs for searching consumer financial complaint data, accessing Home Mortgage Disclosure Act (HMDA) mortgage lending records, and retrieving regulatory filing data. These APIs support financial researchers, journalists, developers, and the general public in understanding consumer financial markets and lending practices across the United States.
examples:
- key_count: 17
  name: Consumer Financial Protection Bureau (CFPB) Complaint Example
  slug: cfpb-complaint-example
- key_count: 2
  name: Consumer Financial Protection Bureau (CFPB) Hmda Aggregation Example
  slug: cfpb-hmda-aggregation-example
finops:
- has_sources: false
  method: generated
  name: Consumer Financial Protection Bureau (CFPB) Finops
  primary_unit: ''
  service_category: ''
  slug: cfpb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cfpb.png
json_schemas:
- name: Complaint
  property_count: 17
  slug: cfpb-complaint
- name: HMDA Loan Application Register (LAR) Record
  property_count: 28
  slug: cfpb-hmda-lar
jsonld:
- class_count: 2
  name: Cfpb Context
  property_count: 39
  slug: cfpb-context
layout: provider
modified: '2026-06-13'
name: Consumer Financial Protection Bureau (CFPB)
nav: Providers
network: true
overview: 'Consumer Financial Protection Bureau (CFPB) publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Aggregations API, Complaints API, CSV API, and 8 more. Tagged areas include Consumer Finance, Government, Complaints, Mortgage, and HMDA.


  The Consumer Financial Protection Bureau (CFPB) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Consumer Financial Protection Bureau (CFPB)''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Consumer Financial Protection Bureau (CFPB) Plans Pricing
  plan_count: 2
  slug: cfpb-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Consumer Financial Protection Bureau (CFPB) Rate Limits
  slug: cfpb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Consumer Financial Protection Bureau (CFPB) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cfpb-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.3
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.24
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 60.2
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cfpb/cfpb-2026-06-20T174148.png
security:
- kind: authentication
  name: Consumer Financial Protection Bureau (CFPB) Authentication
  slug: cfpb-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Consumer Financial Protection Bureau (CFPB) Domain Security
  slug: cfpb-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cfpb
tags:
- Consumer Finance
- Government
- Complaints
- Mortgage
- HMDA
- Financial Data
- Regulatory
- Open Data
- Consumer Protection
- Federal Government
- Financial Services
website: https://www.consumerfinance.gov/
---
