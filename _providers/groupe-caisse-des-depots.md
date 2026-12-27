---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Groupe Caisse des Dépôts Agentic Access
  operation_count: 16
  slug: groupe-caisse-des-depots-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://opendata.caissedesdepots.fr/api/explore/v2.1
  baseurl_source: declared
  description: API to enumerate datasets
  name: Groupe Caisse des Dépôts Catalog API
  slug: groupe-caisse-des-depots-catalog-api
- baseURL: https://opendata.caissedesdepots.fr/api/explore/v2.1
  baseurl_source: declared
  description: API to work on records
  name: Groupe Caisse des Dépôts Dataset API
  slug: groupe-caisse-des-depots-dataset-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/groupe-caisse-des-depots/capabilities/groupe-caisse-des-depots-capability-edges.yml
  title: Groupe Caisse des Dépôts Business Capability Map
  type: CapabilityMap
  url: capabilities/groupe-caisse-des-depots-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/groupe-caisse-des-depots/agentic-access/groupe-caisse-des-depots-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groupe-caisse-des-depots-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/groupe-caisse-des-depots/rate-limits/groupe-caisse-des-depots-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groupe-caisse-des-depots-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/groupe-caisse-des-depots/rules/groupe-caisse-des-depots-rules.yml
  title: ''
  type: Spectral
  url: rules/groupe-caisse-des-depots-rules.yml
- group: design
  href: https://artifacts.apis.io/groupe-caisse-des-depots/json-ld/groupe-caisse-des-depots-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groupe-caisse-des-depots-context.jsonld
- group: design
  href: https://artifacts.apis.io/groupe-caisse-des-depots/vocabulary/groupe-caisse-des-depots-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groupe-caisse-des-depots-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/groupe-caisse-des-depots/data-model/groupe-caisse-des-depots-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groupe-caisse-des-depots-data-model.yml
- group: design
  href: https://artifacts.apis.io/groupe-caisse-des-depots/conventions/groupe-caisse-des-depots-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groupe-caisse-des-depots-conventions.yml
- group: design
  href: https://artifacts.apis.io/groupe-caisse-des-depots/errors/groupe-caisse-des-depots-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groupe-caisse-des-depots-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groupe-caisse-des-depots/conformance/groupe-caisse-des-depots-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groupe-caisse-des-depots-conformance.yml
- group: auth
  href: https://artifacts.apis.io/groupe-caisse-des-depots/well-known/groupe-caisse-des-depots-opendata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/groupe-caisse-des-depots-opendata-security.txt
- group: agent
  href: https://artifacts.apis.io/groupe-caisse-des-depots/well-known/groupe-caisse-des-depots-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groupe-caisse-des-depots-well-known.yml
- group: other
  href: https://artifacts.apis.io/groupe-caisse-des-depots/hosts/groupe-caisse-des-depots-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groupe-caisse-des-depots-hosts.yml
- group: other
  href: https://artifacts.apis.io/groupe-caisse-des-depots/vendors/groupe-caisse-des-depots-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groupe-caisse-des-depots-vendors.yml
- group: auth
  href: https://artifacts.apis.io/groupe-caisse-des-depots/authentication/groupe-caisse-des-depots-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groupe-caisse-des-depots-authentication.yml
- group: auth
  href: https://artifacts.apis.io/groupe-caisse-des-depots/security/groupe-caisse-des-depots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupe-caisse-des-depots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.caissedesdepots.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.caissedesdepots.fr/eclairage/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caissedesdepots.fr/donnees-personnelles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caissedesdepots.fr/mentions-legales
- group: start
  title: ''
  type: Portal
  url: https://opendata.caissedesdepots.fr/
created: '2026-11-24'
description: Groupe Caisse des Dépôts (Caisse des Dépôts et Consignations) is a French public financial institution that serves the general interest and economic development, managing regulated savings, pension funds, consignments and long-term investment for the State and local authorities. It publishes an open data portal at opendata.caissedesdepots.fr, hosted on the Opendatasoft (Huwise) platform, exposing its datasets through the public Explore API v2.1.
json_schemas:
- name: attachment
  property_count: 2
  slug: groupe-caisse-des-depots-attachment
- name: dataset
  property_count: 9
  slug: groupe-caisse-des-depots-dataset
- name: datasets
  property_count: 3
  slug: groupe-caisse-des-depots-datasets
- name: links
  property_count: 2
  slug: groupe-caisse-des-depots-links
- name: record
  property_count: 4
  slug: groupe-caisse-des-depots-record
- name: records
  property_count: 3
  slug: groupe-caisse-des-depots-records
jsonld:
- class_count: 9
  name: Groupe Caisse Des Depots Context
  property_count: 21
  slug: groupe-caisse-des-depots-context
layout: provider
modified: '2026-11-24'
name: Groupe Caisse des Dépôts
nav: Providers
network: true
overview: 'Groupe Caisse des Dépôts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catalog API and Dataset API. Tagged areas include Company, Public Sector, Financial Services, Open Data, and France.


  The Groupe Caisse des Dépôts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Groupe Caisse des Dépôts'' developer surface includes authentication, engineering blog, developer portal, and 18 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 1
  name: Groupe Caisse des Dépôts Rate Limits
  slug: groupe-caisse-des-depots-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Groupe Caisse des Dépôts API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 2
  slug: groupe-caisse-des-depots-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.3
      score: 26.5
      weight: 0.15
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/groupe-caisse-des-depots/groupe-caisse-des-depots-2026-12-08T213420.png
security:
- kind: authentication
  name: Groupe Caisse des Dépôts Authentication
  slug: groupe-caisse-des-depots-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Groupe Caisse des Dépôts Domain Security
  slug: groupe-caisse-des-depots-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: groupe-caisse-des-depots
tags:
- Company
- Public Sector
- Financial Services
- Open Data
- France
- Government
website: https://www.caissedesdepots.fr/
---
