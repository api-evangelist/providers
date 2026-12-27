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
- acting_count: 340
  human_in_the_loop: 40
  name: Septics Agentic Access
  operation_count: 548
  slug: septics-fyi-agentic-access
  summary_line: 548 operations · 340 acting · 40 human-in-the-loop
api_count: 1
apis:
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from Septics — 2 operation(s) for academy.
  name: Septics Academy API
  slug: septics-fyi-academy-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from Septics — 166 operation(s) for admin.
  name: Septics Admin API
  slug: septics-fyi-admin-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from Septics — 1 operation(s) for categories.
  name: Septics Categories API
  slug: septics-fyi-categories-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from Septics — 1 operation(s) for certificates.
  name: Septics Certificates API
  slug: septics-fyi-certificates-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Septics — 2 operation(s) for listings.
  name: Septics Listings API
  slug: septics-fyi-listings-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Places API from Septics — 1 operation(s) for places.
  name: Septics Places API
  slug: septics-fyi-places-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from Septics — 1 operation(s) for product categories.
  name: Septics Product Categories API
  slug: septics-fyi-product-categories-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Products API from Septics — 2 operation(s) for products.
  name: Septics Products API
  slug: septics-fyi-products-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from Septics — 1 operation(s) for sources.
  name: Septics Sources API
  slug: septics-fyi-sources-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from Septics — 2 operation(s) for sponsor.
  name: Septics Sponsor API
  slug: septics-fyi-sponsor-api
- baseURL: https://septics.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from Septics — 1 operation(s) for stats.
  name: Septics Stats API
  slug: septics-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/septics-fyi/capabilities/septics-fyi-capability-edges.yml
  title: Septics Business Capability Map
  type: CapabilityMap
  url: capabilities/septics-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/septics-fyi/agentic-access/septics-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/septics-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/septics-fyi/rules/septics-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/septics-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/septics-fyi/json-ld/septics-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/septics-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/septics-fyi/vocabulary/septics-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/septics-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/septics-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/septics-fyi/data-model/septics-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/septics-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/septics-fyi/security/septics-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/septics-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/septics-fyi/errors/septics-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/septics-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/septics-fyi/conformance/septics-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/septics-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/septics-fyi/llms/septics-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/septics-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/septics-fyi/a2a/septics-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/septics-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/septics-fyi/well-known/septics-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/septics-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/septics-fyi/well-known/septics-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/septics-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/septics-fyi/hosts/septics-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/septics-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/septics-fyi/vendors/septics-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/septics-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://septics.fyi/terms
- group: operate
  title: ''
  type: Support
  url: https://septics.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://septics.fyi/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://septics.fyi/news
- group: auth
  href: https://artifacts.apis.io/septics-fyi/security/septics-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/septics-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/septics-fyi/security/septics-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/septics-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://septics.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://septics.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://septics.fyi/api/v1/openapi.json
created: '2026-11-16'
description: Septics provides a directory and matching service for septic pumping, inspection, and repair companies across North America. Users can submit service requests, browse listings by location, and access guides on septic system maintenance. The platform aggregates service providers, offering searchable filters by country, region, city, and category, and supplies detailed guides and PDFs on septic system care.
image: https://septics.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: septics-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: septics-fyi-course-detail
- name: Course
  property_count: 13
  slug: septics-fyi-course
- name: ListingItem
  property_count: 15
  slug: septics-fyi-listing-item
- name: Listing
  property_count: 27
  slug: septics-fyi-listing
- name: Product
  property_count: 20
  slug: septics-fyi-product
jsonld:
- class_count: 14
  name: Septics Fyi Context
  property_count: 85
  slug: septics-fyi-context
layout: provider
modified: '2026-11-16'
name: Septics
nav: Providers
network: true
overview: 'Septics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Septic Installation, Septic Inspection, Septic Pumping, Septic Repair, and Aerobic System Maintenance.


  The Septics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Septics'' developer surface includes support, documentation, API reference, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Septics API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: septics-fyi-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.5
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 22.7
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: domain-security
  name: Septics Domain Security
  slug: septics-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Septics Vulnerability Disclosure
  slug: septics-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: septics-fyi-list-products
  slug: septics-fyi-list-products
  url: https://artifacts.apis.io/septics-fyi/skills/septics-fyi-list-products.md
slug: septics-fyi
tags:
- Septic Installation
- Septic Inspection
- Septic Pumping
- Septic Repair
- Aerobic System Maintenance
- Onsite Wastewater
website: https://septics.fyi
---
