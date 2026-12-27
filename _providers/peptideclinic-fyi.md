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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 162
  human_in_the_loop: 20
  name: PeptideClinic Agentic Access
  operation_count: 262
  slug: peptideclinic-fyi-agentic-access
  summary_line: 262 operations · 162 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from PeptideClinic — 2 operation(s) for academy.
  name: PeptideClinic Academy API
  slug: peptideclinic-fyi-academy-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from PeptideClinic — 160 operation(s) for admin.
  name: PeptideClinic Admin API
  slug: peptideclinic-fyi-admin-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from PeptideClinic — 1 operation(s) for categories.
  name: PeptideClinic Categories API
  slug: peptideclinic-fyi-categories-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from PeptideClinic — 1 operation(s) for certificates.
  name: PeptideClinic Certificates API
  slug: peptideclinic-fyi-certificates-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from PeptideClinic — 2 operation(s) for listings.
  name: PeptideClinic Listings API
  slug: peptideclinic-fyi-listings-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Places API from PeptideClinic — 1 operation(s) for places.
  name: PeptideClinic Places API
  slug: peptideclinic-fyi-places-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from PeptideClinic — 1 operation(s) for product categories.
  name: PeptideClinic Product Categories API
  slug: peptideclinic-fyi-product-categories-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Products API from PeptideClinic — 2 operation(s) for products.
  name: PeptideClinic Products API
  slug: peptideclinic-fyi-products-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from PeptideClinic — 1 operation(s) for sources.
  name: PeptideClinic Sources API
  slug: peptideclinic-fyi-sources-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from PeptideClinic — 2 operation(s) for sponsor.
  name: PeptideClinic Sponsor API
  slug: peptideclinic-fyi-sponsor-api
- baseURL: https://peptideclinic.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from PeptideClinic — 1 operation(s) for stats.
  name: PeptideClinic Stats API
  slug: peptideclinic-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/peptideclinic-fyi/capabilities/peptideclinic-fyi-capability-edges.yml
  title: PeptideClinic Business Capability Map
  type: CapabilityMap
  url: capabilities/peptideclinic-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/peptideclinic-fyi/agentic-access/peptideclinic-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peptideclinic-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peptideclinic-fyi/rules/peptideclinic-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/peptideclinic-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/peptideclinic-fyi/json-ld/peptideclinic-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peptideclinic-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/peptideclinic-fyi/vocabulary/peptideclinic-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peptideclinic-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peptideclinic-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peptideclinic-fyi/data-model/peptideclinic-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peptideclinic-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/peptideclinic-fyi/security/peptideclinic-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/peptideclinic-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/peptideclinic-fyi/errors/peptideclinic-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peptideclinic-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peptideclinic-fyi/conformance/peptideclinic-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peptideclinic-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peptideclinic-fyi/llms/peptideclinic-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peptideclinic-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/peptideclinic-fyi/a2a/peptideclinic-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/peptideclinic-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/peptideclinic-fyi/well-known/peptideclinic-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peptideclinic-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/peptideclinic-fyi/well-known/peptideclinic-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peptideclinic-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/peptideclinic-fyi/hosts/peptideclinic-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peptideclinic-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/peptideclinic-fyi/vendors/peptideclinic-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peptideclinic-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peptideclinic.fyi/terms
- group: operate
  title: ''
  type: Support
  url: https://peptideclinic.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peptideclinic.fyi/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://peptideclinic.fyi/news
- group: auth
  href: https://artifacts.apis.io/peptideclinic-fyi/security/peptideclinic-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peptideclinic-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peptideclinic-fyi/security/peptideclinic-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peptideclinic-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peptideclinic.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://peptideclinic.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://peptideclinic.fyi/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://peptideclinic.fyi/guides/how-to-compare-peptide-providers
- group: commercial
  title: ''
  type: Pricing
  url: https://peptideclinic.fyi/guides/common-mistakes-peptide-clinic
created: '2026-11-16'
description: PeptideClinic operates a public directory of peptide therapy providers across the United States, listing clinics, clinicians, and compounding pharmacies with licensing information, service details, and pricing. The site aggregates data from state medical boards, FDA registers, and other public sources, offering searchable listings by state, city, and provider type. It provides guides, tools, and regulatory resources to help users verify clinic credentials and understand peptide therapy regulations.
image: https://peptideclinic.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: peptideclinic-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: peptideclinic-fyi-course-detail
- name: Course
  property_count: 13
  slug: peptideclinic-fyi-course
- name: ListingItem
  property_count: 15
  slug: peptideclinic-fyi-listing-item
- name: Listing
  property_count: 27
  slug: peptideclinic-fyi-listing
- name: Product
  property_count: 20
  slug: peptideclinic-fyi-product
jsonld:
- class_count: 14
  name: Peptideclinic Fyi Context
  property_count: 85
  slug: peptideclinic-fyi-context
layout: provider
modified: '2026-11-16'
name: PeptideClinic
nav: Providers
network: true
overview: 'PeptideClinic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Company, Directory, Healthcare, Peptide Therapy, and US.


  The PeptideClinic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PeptideClinic''s developer surface includes support, documentation, API reference, getting-started guide, pricing, and 22 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PeptideClinic API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: peptideclinic-fyi-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 40.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.14
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 34.3
    discoverability: 85.7
    operational_transparency: 9.5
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
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: domain-security
  name: PeptideClinic Domain Security
  slug: peptideclinic-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PeptideClinic Vulnerability Disclosure
  slug: peptideclinic-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: peptideclinic-fyi-fetch-listings
  slug: peptideclinic-fyi-fetch-listings
  url: https://artifacts.apis.io/peptideclinic-fyi/skills/peptideclinic-fyi-fetch-listings.md
slug: peptideclinic-fyi
tags:
- Company
- Directory
- Healthcare
- Peptide Therapy
- US
website: https://peptideclinic.fyi
---
