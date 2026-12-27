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
  name: Exterminator Agentic Access
  operation_count: 262
  slug: exterminator-fyi-agentic-access
  summary_line: 262 operations · 162 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from Exterminator — 2 operation(s) for academy.
  name: Exterminator Academy API
  slug: exterminator-fyi-academy-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from Exterminator — 160 operation(s) for admin.
  name: Exterminator Admin API
  slug: exterminator-fyi-admin-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from Exterminator — 1 operation(s) for categories.
  name: Exterminator Categories API
  slug: exterminator-fyi-categories-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from Exterminator — 1 operation(s) for certificates.
  name: Exterminator Certificates API
  slug: exterminator-fyi-certificates-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Exterminator — 2 operation(s) for listings.
  name: Exterminator Listings API
  slug: exterminator-fyi-listings-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Places API from Exterminator — 1 operation(s) for places.
  name: Exterminator Places API
  slug: exterminator-fyi-places-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from Exterminator — 1 operation(s) for product categories.
  name: Exterminator Product Categories API
  slug: exterminator-fyi-product-categories-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Products API from Exterminator — 2 operation(s) for products.
  name: Exterminator Products API
  slug: exterminator-fyi-products-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from Exterminator — 1 operation(s) for sources.
  name: Exterminator Sources API
  slug: exterminator-fyi-sources-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from Exterminator — 2 operation(s) for sponsor.
  name: Exterminator Sponsor API
  slug: exterminator-fyi-sponsor-api
- baseURL: https://exterminator.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from Exterminator — 1 operation(s) for stats.
  name: Exterminator Stats API
  slug: exterminator-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/exterminator-fyi/capabilities/exterminator-fyi-capability-edges.yml
  title: Exterminator Business Capability Map
  type: CapabilityMap
  url: capabilities/exterminator-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exterminator-fyi/agentic-access/exterminator-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exterminator-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/exterminator-fyi/rules/exterminator-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/exterminator-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/exterminator-fyi/json-ld/exterminator-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exterminator-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/exterminator-fyi/vocabulary/exterminator-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exterminator-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exterminator-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exterminator-fyi/data-model/exterminator-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exterminator-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/exterminator-fyi/security/exterminator-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/exterminator-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/exterminator-fyi/errors/exterminator-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exterminator-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exterminator-fyi/conformance/exterminator-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exterminator-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exterminator-fyi/llms/exterminator-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exterminator-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/exterminator-fyi/a2a/exterminator-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/exterminator-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/exterminator-fyi/well-known/exterminator-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exterminator-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/exterminator-fyi/well-known/exterminator-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exterminator-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/exterminator-fyi/hosts/exterminator-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exterminator-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/exterminator-fyi/vendors/exterminator-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exterminator-fyi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://exterminator.fyi/news
- group: auth
  href: https://artifacts.apis.io/exterminator-fyi/security/exterminator-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exterminator-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exterminator-fyi/security/exterminator-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exterminator-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exterminator.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://exterminator.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://exterminator.fyi/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://exterminator.fyi/developers
- group: operate
  title: ''
  type: Support
  url: https://exterminator.fyi/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exterminator.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exterminator.fyi/privacy
created: '2026-11-16'
description: Exterminator provides a platform that connects users with local pest control services across North America. The site lets customers request quotes, view licensed providers, and access guides on pest management, including bed‑bug treatment, integrated pest management, and licensing information by state. It offers a free, no‑key API for reading listings of pest control companies, their locations, and service details, while admin routes require authentication. The service emphasizes transparent pricing, licensing verification, and educational resources for both consumers and professionals.
image: https://exterminator.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: exterminator-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: exterminator-fyi-course-detail
- name: Course
  property_count: 13
  slug: exterminator-fyi-course
- name: ListingItem
  property_count: 15
  slug: exterminator-fyi-listing-item
- name: Listing
  property_count: 27
  slug: exterminator-fyi-listing
- name: Product
  property_count: 20
  slug: exterminator-fyi-product
jsonld:
- class_count: 14
  name: Exterminator Fyi Context
  property_count: 85
  slug: exterminator-fyi-context
layout: provider
modified: '2026-11-16'
name: Exterminator
nav: Providers
network: true
overview: 'Exterminator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Company, Pest Control, Marketplace, and North America.


  The Exterminator catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Exterminator''s developer surface includes documentation, API reference, getting-started guide, support, and 22 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Exterminator API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: exterminator-fyi-rules
score:
  band: developing
  composite: 44.9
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
    base: 37.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.88
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 34.3
    discoverability: 76.8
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
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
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
security:
- kind: domain-security
  name: Exterminator Domain Security
  slug: exterminator-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Exterminator Vulnerability Disclosure
  slug: exterminator-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: exterminator-fyi-fetch-listings
  slug: exterminator-fyi-fetch-listings
  url: https://artifacts.apis.io/exterminator-fyi/skills/exterminator-fyi-fetch-listings.md
slug: exterminator-fyi
tags:
- Company
- Pest Control
- Marketplace
- North America
website: https://exterminator.fyi
---
