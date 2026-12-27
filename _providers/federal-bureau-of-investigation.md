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
    error_semantics: verified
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Federal Bureau of Investigation Agentic Access
  operation_count: 4
  slug: federal-bureau-of-investigation-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: The FBI Crime Data Explorer (CDE) provides public access to Uniform Crime Reporting (UCR) data through a JSON API. The API exposes summary statistics, agency-level participation, offense and arrest co
  name: FBI Crime Data Explorer
  slug: crime-data-explorer
- baseURL: https://api.usa.gov/crime/fbi/cde
  baseurl_source: declared
  description: Art Crime API
  name: Federal Bureau of Investigation Artcrimes API
  slug: federal-bureau-of-investigation-artcrimes-api
- baseURL: https://api.usa.gov/crime/fbi/cde
  baseurl_source: declared
  description: Wanted API
  name: Federal Bureau of Investigation Wanted API
  slug: federal-bureau-of-investigation-wanted-api
artifact_total: 14
collections:
- collection_type: open
  name: FBI Most Wanted List API
  slug: open-federal-bureau-of-investigation-list-api
- collection_type: open
  name: FBI Most Wanted
  slug: open-most-wanted-api
common:
- group: design
  href: https://artifacts.apis.io/federal-bureau-of-investigation/rules/federal-bureau-of-investigation-rules.yml
  title: ''
  type: Spectral
  url: rules/federal-bureau-of-investigation-rules.yml
- group: design
  href: https://artifacts.apis.io/federal-bureau-of-investigation/json-ld/federal-bureau-of-investigation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/federal-bureau-of-investigation-context.jsonld
- group: design
  href: https://artifacts.apis.io/federal-bureau-of-investigation/vocabulary/federal-bureau-of-investigation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/federal-bureau-of-investigation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/federal-bureau-of-investigation/data-model/federal-bureau-of-investigation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/federal-bureau-of-investigation-data-model.yml
- group: design
  href: https://artifacts.apis.io/federal-bureau-of-investigation/errors/federal-bureau-of-investigation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/federal-bureau-of-investigation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/federal-bureau-of-investigation/conformance/federal-bureau-of-investigation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/federal-bureau-of-investigation-conformance.yml
- group: other
  href: https://artifacts.apis.io/federal-bureau-of-investigation/hosts/federal-bureau-of-investigation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/federal-bureau-of-investigation-hosts.yml
- group: other
  href: https://artifacts.apis.io/federal-bureau-of-investigation/vendors/federal-bureau-of-investigation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/federal-bureau-of-investigation-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fbi.gov/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fbi.gov/news
- group: other
  href: https://artifacts.apis.io/federal-bureau-of-investigation/capabilities/federal-bureau-of-investigation-capability-edges.yml
  title: Federal Bureau of Investigation Business Capability Map
  type: CapabilityMap
  url: capabilities/federal-bureau-of-investigation-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/federal-bureau-of-investigation/plans/federal-bureau-of-investigation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/federal-bureau-of-investigation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/federal-bureau-of-investigation/rate-limits/federal-bureau-of-investigation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/federal-bureau-of-investigation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/federal-bureau-of-investigation/finops/federal-bureau-of-investigation-finops.yml
  title: ''
  type: FinOps
  url: finops/federal-bureau-of-investigation-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fbi.gov/news/stories
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fbi.gov/news/stories/RSS
- group: agent
  href: https://artifacts.apis.io/federal-bureau-of-investigation/agentic-access/federal-bureau-of-investigation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/federal-bureau-of-investigation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/federal-bureau-of-investigation/security/federal-bureau-of-investigation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/federal-bureau-of-investigation-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fbi-cde
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fbi
- group: company
  title: ''
  type: Website
  url: https://www.fbi.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fbi.gov/services
created: '2024-10-18'
description: The Federal Bureau of Investigation (FBI) is the United States' domestic intelligence and security service and its principal federal law enforcement agency. It operates a range of public data APIs that provide access to crime statistics, most‑wanted fugitive information, and other law‑enforcement resources via the Crime Data Explorer platform. These APIs enable developers, researchers, and journalists to retrieve structured data on uniform crime reporting, national incident‑based reporting, and related public safety metrics, supporting transparency and data‑driven analysis of crime trends across the nation.
finops:
- has_sources: false
  method: generated
  name: Federal Bureau of Investigation Finops
  primary_unit: request
  service_category: API
  slug: federal-bureau-of-investigation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/federal-bureau-of-investigation.png
json_schemas:
- name: ArtCrimeResultSet
  property_count: 3
  slug: federal-bureau-of-investigation-art-crime-result-set
- name: WantedResultSet
  property_count: 3
  slug: federal-bureau-of-investigation-wanted-result-set
jsonld:
- class_count: 9
  name: Federal Bureau Of Investigation Context
  property_count: 63
  slug: federal-bureau-of-investigation-context
layout: provider
modified: '2026-10-06'
name: Federal Bureau of Investigation
nav: Providers
network: true
overview: 'Federal Bureau of Investigation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Artcrimes API, Wanted API, and 1 more. Tagged areas include FBI, Federal Government, Government, Law Enforcement, and Crime.


  The Federal Bureau of Investigation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Federal Bureau of Investigation''s developer surface includes engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Federal Bureau of Investigation Plans Pricing
  plan_count: 3
  slug: federal-bureau-of-investigation-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Federal Bureau of Investigation Rate Limits
  slug: federal-bureau-of-investigation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Federal Bureau of Investigation API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: federal-bureau-of-investigation-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 13.3
      score: 12.8
      weight: 0.15
    base: 34.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 64.7
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/federal-bureau-of-investigation/federal-bureau-of-investigation-2026-06-20T181110.png
security:
- kind: domain-security
  name: Federal Bureau of Investigation Domain Security
  slug: federal-bureau-of-investigation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: federal-bureau-of-investigation
tags:
- FBI
- Federal Government
- Government
- Law Enforcement
- Crime
- Public APIs
website: https://www.fbi.gov/
---
