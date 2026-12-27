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
  name: CreditUnions Agentic Access
  operation_count: 262
  slug: creditunions-fyi-agentic-access
  summary_line: 262 operations · 162 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from CreditUnions — 2 operation(s) for academy.
  name: CreditUnions Academy API
  slug: creditunions-fyi-academy-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from CreditUnions — 160 operation(s) for admin.
  name: CreditUnions Admin API
  slug: creditunions-fyi-admin-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from CreditUnions — 1 operation(s) for categories.
  name: CreditUnions Categories API
  slug: creditunions-fyi-categories-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from CreditUnions — 1 operation(s) for certificates.
  name: CreditUnions Certificates API
  slug: creditunions-fyi-certificates-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from CreditUnions — 2 operation(s) for listings.
  name: CreditUnions Listings API
  slug: creditunions-fyi-listings-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Places API from CreditUnions — 1 operation(s) for places.
  name: CreditUnions Places API
  slug: creditunions-fyi-places-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from CreditUnions — 1 operation(s) for product categories.
  name: CreditUnions Product Categories API
  slug: creditunions-fyi-product-categories-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Products API from CreditUnions — 2 operation(s) for products.
  name: CreditUnions Products API
  slug: creditunions-fyi-products-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from CreditUnions — 1 operation(s) for sources.
  name: CreditUnions Sources API
  slug: creditunions-fyi-sources-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from CreditUnions — 2 operation(s) for sponsor.
  name: CreditUnions Sponsor API
  slug: creditunions-fyi-sponsor-api
- baseURL: https://creditunions.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from CreditUnions — 1 operation(s) for stats.
  name: CreditUnions Stats API
  slug: creditunions-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/creditunions-fyi/capabilities/creditunions-fyi-capability-edges.yml
  title: CreditUnions Business Capability Map
  type: CapabilityMap
  url: capabilities/creditunions-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/creditunions-fyi/agentic-access/creditunions-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creditunions-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/creditunions-fyi/rules/creditunions-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/creditunions-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/creditunions-fyi/json-ld/creditunions-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creditunions-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/creditunions-fyi/vocabulary/creditunions-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creditunions-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creditunions-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creditunions-fyi/data-model/creditunions-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creditunions-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/creditunions-fyi/security/creditunions-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/creditunions-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/creditunions-fyi/errors/creditunions-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creditunions-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creditunions-fyi/conformance/creditunions-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creditunions-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/creditunions-fyi/llms/creditunions-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creditunions-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/creditunions-fyi/a2a/creditunions-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/creditunions-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/creditunions-fyi/well-known/creditunions-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/creditunions-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/creditunions-fyi/well-known/creditunions-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creditunions-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/creditunions-fyi/hosts/creditunions-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creditunions-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/creditunions-fyi/vendors/creditunions-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creditunions-fyi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://creditunions.fyi/support
- group: company
  title: ''
  type: Newsroom
  url: https://creditunions.fyi/news
- group: auth
  href: https://artifacts.apis.io/creditunions-fyi/security/creditunions-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/creditunions-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/creditunions-fyi/security/creditunions-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creditunions-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creditunions.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://creditunions.fyi/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creditunions.fyi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creditunions.fyi/terms
- group: company
  title: ''
  type: About
  url: https://creditunions.fyi/about
- group: docs
  title: ''
  type: APIReference
  url: https://creditunions.fyi/api/v1/openapi.json
created: '2026-11-16'
description: CreditUnions is a public directory of federally insured credit unions in the United States. It provides searchable listings with details such as charter numbers, assets, member counts, and locations, sourced from NCUA data and manually curated. The site offers free read‑only API access without authentication, delivering data for developers and analysts.
image: https://creditunions.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: creditunions-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: creditunions-fyi-course-detail
- name: Course
  property_count: 13
  slug: creditunions-fyi-course
- name: ListingItem
  property_count: 15
  slug: creditunions-fyi-listing-item
- name: Listing
  property_count: 27
  slug: creditunions-fyi-listing
- name: Product
  property_count: 20
  slug: creditunions-fyi-product
jsonld:
- class_count: 14
  name: Creditunions Fyi Context
  property_count: 85
  slug: creditunions-fyi-context
layout: provider
modified: '2026-11-16'
name: CreditUnions
nav: Providers
network: true
overview: 'CreditUnions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Credit Union, Membership eligibility, and NCUA data.


  The CreditUnions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CreditUnions'' developer surface includes support, documentation, API reference, and 23 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: CreditUnions API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: creditunions-fyi-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 20.4
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.01
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 22.7
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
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
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: domain-security
  name: CreditUnions Domain Security
  slug: creditunions-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CreditUnions Vulnerability Disclosure
  slug: creditunions-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: creditunions-fyi-fetch-listings
  slug: creditunions-fyi-fetch-listings
  url: https://artifacts.apis.io/creditunions-fyi/skills/creditunions-fyi-fetch-listings.md
slug: creditunions-fyi
tags:
- Credit Union
- Membership eligibility
- NCUA data
website: https://creditunions.fyi
---
