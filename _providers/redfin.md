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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Redfin Agentic Access
  operation_count: 19
  slug: redfin-agentic-access
  summary_line: 19 operations
api_count: 3
apis:
- baseURL: https://www.redfin.com/stingray
  baseurl_source: spec
  description: Endpoints for exporting property search results in CSV format.
  name: Redfin CSV Export API
  slug: redfin-csv-export-api
- baseURL: https://redfin-public-data.s3.us-west-2.amazonaws.com
  baseurl_source: spec
  description: Downloadable housing market tracker datasets segmented by region level.
  name: Redfin Market Tracker API
  slug: redfin-market-tracker-api
- baseURL: https://www.redfin.com/stingray
  baseurl_source: spec
  description: Endpoints for regional aggregate and historical market trends.
  name: Redfin Market Trends API
  slug: redfin-market-trends-api
- baseURL: https://www.redfin.com/stingray
  baseurl_source: spec
  description: Endpoints for neighborhood statistics, commute data, and area info.
  name: Redfin Neighborhood API
  slug: redfin-neighborhood-api
- baseURL: https://www.redfin.com/stingray
  baseurl_source: spec
  description: Endpoints for retrieving detailed information about a specific property.
  name: Redfin Property Details API
  slug: redfin-property-details-api
- baseURL: https://www.redfin.com/stingray
  baseurl_source: spec
  description: Endpoints for searching properties by location, region, and filters.
  name: Redfin Search API
  slug: redfin-search-api
- baseURL: https://www.redfin.com/stingray
  baseurl_source: spec
  description: Endpoints for automated valuation model (AVM) data and estimates.
  name: Redfin Valuation API
  slug: redfin-valuation-api
artifact_total: 32
collections:
- collection_type: open
  name: Redfin Data Center CSV Export API
  slug: open-redfin-csv-export-api
- collection_type: open
  name: Redfin Data Center
  slug: open-redfin-data-center
- collection_type: open
  name: Redfin GIS CSV Export API
  slug: open-redfin-gis-csv-api
- collection_type: open
  name: Redfin Data Center CSV Export Market Tracker API
  slug: open-redfin-market-tracker-api
- collection_type: open
  name: Redfin Data Center CSV Export Market Trends API
  slug: open-redfin-market-trends-api
- collection_type: open
  name: Redfin Data Center CSV Export Neighborhood API
  slug: open-redfin-neighborhood-api
- collection_type: open
  name: Redfin Data Center CSV Export Property Details API
  slug: open-redfin-property-details-api
- collection_type: open
  name: Redfin Data Center CSV Export Search API
  slug: open-redfin-search-api
- collection_type: open
  name: Redfin Stingray API
  slug: open-redfin-stingray-api
- collection_type: open
  name: Redfin Data Center CSV Export Valuation API
  slug: open-redfin-valuation-api
common:
- group: design
  href: https://artifacts.apis.io/redfin/rules/redfin-rules.yml
  title: ''
  type: Spectral
  url: rules/redfin-rules.yml
- group: design
  href: https://artifacts.apis.io/redfin/rules/redfin-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/redfin-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/redfin/data-model/redfin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redfin-data-model.yml
- group: design
  href: https://artifacts.apis.io/redfin/conformance/redfin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redfin-conformance.yml
- group: other
  href: https://artifacts.apis.io/redfin/overlays/redfin-market-tracker-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/redfin-market-tracker-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/redfin/well-known/redfin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redfin-well-known.yml
- group: other
  href: https://artifacts.apis.io/redfin/hosts/redfin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redfin-hosts.yml
- group: build
  href: https://artifacts.apis.io/redfin/integrations/redfin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/redfin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/redfin/vendors/redfin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redfin-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.redfin.com/guides/buy
- group: commercial
  href: https://artifacts.apis.io/redfin/plans/redfin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redfin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/redfin/rate-limits/redfin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redfin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redfin/finops/redfin-finops.yml
  title: ''
  type: FinOps
  url: finops/redfin-finops.yml
- group: other
  href: https://artifacts.apis.io/redfin/capabilities/redfin-capability-edges.yml
  title: Redfin Business Capability Map
  type: CapabilityMap
  url: capabilities/redfin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/redfin/agentic-access/redfin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redfin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/redfin/security/redfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redfin-domain-security.yml
- group: company
  title: Redfin Website
  type: Website
  url: https://www.redfin.com
- group: company
  title: Redfin Blog
  type: Blog
  url: https://www.redfin.com/news/
- group: operate
  title: Redfin Support
  type: Support
  url: https://support.redfin.com
- group: commercial
  title: Redfin Privacy Policy
  type: PrivacyPolicy
  url: https://www.redfin.com/about/privacy-policy
- group: commercial
  title: Redfin Terms of Use
  type: TermsOfService
  url: https://www.redfin.com/about/terms-of-use
- group: start
  title: Redfin Login
  type: Login
  url: https://www.redfin.com/login
- group: other
  title: Redfin Data Center
  type: DataCenter
  url: https://www.redfin.com/news/data-center/
- group: company
  title: Redfin News Room
  type: News
  url: https://www.redfin.com/news/
- group: company
  title: Redfin on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/redfin
- group: other
  title: Redfin on X
  type: X
  url: https://twitter.com/redfin
- group: company
  title: Redfin Investor Relations
  type: InvestorRelations
  url: https://investors.redfin.com/
- group: build
  title: Redfin GitHub
  type: GitHubOrg
  url: https://github.com/redfin
- group: build
  title: ''
  type: Integrations
  url: https://www.redfin.com/partners
- group: commercial
  href: https://artifacts.apis.io/redfin/terms/redfin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/redfin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/redfin/privacy/redfin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redfin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/redfin/eligibility/redfin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/redfin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/redfin/ai-preferences/redfin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/redfin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/redfin/data-license/redfin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/redfin-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Redfins website provides only HTML HTML HTML ... (the rest truncated)
  evidence:
  - status: 200
    url: https://www.redfin?
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-20'
description: Redfin is a technology-powered real estate brokerage that provides property search, home value estimates, listing details, neighborhood statistics, commute data, and downloadable housing market data across the United States. Their platform exposes a Stingray REST API used by the Redfin website and mobile apps, a GIS CSV Export endpoint for bulk property downloads, and the Redfin Data Center for time-series housing market statistics at national, metro, state, county, city, ZIP code, and neighborhood levels.
examples:
- key_count: 2
  name: Redfin Gis Search Example
  slug: redfin-gis-search-example
- key_count: 3
  name: Redfin Market Tracker Example
  slug: redfin-market-tracker-example
- key_count: 2
  name: Redfin Property Details Example
  slug: redfin-property-details-example
finops:
- has_sources: true
  method: generated
  name: Redfin Finops
  primary_unit: ''
  service_category: Real Estate Data
  slug: redfin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/redfin.png
json_schemas:
- name: Redfin Market Tracker Record
  property_count: 38
  slug: redfin-market-tracker
- name: Redfin Property
  property_count: 25
  slug: redfin-property
json_structures:
- name: Redfin Market Tracker Structure
  property_count: 0
  slug: redfin-market-tracker-structure
- name: Redfin Property Structure
  property_count: 0
  slug: redfin-property-structure
jsonld:
- class_count: 0
  name: Redfin Context
  property_count: 4
  slug: redfin-context
layout: provider
modified: '2026-05-19'
name: Redfin
nav: Providers
network: true
overview: 'Redfin publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including CSV Export API, Market Tracker API, Market Trends API, and 4 more. Tagged areas include CSV Export, GIS, Home Values, Housing Market, and Listings.


  The Redfin catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Redfin''s developer surface includes documentation, engineering blog, support, product news, and 30 more developer resources.'
plans:
- name: Redfin Plans Pricing
  plan_count: 1
  slug: redfin-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Redfin Rate Limits
  slug: redfin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Redfin — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: redfin-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Redfin API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 6
  slug: redfin-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 38.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.77
  coverage:
    artifact_dirs: 34
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 46.8
    contract_governance: 28.0
    contract_quality: 61.3
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/redfin/redfin-2026-08-17T125152.png
security:
- kind: domain-security
  name: Redfin Domain Security
  slug: redfin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: redfin
tags:
- CSV Export
- GIS
- Home Values
- Housing Market
- Listings
- Property Data
- Real Estate
website: https://www.redfin.com
---
