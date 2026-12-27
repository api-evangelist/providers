---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Southern Company Customer Account API provides access to utility account data for Alabama Power, Georgia Power, and Mississippi Power customers. It supports reading energy usage data, account bala
  name: Southern Company Customer Account API
  slug: southern-company-customer-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/southern/plans/southern-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/southern-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/southern/rate-limits/southern-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/southern-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/southern/finops/southern-finops.yml
  title: ''
  type: FinOps
  url: finops/southern-finops.yml
- group: auth
  href: https://artifacts.apis.io/southern/security/southern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/southern-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.southerncompany.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.southerncompany.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Southern-Company-HA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/southern-company
- group: other
  title: ''
  type: X
  url: https://twitter.com/SouthernCompany
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/SOCompany
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/southern/refs/heads/main/json-ld/southern-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/southern/refs/heads/main/vocabulary/southern-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.southerncompany.com/newsroom.html
created: '2026-03-21'
description: Southern Company is a leading American gas and electric utility holding company headquartered in Atlanta, Georgia. Through its subsidiaries — Alabama Power, Georgia Power, Mississippi Power, Southern Natural Gas, and Southern Company Gas — it serves 9 million gas and electric utility customers across 6 states. Southern Company is a Fortune 500 company with operations spanning electricity generation, transmission, distribution, and natural gas distribution.
examples:
- key_count: 8
  name: Southern Company Energy Usage Example
  slug: southern-energy-usage-example
- key_count: 10
  name: Southern Company Utility Account Example
  slug: southern-utility-account-example
finops:
- has_sources: true
  method: generated
  name: Southern Company Finops
  primary_unit: ''
  service_category: Regulated Electric and Gas Utility
  slug: southern-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/southern.png
json_schemas:
- name: Southern Company Energy Usage
  property_count: 9
  slug: southern-energy-usage
- name: Southern Company Utility Account
  property_count: 10
  slug: southern-utility-account
json_structures:
- name: Southern Company Utility Account Structure
  property_count: 0
  slug: southern-utility-account-structure
jsonld:
- class_count: 12
  name: Southern Context
  property_count: 13
  slug: southern-context
layout: provider
modified: '2026-07-25'
name: Southern Company
nav: Providers
network: true
overview: 'Southern Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Electric Utility, Natural Gas, and Energy.


  The Southern Company catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Southern Company''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Southern Company Plans Pricing
  plan_count: 1
  slug: southern-plans-pricing
press:
- date: ''
  title: SREB Commission on AI in Education
  url: https://www.sreb.org/sreb-commission-ai-education
- date: ''
  title: Artificial intelligence is on a path to become ...
  url: https://www.facebook.com/reviewjournal/posts/artificial-intelligence-is-on-a-path-to-become-as-revolutionary-a-technology-as-/1401401078695566/
- date: ''
  title: Southern Company Subsidiaries Among the First To Use AI ...
  url: https://csrwire.com/press-release/southern-company-subsidiaries-among-first-use-ai-enhance-worker-safety/
- date: ''
  title: Trump's “AI Action Plan” would let billionaire tech ...
  url: https://www.selc.org/press-release/trumps-ai-action-plan-would-let-billionaire-tech-companies-steamroll-local-communities/
- date: ''
  title: Energy Department Announces Partnership to Ensure ...
  url: https://www.energy.gov/articles/energy-department-announces-partnership-ensure-affordable-energy-and-power-americas-ai
random_paper: 8
rate_limits:
- limit_count: 1
  name: Southern Company Rate Limits
  slug: southern-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Southern Company — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: southern-jsonschema-spectral-rules
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 59.3
    catalog_earned_first_party: 0.0
    catalog_gap: 55.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 31.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/southern/southern-2026-06-20T194228.png
security:
- kind: domain-security
  name: Southern Company Domain Security
  slug: southern-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: southern
tags:
- Fortune 500
- Electric Utility
- Natural Gas
- Energy
website: https://www.southerncompany.com
---
