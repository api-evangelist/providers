---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  name: OpenFEMA Agentic Access
  operation_count: 9
  slug: fema-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Self-describing metadata - dataset list and data dictionaries.
  name: OpenFEMA Catalog API
  slug: fema-catalog-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Federally declared disasters.
  name: OpenFEMA Disaster Declarations API
  slug: fema-disaster-declarations-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: Hazard Mitigation Assistance (HMA) grant program data.
  name: OpenFEMA Hazard Mitigation API
  slug: fema-hazard-mitigation-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: Integrated Public Alert and Warning System archived alerts.
  name: OpenFEMA IPAWS API
  slug: fema-ipaws-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: National Flood Insurance Program redacted policy and claims data.
  name: OpenFEMA NFIP API
  slug: fema-nfip-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: FEMA Public Assistance (PA) grant program data.
  name: OpenFEMA Public Assistance API
  slug: fema-public-assistance-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Per-disaster financial summary totals from NEMIS.
  name: OpenFEMA Web Disaster Summaries API
  slug: fema-web-disaster-summaries-api
artifact_total: 30
collections:
- collection_type: open
  name: OpenFEMA Catalog API
  slug: open-fema-catalog-api
- collection_type: open
  name: OpenFEMA Catalog Disaster Declarations API
  slug: open-fema-disaster-declarations-api
- collection_type: open
  name: OpenFEMA Catalog Hazard Mitigation API
  slug: open-fema-hazard-mitigation-api
- collection_type: open
  name: OpenFEMA Catalog IPAWS API
  slug: open-fema-ipaws-api
- collection_type: open
  name: OpenFEMA Catalog NFIP API
  slug: open-fema-nfip-api
- collection_type: open
  name: OpenFEMA Catalog Public Assistance API
  slug: open-fema-public-assistance-api
- collection_type: open
  name: OpenFEMA Catalog Web Disaster Summaries API
  slug: open-fema-web-disaster-summaries-api
- collection_type: open
  name: OpenFEMA API
  slug: open-fema
common:
- group: design
  href: https://artifacts.apis.io/fema/rules/fema-rules.yml
  title: ''
  type: Spectral
  url: rules/fema-rules.yml
- group: design
  href: https://artifacts.apis.io/fema/json-ld/fema-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fema-context.jsonld
- group: design
  href: https://artifacts.apis.io/fema/vocabulary/fema-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fema-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fema/data-model/fema-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fema-data-model.yml
- group: design
  href: https://artifacts.apis.io/fema/errors/fema-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fema-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fema/conformance/fema-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fema-conformance.yml
- group: other
  href: https://artifacts.apis.io/fema/hosts/fema-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fema-hosts.yml
- group: other
  href: https://artifacts.apis.io/fema/vendors/fema-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fema-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FEMA
- group: company
  title: ''
  type: Blog
  url: https://www.fema.gov/about/news-multimedia/blog
- group: other
  href: https://artifacts.apis.io/fema/capabilities/fema-capability-edges.yml
  title: OpenFEMA Business Capability Map
  type: CapabilityMap
  url: capabilities/fema-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fema/agentic-access/fema-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fema-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fema/security/fema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fema-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fema.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fema.gov/about/openfema/api
- group: operate
  href: https://artifacts.apis.io/fema/rate-limits/fema-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fema-rate-limits.yml
coverage:
  checked: '2026-12-09'
  detail: OpenFEMA provides HTML documentation but no published OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://www.fema.gov/about/openfema/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-03'
description: OpenFEMA is FEMA's open data platform, publishing free, public, machine-readable datasets on disaster declarations, public assistance grants, hazard mitigation projects, the National Flood Insurance Program (NFIP), and emergency alerting through a read-only RESTful API. The API uses OData-style query string parameters ($filter, $select, $top, $skip, $orderby) over individually versioned dataset endpoints, requires no API key or subscription, and returns JSON, CSV, or Parquet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fema.png
json_schemas:
- name: DisasterDeclarationsSummary
  property_count: 20
  slug: fema-disaster-declarations-summary
- name: FemaWebDisasterSummary
  property_count: 11
  slug: fema-fema-web-disaster-summary
- name: FimaNfipClaim
  property_count: 14
  slug: fema-fima-nfip-claim
- name: FimaNfipPolicy
  property_count: 15
  slug: fema-fima-nfip-policy
- name: HazardMitigationAssistanceProject
  property_count: 13
  slug: fema-hazard-mitigation-assistance-project
- name: IpawsArchivedAlert
  property_count: 11
  slug: fema-ipaws-archived-alert
- name: OpenFemaDataSetField
  property_count: 6
  slug: fema-open-fema-data-set-field
- name: OpenFemaDataSet
  property_count: 8
  slug: fema-open-fema-data-set
- name: OpenFemaEnvelope
  property_count: 1
  slug: fema-open-fema-envelope
- name: PublicAssistanceFundedProjectDetail
  property_count: 16
  slug: fema-public-assistance-funded-project-detail
jsonld:
- class_count: 10
  name: Fema Context
  property_count: 81
  slug: fema-context
layout: provider
modified: '2026-10-06'
name: OpenFEMA
nav: Providers
network: true
overview: 'OpenFEMA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Disaster Declarations API, Hazard Mitigation API, and 4 more. Tagged areas include Government, Open Data, Emergency Management, Disaster, and FEMA.


  The OpenFEMA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenFEMA''s developer surface includes engineering blog, documentation, and 14 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 5
  name: OpenFEMA Rate Limits
  slug: fema-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: OpenFEMA API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: fema-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.92
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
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
screenshot: https://apis.io/screenshots/fema/fema-2026-10-11T185531.png
security:
- kind: domain-security
  name: OpenFEMA Domain Security
  slug: fema-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fema
tags:
- Government
- Open Data
- Emergency Management
- Disaster
- FEMA
- Public Safety
- Disasters
- Emergencies
- Federal Government
- Flood Insurance
- Hazard Mitigation
website: https://www.fema.gov/
---
