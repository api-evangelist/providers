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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Vaeo Agentic Access
  operation_count: 17
  slug: vaeo-com-au-agentic-access
  summary_line: 17 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Admin API from Vaeo, for admin.
  name: Vaeo Admin API
  slug: vaeo-com-au-admin-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Export.csv API from Vaeo, for export.csv.
  name: Vaeo Export.csv API
  slug: vaeo-com-au-export-csv-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Login API from Vaeo, for login.
  name: Vaeo Login API
  slug: vaeo-com-au-login-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Logout API from Vaeo, for logout.
  name: Vaeo Logout API
  slug: vaeo-com-au-logout-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Me API from Vaeo, for me.
  name: Vaeo Me API
  slug: vaeo-com-au-me-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Region API from Vaeo, for region.
  name: Vaeo Region API
  slug: vaeo-com-au-region-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Regions API from Vaeo, for regions.
  name: Vaeo Regions API
  slug: vaeo-com-au-regions-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Roaster API from Vaeo, for roaster.
  name: Vaeo Roaster API
  slug: vaeo-com-au-roaster-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Suburb API from Vaeo, for suburb.
  name: Vaeo Suburb API
  slug: vaeo-com-au-suburb-api
- baseURL: https://app.vaeo.com.au
  baseurl_source: declared
  description: The Venue API from Vaeo, for venue.
  name: Vaeo Venue API
  slug: vaeo-com-au-venue-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/vaeo-com-au/vocabulary/vaeo-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaeo-com-au-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vaeo-com-au/data-model/vaeo-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaeo-com-au-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vaeo-com-au/agentic-access/vaeo-com-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaeo-com-au-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vaeo-com-au/rules/vaeo-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/vaeo-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/vaeo-com-au/errors/vaeo-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaeo-com-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaeo-com-au/conformance/vaeo-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaeo-com-au-conformance.yml
- group: other
  href: https://artifacts.apis.io/vaeo-com-au/hosts/vaeo-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaeo-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaeo-com-au/vendors/vaeo-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vaeo-com-au-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vaeo-com-au/security/vaeo-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaeo-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaeo.com.au/
- group: operate
  title: ''
  type: Support
  url: https://vaeo.com.au/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaeo.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaeo.com.au/terms
created: '2026-11-27'
description: Vaeo provides AI-powered discovery reports for local Australian businesses, showing how often major AI assistants name a business in response to customer queries. By analyzing AI outputs across multiple platforms, Vaeo helps businesses understand their visibility and identify competitors that appear in AI responses. The service offers detailed reports, competitor comparisons, and insights into AI naming patterns, aiming to improve online presence and marketing strategies.
image: https://vaeo.com.au/og.png?v=4
json_schemas:
- name: AttributeState
  property_count: 0
  slug: vaeo-com-au-attribute-state
- name: Login
  property_count: 0
  slug: vaeo-com-au-login
layout: provider
modified: '2026-11-27'
name: Vaeo
nav: Providers
network: true
overview: 'Vaeo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Admin API, Export.csv API, Login API, and 7 more. Tagged areas include Artificial Intelligence, Business Intelligence, Marketing, Australia, and Analytics.


  The Vaeo catalog on APIs.io includes 1 Spectral governance ruleset.


  Vaeo''s developer surface includes support and 12 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Vaeo API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: vaeo-com-au-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 44.7
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Vaeo Domain Security
  slug: vaeo-com-au-domain-security
  summary_line: TLSv1.3
slug: vaeo-com-au
tags:
- Artificial Intelligence
- Business Intelligence
- Marketing
- Australia
- Analytics
website: https://vaeo.com.au/
---
