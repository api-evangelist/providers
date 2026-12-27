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
    agent_skills: platform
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
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 162
  human_in_the_loop: 20
  name: Arborists Agentic Access
  operation_count: 262
  slug: arborists-fyi-agentic-access
  summary_line: 262 operations · 162 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from Arborists — 2 operation(s) for academy.
  name: Arborists Academy API
  slug: arborists-fyi-academy-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from Arborists — 160 operation(s) for admin.
  name: Arborists Admin API
  slug: arborists-fyi-admin-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from Arborists — 1 operation(s) for categories.
  name: Arborists Categories API
  slug: arborists-fyi-categories-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from Arborists — 1 operation(s) for certificates.
  name: Arborists Certificates API
  slug: arborists-fyi-certificates-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Arborists — 2 operation(s) for listings.
  name: Arborists Listings API
  slug: arborists-fyi-listings-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Places API from Arborists — 1 operation(s) for places.
  name: Arborists Places API
  slug: arborists-fyi-places-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from Arborists — 1 operation(s) for product categories.
  name: Arborists Product Categories API
  slug: arborists-fyi-product-categories-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Products API from Arborists — 2 operation(s) for products.
  name: Arborists Products API
  slug: arborists-fyi-products-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from Arborists — 1 operation(s) for sources.
  name: Arborists Sources API
  slug: arborists-fyi-sources-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from Arborists — 2 operation(s) for sponsor.
  name: Arborists Sponsor API
  slug: arborists-fyi-sponsor-api
- baseURL: https://arborists.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from Arborists — 1 operation(s) for stats.
  name: Arborists Stats API
  slug: arborists-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/arborists-fyi/capabilities/arborists-fyi-capability-edges.yml
  title: Arborists Business Capability Map
  type: CapabilityMap
  url: capabilities/arborists-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/arborists-fyi/agentic-access/arborists-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arborists-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/arborists-fyi/rules/arborists-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/arborists-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/arborists-fyi/json-ld/arborists-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arborists-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/arborists-fyi/vocabulary/arborists-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arborists-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arborists-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arborists-fyi/data-model/arborists-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arborists-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/arborists-fyi/security/arborists-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/arborists-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/arborists-fyi/errors/arborists-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arborists-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arborists-fyi/conformance/arborists-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arborists-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arborists-fyi/llms/arborists-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arborists-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/arborists-fyi/a2a/arborists-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arborists-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/arborists-fyi/well-known/arborists-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arborists-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/arborists-fyi/well-known/arborists-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arborists-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/arborists-fyi/hosts/arborists-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arborists-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/arborists-fyi/vendors/arborists-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arborists-fyi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://arborists.fyi/news
- group: auth
  href: https://artifacts.apis.io/arborists-fyi/security/arborists-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arborists-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arborists-fyi/security/arborists-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arborists-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arborists.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://arborists.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://arborists.fyi/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://arborists.fyi/developers
- group: operate
  title: ''
  type: Support
  url: https://arborists.fyi/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arborists.fyi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arborists.fyi/terms
created: '2026-11-16'
description: Arborists operates a directory and API for locating tree care companies and arborist services across the United States, United Kingdom, and Canada. The platform aggregates listings, provides detailed guides on tree care, permits, and safety, and offers a free, read‑only API that returns JSON data about these listings. The service emphasizes open access without authentication, supporting developers to integrate arborist data into their applications.
image: https://arborists.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: arborists-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: arborists-fyi-course-detail
- name: Course
  property_count: 13
  slug: arborists-fyi-course
- name: ListingItem
  property_count: 15
  slug: arborists-fyi-listing-item
- name: Listing
  property_count: 27
  slug: arborists-fyi-listing
- name: Product
  property_count: 20
  slug: arborists-fyi-product
jsonld:
- class_count: 14
  name: Arborists Fyi Context
  property_count: 85
  slug: arborists-fyi-context
layout: provider
modified: '2026-11-16'
name: Arborists
nav: Providers
network: true
overview: 'Arborists publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Directory, Tree Care, Arborist Listings, Tree Services, and Guides.


  The Arborists catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arborists'' developer surface includes documentation, API reference, getting-started guide, support, and 22 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Arborists API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: arborists-fyi-rules
score:
  band: developing
  composite: 47.1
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
    base: 39.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 34.3
    discoverability: 85.7
    operational_transparency: 9.5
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
      marker_coverage: 100.0
      total: 11
    mcp: unknown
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
screenshot: https://apis.io/screenshots/arborists-fyi/arborists-fyi-2026-12-08T192723.png
security:
- kind: domain-security
  name: Arborists Domain Security
  slug: arborists-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arborists Vulnerability Disclosure
  slug: arborists-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: arborists-fyi-product-detail
  slug: arborists-fyi-product-detail
  url: https://artifacts.apis.io/arborists-fyi/skills/arborists-fyi-product-detail.md
slug: arborists-fyi
tags:
- Directory
- Tree Care
- Arborist Listings
- Tree Services
- Guides
website: https://arborists.fyi
---
