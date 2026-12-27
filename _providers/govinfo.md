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
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GovInfo Agentic Access
  operation_count: 11
  slug: govinfo-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://api.govinfo.gov
  baseurl_source: declared
  description: Discover new and updated documents based on GovInfo lastModified date/time
  name: GovInfo Collections API
  slug: govinfo-collections-api
- baseURL: https://api.govinfo.gov
  baseurl_source: declared
  description: Return content and metadata for individual packages
  name: GovInfo Packages API
  slug: govinfo-packages-api
- baseURL: https://api.govinfo.gov
  baseurl_source: declared
  description: Discover documents on GovInfo based on official publication date
  name: GovInfo Published API
  slug: govinfo-published-api
- baseURL: https://api.govinfo.gov
  baseurl_source: declared
  description: Discover relationships between documents available on GovInfo
  name: GovInfo Related API
  slug: govinfo-related-api
- baseURL: https://api.govinfo.gov
  baseurl_source: declared
  description: Discover documents on GovInfo using search queries and field operators available in the GovInfo UI
  name: GovInfo Search API
  slug: govinfo-search-api
artifact_total: 18
collections:
- collection_type: open
  name: GovInfo Collections API
  slug: open-govinfo-collections-api
- collection_type: open
  name: GovInfo Collections Packages API
  slug: open-govinfo-packages-api
- collection_type: open
  name: GovInfo Collections Published API
  slug: open-govinfo-published-api
- collection_type: open
  name: GovInfo Collections Related API
  slug: open-govinfo-related-api
- collection_type: open
  name: GovInfo Collections Search API
  slug: open-govinfo-search-api
- collection_type: open
  name: GovInfo API
  slug: open-openapi
common:
- group: commercial
  href: https://artifacts.apis.io/govinfo/plans/govinfo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govinfo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/govinfo/rate-limits/govinfo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/govinfo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/govinfo/finops/govinfo-finops.yml
  title: ''
  type: FinOps
  url: finops/govinfo-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.govinfo.gov/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.govinfo.gov/
- group: agent
  href: https://artifacts.apis.io/govinfo/agentic-access/govinfo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govinfo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/govinfo/security/govinfo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govinfo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/govinfo/authentication/govinfo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/govinfo-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.govinfo.gov
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.govinfo.gov/developers
- group: docs
  title: ''
  type: Documentation
  url: https://api.govinfo.gov/docs/
- group: start
  title: ''
  type: Signup
  url: https://www.govinfo.gov/api-signup
- group: build
  title: ''
  type: GitHub
  url: https://github.com/usgpo/api
- group: auth
  title: ''
  type: Authentication
  url: https://api.data.gov
- group: commercial
  title: ''
  type: License
  url: https://github.com/usgpo/api/blob/master/LICENSE.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govinfo.gov/about/policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govinfo.gov/privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.govinfo.gov/integrations
- group: commercial
  href: https://artifacts.apis.io/govinfo/terms/govinfo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/govinfo-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/govinfo/data-license/govinfo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/govinfo-data-license.yml
created: '2024-11-14'
description: The GovInfo API, provided by the U.S. Government Publishing Office (GPO), provides services for developers and webmasters to access GovInfo content and metadata, including search, packages, granules, collections, related items, and published documents.
finops:
- has_sources: false
  method: generated
  name: GovInfo Finops
  primary_unit: request
  service_category: API
  slug: govinfo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/govinfo.png
layout: provider
modified: '2026-10-06'
name: GovInfo
nav: Providers
network: true
overview: 'GovInfo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Collections API, Packages API, Published API, and 2 more. Tagged areas include Federal Government, Government Publishing, Documents, and Open Data.


  The GovInfo catalog on APIs.io includes 1 Spectral governance ruleset.


  GovInfo''s developer surface includes authentication, developer portal, documentation, signup flow, GitHub presence, and 15 more developer resources.'
plans:
- name: GovInfo Plans Pricing
  plan_count: 3
  slug: govinfo-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: GovInfo Rate Limits
  slug: govinfo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: GovInfo API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 1
  slug: govinfo-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 35.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.75
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 53.2
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/govinfo/govinfo-2026-06-20T182303.png
security:
- kind: authentication
  name: GovInfo Authentication
  slug: govinfo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GovInfo Domain Security
  slug: govinfo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: govinfo
tags:
- Federal Government
- Government Publishing
- Documents
- Open Data
website: https://www.govinfo.gov/
---
