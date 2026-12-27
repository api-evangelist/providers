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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Cenogram Agentic Access
  operation_count: 51
  slug: cenogram-pl-agentic-access
  summary_line: 51 operations · 2 acting
api_count: 1
apis:
- baseURL: https://cenogram.pl
  baseurl_source: declared
  description: Demographic and economic indicators from GUS BDL (Central Statistical Office)
  name: Cenogram Demographics API
  slug: cenogram-pl-demographics-api
- baseURL: https://cenogram.pl
  baseurl_source: declared
  description: 'Upcoming-infrastructure signals per municipality: public tenders, sewage-programme agglomerations, planned capital expenditure'
  name: Cenogram Infrastructure API
  slug: cenogram-pl-infrastructure-api
- baseURL: https://cenogram.pl
  baseurl_source: declared
  conformant_ops: 0
  description: District and location discovery
  name: Cenogram Locations API
  slug: cenogram-pl-locations-api
- baseURL: https://cenogram.pl
  baseurl_source: declared
  description: 'Parcel-first lookup: resolve a cadastral identifier, read the parcel core, the deed history recorded against it, and per-parcel context layers (flood, zoning, permits, buildings, heritage, landslide, '
  name: Cenogram Parcels API
  slug: cenogram-pl-parcels-api
- baseURL: https://cenogram.pl
  baseurl_source: declared
  conformant_ops: 0
  description: Geographic and polygon search
  name: Cenogram Spatial API
  slug: cenogram-pl-spatial-api
- baseURL: https://cenogram.pl
  baseurl_source: declared
  description: Market statistics and price data
  name: Cenogram Statistics API
  slug: cenogram-pl-statistics-api
- baseURL: https://cenogram.pl
  baseurl_source: declared
  description: Search and filter transactions
  name: Cenogram Transactions API
  slug: cenogram-pl-transactions-api
- description: The Districts API from Cenogram, for districts.
  name: Cenogram Districts API
  slug: cenogram-pl-districts-api
- description: The Infrastructure Signals API from Cenogram, for infrastructure signals.
  name: Cenogram Infrastructure Signals API
  slug: cenogram-pl-infrastructure-signals-api
- description: The Permits API from Cenogram, for permits.
  name: Cenogram Permits API
  slug: cenogram-pl-permits-api
- description: The Price Per M2 API from Cenogram, for price per m2.
  name: Cenogram Price Per M2 API
  slug: cenogram-pl-price-per-m2-api
- description: The Stats API from Cenogram, for stats.
  name: Cenogram Stats API
  slug: cenogram-pl-stats-api
- description: The Streets API from Cenogram, for streets.
  name: Cenogram Streets API
  slug: cenogram-pl-streets-api
- description: The Valuations API from Cenogram, for valuations.
  name: Cenogram Valuations API
  slug: cenogram-pl-valuations-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/cenogram-pl/capabilities/cenogram-pl-capability-edges.yml
  title: Cenogram Business Capability Map
  type: CapabilityMap
  url: capabilities/cenogram-pl-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cenogram-pl/agentic-access/cenogram-pl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cenogram-pl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cenogram-pl/plans/cenogram-pl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cenogram-pl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cenogram-pl/rules/cenogram-pl-rules.yml
  title: ''
  type: Spectral
  url: rules/cenogram-pl-rules.yml
- group: design
  href: https://artifacts.apis.io/cenogram-pl/vocabulary/cenogram-pl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cenogram-pl-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cenogram-pl/errors/cenogram-pl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cenogram-pl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cenogram-pl/conformance/cenogram-pl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cenogram-pl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cenogram-pl/llms/cenogram-pl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cenogram-pl-llms.txt
- group: agent
  href: https://artifacts.apis.io/cenogram-pl/well-known/cenogram-pl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cenogram-pl-well-known.yml
- group: other
  href: https://artifacts.apis.io/cenogram-pl/hosts/cenogram-pl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cenogram-pl-hosts.yml
- group: other
  href: https://artifacts.apis.io/cenogram-pl/vendors/cenogram-pl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cenogram-pl-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://cenogram.pl/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cenogram
- group: auth
  href: https://artifacts.apis.io/cenogram-pl/authentication/cenogram-pl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cenogram-pl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cenogram-pl/security/cenogram-pl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cenogram-pl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cenogram.pl/
- group: docs
  title: ''
  type: Documentation
  url: https://cenogram.pl/api
- group: commercial
  title: ''
  type: Pricing
  url: https://cenogram.pl/api#cennik
- group: commercial
  href: https://artifacts.apis.io/cenogram-pl/terms/cenogram-pl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cenogram-pl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cenogram-pl/privacy/cenogram-pl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cenogram-pl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cenogram-pl/eligibility/cenogram-pl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cenogram-pl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cenogram-pl/ai-preferences/cenogram-pl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cenogram-pl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cenogram-pl/data-license/cenogram-pl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cenogram-pl-data-license.yml
created: '2026-11-04'
description: Cenogram provides a comprehensive database of real estate transaction prices across Poland, offering over 8 million transaction records from 2003 onward. Users can filter by region, date, and property type, view maps, and download comparable transaction sets for appraisal reports. The platform targets appraisers, analysts, and real estate professionals seeking accurate market data.
image: https://cenogram.pl/og/s/home/og.png
json_schemas:
- name: PostApiV1ParcelsSpatialRequest
  property_count: 1
  slug: cenogram-pl-post-api-v1-parcels-spatial-request
- name: PostApiV1TransactionsSpatialRequest
  property_count: 1
  slug: cenogram-pl-post-api-v1-transactions-spatial-request
jsonld:
- class_count: 2
  name: Cenogram Pl Context
  property_count: 1
  slug: cenogram-pl-context
layout: provider
modified: '2026-11-04'
name: Cenogram
nav: Providers
network: true
overview: 'Cenogram publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Demographics API, Infrastructure API, Locations API, and 11 more. Tagged areas include Company, Real Estate, Data, Analytics, and Poland.


  The Cenogram catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cenogram''s developer surface includes API reference, authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: Cenogram Plans Pricing
  plan_count: 5
  slug: cenogram-pl-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Cenogram API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: cenogram-pl-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.47
  coverage:
    artifact_dirs: 28
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 38.1
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 43.8
      derived: 8
      marker_coverage: 50.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cenogram Authentication
  slug: cenogram-pl-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cenogram Domain Security
  slug: cenogram-pl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cenogram-pl
tags:
- Company
- Real Estate
- Data
- Analytics
- Poland
website: https://cenogram.pl/
---
