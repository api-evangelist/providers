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
  name: Abatement Agentic Access
  operation_count: 262
  slug: abatement-fyi-agentic-access
  summary_line: 262 operations · 162 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from Abatement — 2 operation(s) for academy.
  name: Abatement Academy API
  slug: abatement-fyi-academy-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from Abatement — 160 operation(s) for admin.
  name: Abatement Admin API
  slug: abatement-fyi-admin-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from Abatement — 1 operation(s) for categories.
  name: Abatement Categories API
  slug: abatement-fyi-categories-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from Abatement — 1 operation(s) for certificates.
  name: Abatement Certificates API
  slug: abatement-fyi-certificates-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Abatement — 2 operation(s) for listings.
  name: Abatement Listings API
  slug: abatement-fyi-listings-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Places API from Abatement — 1 operation(s) for places.
  name: Abatement Places API
  slug: abatement-fyi-places-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from Abatement — 1 operation(s) for product categories.
  name: Abatement Product Categories API
  slug: abatement-fyi-product-categories-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Products API from Abatement — 2 operation(s) for products.
  name: Abatement Products API
  slug: abatement-fyi-products-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from Abatement — 1 operation(s) for sources.
  name: Abatement Sources API
  slug: abatement-fyi-sources-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from Abatement — 2 operation(s) for sponsor.
  name: Abatement Sponsor API
  slug: abatement-fyi-sponsor-api
- baseURL: https://abatement.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from Abatement — 1 operation(s) for stats.
  name: Abatement Stats API
  slug: abatement-fyi-stats-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/abatement-fyi/agentic-access/abatement-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abatement-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/abatement-fyi/rules/abatement-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/abatement-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/abatement-fyi/json-ld/abatement-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abatement-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/abatement-fyi/vocabulary/abatement-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abatement-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/abatement-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/abatement-fyi/data-model/abatement-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abatement-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/abatement-fyi/security/abatement-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/abatement-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/abatement-fyi/errors/abatement-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abatement-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abatement-fyi/conformance/abatement-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abatement-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abatement-fyi/llms/abatement-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abatement-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/abatement-fyi/a2a/abatement-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/abatement-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/abatement-fyi/well-known/abatement-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/abatement-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/abatement-fyi/well-known/abatement-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abatement-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/abatement-fyi/hosts/abatement-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abatement-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/abatement-fyi/vendors/abatement-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abatement-fyi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://abatement.fyi/news
- group: auth
  href: https://artifacts.apis.io/abatement-fyi/security/abatement-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abatement-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abatement-fyi/security/abatement-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abatement-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abatement.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://abatement.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://abatement.fyi/developers
- group: operate
  title: ''
  type: Support
  url: https://abatement.fyi/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abatement.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abatement.fyi/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://abatement.fyi/sponsor
created: '2026-11-16'
description: Abatement operates a marketplace connecting homeowners and businesses with certified asbestos and lead abatement contractors across the United States and Canada. The platform allows users to submit project details, receive matched contractor offers, and access resources such as guides, tools, and educational content to ensure safe and compliant removal of hazardous materials. By aggregating listings and providing verification of contractor credentials, Abatement aims to streamline the abatement process and promote public health and safety.
image: https://abatement.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: abatement-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: abatement-fyi-course-detail
- name: Course
  property_count: 13
  slug: abatement-fyi-course
- name: ListingItem
  property_count: 15
  slug: abatement-fyi-listing-item
- name: Listing
  property_count: 27
  slug: abatement-fyi-listing
- name: Product
  property_count: 20
  slug: abatement-fyi-product
jsonld:
- class_count: 14
  name: Abatement Fyi Context
  property_count: 85
  slug: abatement-fyi-context
layout: provider
modified: '2026-11-16'
name: Abatement
nav: Providers
network: true
overview: 'Abatement publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Company, Marketplace, Asbestos, Leads, and Contractor.


  The Abatement catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Abatement''s developer surface includes documentation, API reference, support, pricing, and 21 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Abatement API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: abatement-fyi-rules
score:
  band: developing
  composite: 45.1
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
    base: 38.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.15
  coverage:
    artifact_dirs: 19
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
    developer_ergonomics: 22.7
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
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
screenshot: https://apis.io/screenshots/abatement-fyi/abatement-fyi-2026-12-08T090811.png
security:
- kind: domain-security
  name: Abatement Domain Security
  slug: abatement-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Abatement Vulnerability Disclosure
  slug: abatement-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: abatement-fyi-untagged-listings
  slug: abatement-fyi-untagged-listings
  url: https://artifacts.apis.io/abatement-fyi/skills/abatement-fyi-untagged-listings.md
slug: abatement-fyi
tags:
- Company
- Marketplace
- Asbestos
- Leads
- Contractor
website: https://abatement.fyi
---
