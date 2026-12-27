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
  name: Boiler Pros Agentic Access
  operation_count: 262
  slug: boilerpros-fyi-agentic-access
  summary_line: 262 operations · 162 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from Boiler Pros — 2 operation(s) for academy.
  name: Boiler Pros Academy API
  slug: boilerpros-fyi-academy-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from Boiler Pros — 160 operation(s) for admin.
  name: Boiler Pros Admin API
  slug: boilerpros-fyi-admin-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from Boiler Pros — 1 operation(s) for categories.
  name: Boiler Pros Categories API
  slug: boilerpros-fyi-categories-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from Boiler Pros — 1 operation(s) for certificates.
  name: Boiler Pros Certificates API
  slug: boilerpros-fyi-certificates-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Boiler Pros — 2 operation(s) for listings.
  name: Boiler Pros Listings API
  slug: boilerpros-fyi-listings-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Places API from Boiler Pros — 1 operation(s) for places.
  name: Boiler Pros Places API
  slug: boilerpros-fyi-places-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from Boiler Pros — 1 operation(s) for product categories.
  name: Boiler Pros Product Categories API
  slug: boilerpros-fyi-product-categories-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Products API from Boiler Pros — 2 operation(s) for products.
  name: Boiler Pros Products API
  slug: boilerpros-fyi-products-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from Boiler Pros — 1 operation(s) for sources.
  name: Boiler Pros Sources API
  slug: boilerpros-fyi-sources-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from Boiler Pros — 2 operation(s) for sponsor.
  name: Boiler Pros Sponsor API
  slug: boilerpros-fyi-sponsor-api
- baseURL: https://boilerpros.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from Boiler Pros — 1 operation(s) for stats.
  name: Boiler Pros Stats API
  slug: boilerpros-fyi-stats-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/boilerpros-fyi/agentic-access/boilerpros-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boilerpros-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/boilerpros-fyi/rules/boilerpros-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/boilerpros-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/boilerpros-fyi/json-ld/boilerpros-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boilerpros-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/boilerpros-fyi/vocabulary/boilerpros-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boilerpros-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/boilerpros-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/boilerpros-fyi/data-model/boilerpros-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boilerpros-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/boilerpros-fyi/security/boilerpros-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/boilerpros-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/boilerpros-fyi/errors/boilerpros-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boilerpros-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boilerpros-fyi/conformance/boilerpros-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boilerpros-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boilerpros-fyi/llms/boilerpros-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boilerpros-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/boilerpros-fyi/a2a/boilerpros-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/boilerpros-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/boilerpros-fyi/well-known/boilerpros-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boilerpros-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/boilerpros-fyi/well-known/boilerpros-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boilerpros-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/boilerpros-fyi/hosts/boilerpros-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boilerpros-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/boilerpros-fyi/vendors/boilerpros-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boilerpros-fyi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://boilerpros.fyi/news
- group: auth
  href: https://artifacts.apis.io/boilerpros-fyi/security/boilerpros-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boilerpros-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boilerpros-fyi/security/boilerpros-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boilerpros-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boilerpros.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://boilerpros.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://boilerpros.fyi/developers
- group: operate
  title: ''
  type: Support
  url: https://boilerpros.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boilerpros.fyi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boilerpros.fyi/terms
created: '2026-11-16'
description: Boiler Pros provides a free, no‑key API that lists heating contractors across North America. The service lets any website call the API from a browser to search and retrieve contractor listings, with endpoints for searching by location and keywords. Boiler Pros also offers guides on boiler replacement costs, service schedules, and safety, and runs an advertising platform for contractors. Data is sourced from Overture Maps and other public directories, and the site includes resources such as pricing, terms, and privacy policies.
image: https://boilerpros.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: boilerpros-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: boilerpros-fyi-course-detail
- name: Course
  property_count: 13
  slug: boilerpros-fyi-course
- name: ListingItem
  property_count: 15
  slug: boilerpros-fyi-listing-item
- name: Listing
  property_count: 27
  slug: boilerpros-fyi-listing
- name: Product
  property_count: 20
  slug: boilerpros-fyi-product
jsonld:
- class_count: 14
  name: Boilerpros Fyi Context
  property_count: 85
  slug: boilerpros-fyi-context
layout: provider
modified: '2026-11-16'
name: Boiler Pros
nav: Providers
network: true
overview: 'Boiler Pros publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Heating contractors, Boiler installation, Boiler repair, HVAC, and Gas contractor registers.


  The Boiler Pros catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Boiler Pros'' developer surface includes documentation, API reference, support, and 21 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Boiler Pros API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: boilerpros-fyi-rules
score:
  band: developing
  composite: 43.4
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
    base: 36.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.45
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 22.7
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.4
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
security:
- kind: domain-security
  name: Boiler Pros Domain Security
  slug: boilerpros-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Boiler Pros Vulnerability Disclosure
  slug: boilerpros-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: boilerpros-fyi-untagged-listings-fetch
  slug: boilerpros-fyi-untagged-listings-fetch
  url: https://artifacts.apis.io/boilerpros-fyi/skills/boilerpros-fyi-untagged-listings-fetch.md
slug: boilerpros-fyi
tags:
- Heating contractors
- Boiler installation
- Boiler repair
- HVAC
- Gas contractor registers
website: https://boilerpros.fyi
---
