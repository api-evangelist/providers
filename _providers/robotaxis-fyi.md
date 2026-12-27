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
- acting_count: 170
  human_in_the_loop: 20
  name: Robotaxis Agentic Access
  operation_count: 274
  slug: robotaxis-fyi-agentic-access
  summary_line: 274 operations · 170 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from Robotaxis — 2 operation(s) for academy.
  name: Robotaxis Academy API
  slug: robotaxis-fyi-academy-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from Robotaxis — 166 operation(s) for admin.
  name: Robotaxis Admin API
  slug: robotaxis-fyi-admin-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from Robotaxis — 1 operation(s) for categories.
  name: Robotaxis Categories API
  slug: robotaxis-fyi-categories-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from Robotaxis — 1 operation(s) for certificates.
  name: Robotaxis Certificates API
  slug: robotaxis-fyi-certificates-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Robotaxis — 2 operation(s) for listings.
  name: Robotaxis Listings API
  slug: robotaxis-fyi-listings-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Places API from Robotaxis — 1 operation(s) for places.
  name: Robotaxis Places API
  slug: robotaxis-fyi-places-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from Robotaxis — 1 operation(s) for product categories.
  name: Robotaxis Product Categories API
  slug: robotaxis-fyi-product-categories-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Products API from Robotaxis — 2 operation(s) for products.
  name: Robotaxis Products API
  slug: robotaxis-fyi-products-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from Robotaxis — 1 operation(s) for sources.
  name: Robotaxis Sources API
  slug: robotaxis-fyi-sources-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from Robotaxis — 2 operation(s) for sponsor.
  name: Robotaxis Sponsor API
  slug: robotaxis-fyi-sponsor-api
- baseURL: https://robotaxis.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from Robotaxis — 1 operation(s) for stats.
  name: Robotaxis Stats API
  slug: robotaxis-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/robotaxis-fyi/capabilities/robotaxis-fyi-capability-edges.yml
  title: Robotaxis Business Capability Map
  type: CapabilityMap
  url: capabilities/robotaxis-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/robotaxis-fyi/agentic-access/robotaxis-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/robotaxis-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/robotaxis-fyi/rules/robotaxis-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/robotaxis-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/robotaxis-fyi/json-ld/robotaxis-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/robotaxis-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/robotaxis-fyi/vocabulary/robotaxis-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/robotaxis-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/robotaxis-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/robotaxis-fyi/data-model/robotaxis-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/robotaxis-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/robotaxis-fyi/security/robotaxis-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/robotaxis-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/robotaxis-fyi/errors/robotaxis-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/robotaxis-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/robotaxis-fyi/conformance/robotaxis-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/robotaxis-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/robotaxis-fyi/llms/robotaxis-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robotaxis-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/robotaxis-fyi/a2a/robotaxis-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/robotaxis-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/robotaxis-fyi/well-known/robotaxis-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/robotaxis-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/robotaxis-fyi/well-known/robotaxis-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robotaxis-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/robotaxis-fyi/hosts/robotaxis-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robotaxis-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/robotaxis-fyi/vendors/robotaxis-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robotaxis-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robotaxis.fyi/terms
- group: operate
  title: ''
  type: Support
  url: https://robotaxis.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robotaxis.fyi/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://robotaxis.fyi/news
- group: auth
  href: https://artifacts.apis.io/robotaxis-fyi/security/robotaxis-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/robotaxis-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/robotaxis-fyi/security/robotaxis-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robotaxis-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robotaxis.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://robotaxis.fyi/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://robotaxes.fyi/developers
created: '2026-11-16'
description: Robotaxis aggregates and provides data on robotaxi services worldwide, covering operators, service areas, booking apps, and operational status. The platform lists over 40 robotaxi services across 18 regions, offering guides, comparisons, and detailed listings to help users understand and access autonomous ride‑hailing options.
image: https://robotaxis.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: robotaxis-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: robotaxis-fyi-course-detail
- name: Course
  property_count: 13
  slug: robotaxis-fyi-course
- name: ListingItem
  property_count: 15
  slug: robotaxis-fyi-listing-item
- name: Listing
  property_count: 27
  slug: robotaxis-fyi-listing
- name: Product
  property_count: 20
  slug: robotaxis-fyi-product
jsonld:
- class_count: 14
  name: Robotaxis Fyi Context
  property_count: 85
  slug: robotaxis-fyi-context
layout: provider
modified: '2026-11-16'
name: Robotaxis
nav: Providers
network: true
overview: 'Robotaxis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Company, Autonomous, Transportation, Mobility, and Data.


  The Robotaxis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Robotaxis'' developer surface includes support, documentation, and 23 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Robotaxis API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: robotaxis-fyi-rules
score:
  band: developing
  composite: 43.0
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
    base: 35.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.02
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
    contract_quality: 64.0
    developer_ergonomics: 20.3
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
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
  name: Robotaxis Domain Security
  slug: robotaxis-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Robotaxis Vulnerability Disclosure
  slug: robotaxis-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: robotaxis-fyi-search-listing
  slug: robotaxis-fyi-search-listing
  url: https://artifacts.apis.io/robotaxis-fyi/skills/robotaxis-fyi-search-listing.md
slug: robotaxis-fyi
tags:
- Company
- Autonomous
- Transportation
- Mobility
- Data
website: https://robotaxis.fyi
---
