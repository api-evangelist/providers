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
  name: PrivateDock Agentic Access
  operation_count: 262
  slug: privatedock-fyi-agentic-access
  summary_line: 262 operations · 162 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from PrivateDock — 2 operation(s) for academy.
  name: PrivateDock Academy API
  slug: privatedock-fyi-academy-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from PrivateDock — 160 operation(s) for admin.
  name: PrivateDock Admin API
  slug: privatedock-fyi-admin-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from PrivateDock — 1 operation(s) for categories.
  name: PrivateDock Categories API
  slug: privatedock-fyi-categories-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from PrivateDock — 1 operation(s) for certificates.
  name: PrivateDock Certificates API
  slug: privatedock-fyi-certificates-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from PrivateDock — 2 operation(s) for listings.
  name: PrivateDock Listings API
  slug: privatedock-fyi-listings-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Places API from PrivateDock — 1 operation(s) for places.
  name: PrivateDock Places API
  slug: privatedock-fyi-places-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from PrivateDock — 1 operation(s) for product categories.
  name: PrivateDock Product Categories API
  slug: privatedock-fyi-product-categories-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Products API from PrivateDock — 2 operation(s) for products.
  name: PrivateDock Products API
  slug: privatedock-fyi-products-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from PrivateDock — 1 operation(s) for sources.
  name: PrivateDock Sources API
  slug: privatedock-fyi-sources-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from PrivateDock — 2 operation(s) for sponsor.
  name: PrivateDock Sponsor API
  slug: privatedock-fyi-sponsor-api
- baseURL: https://privatedock.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from PrivateDock — 1 operation(s) for stats.
  name: PrivateDock Stats API
  slug: privatedock-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/privatedock-fyi/capabilities/privatedock-fyi-capability-edges.yml
  title: PrivateDock Business Capability Map
  type: CapabilityMap
  url: capabilities/privatedock-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/privatedock-fyi/agentic-access/privatedock-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/privatedock-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/privatedock-fyi/rules/privatedock-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/privatedock-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/privatedock-fyi/json-ld/privatedock-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/privatedock-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/privatedock-fyi/vocabulary/privatedock-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/privatedock-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/privatedock-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/privatedock-fyi/data-model/privatedock-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/privatedock-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/privatedock-fyi/security/privatedock-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/privatedock-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/privatedock-fyi/errors/privatedock-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/privatedock-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/privatedock-fyi/conformance/privatedock-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/privatedock-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/privatedock-fyi/llms/privatedock-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/privatedock-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/privatedock-fyi/a2a/privatedock-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/privatedock-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/privatedock-fyi/well-known/privatedock-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/privatedock-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/privatedock-fyi/well-known/privatedock-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/privatedock-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/privatedock-fyi/hosts/privatedock-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/privatedock-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/privatedock-fyi/vendors/privatedock-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/privatedock-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://privatedock.fyi/terms
- group: operate
  title: ''
  type: Support
  url: https://privatedock.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privatedock.fyi/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://privatedock.fyi/news
- group: auth
  href: https://artifacts.apis.io/privatedock-fyi/security/privatedock-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/privatedock-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/privatedock-fyi/security/privatedock-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privatedock-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://privatedock.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://privatedock.fyi/developers
created: '2026-11-16'
description: PrivateDock provides a marketplace platform connecting marine contractors, dock builders, and boat lift providers with customers seeking shoreline construction services. Users can search listings by location, type, and specifications, compare business details, and request quotes. The site aggregates data from various marine businesses across the United States, offering guides, pricing information, and a streamlined process to match project needs with qualified contractors.
image: https://privatedock.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: privatedock-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: privatedock-fyi-course-detail
- name: Course
  property_count: 13
  slug: privatedock-fyi-course
- name: ListingItem
  property_count: 15
  slug: privatedock-fyi-listing-item
- name: Listing
  property_count: 27
  slug: privatedock-fyi-listing
- name: Product
  property_count: 20
  slug: privatedock-fyi-product
jsonld:
- class_count: 14
  name: Privatedock Fyi Context
  property_count: 85
  slug: privatedock-fyi-context
layout: provider
modified: '2026-11-16'
name: PrivateDock
nav: Providers
network: true
overview: 'PrivateDock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Company, Marine, Marketplace, Contractors, and Dockbuilding.


  The PrivateDock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PrivateDock''s developer surface includes support, documentation, and 22 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PrivateDock API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: privatedock-fyi-rules
score:
  band: developing
  composite: 42.0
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
    base: 34.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.05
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
    contract_quality: 63.8
    developer_ergonomics: 15.7
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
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
  name: PrivateDock Domain Security
  slug: privatedock-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PrivateDock Vulnerability Disclosure
  slug: privatedock-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: privatedock-fyi-fetch-product-details
  slug: privatedock-fyi-fetch-product-details
  url: https://artifacts.apis.io/privatedock-fyi/skills/privatedock-fyi-fetch-product-details.md
slug: privatedock-fyi
tags:
- Company
- Marine
- Marketplace
- Contractors
- Dockbuilding
website: https://privatedock.fyi
---
