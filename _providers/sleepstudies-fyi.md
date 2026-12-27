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
  name: SleepStudies Agentic Access
  operation_count: 274
  slug: sleepstudies-fyi-agentic-access
  summary_line: 274 operations · 170 acting · 20 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from SleepStudies — 2 operation(s) for academy.
  name: SleepStudies Academy API
  slug: sleepstudies-fyi-academy-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from SleepStudies — 166 operation(s) for admin.
  name: SleepStudies Admin API
  slug: sleepstudies-fyi-admin-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from SleepStudies — 1 operation(s) for categories.
  name: SleepStudies Categories API
  slug: sleepstudies-fyi-categories-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from SleepStudies — 1 operation(s) for certificates.
  name: SleepStudies Certificates API
  slug: sleepstudies-fyi-certificates-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from SleepStudies — 2 operation(s) for listings.
  name: SleepStudies Listings API
  slug: sleepstudies-fyi-listings-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Places API from SleepStudies — 1 operation(s) for places.
  name: SleepStudies Places API
  slug: sleepstudies-fyi-places-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from SleepStudies — 1 operation(s) for product categories.
  name: SleepStudies Product Categories API
  slug: sleepstudies-fyi-product-categories-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Products API from SleepStudies — 2 operation(s) for products.
  name: SleepStudies Products API
  slug: sleepstudies-fyi-products-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from SleepStudies — 1 operation(s) for sources.
  name: SleepStudies Sources API
  slug: sleepstudies-fyi-sources-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from SleepStudies — 2 operation(s) for sponsor.
  name: SleepStudies Sponsor API
  slug: sleepstudies-fyi-sponsor-api
- baseURL: https://sleepstudies.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from SleepStudies — 1 operation(s) for stats.
  name: SleepStudies Stats API
  slug: sleepstudies-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/sleepstudies-fyi/capabilities/sleepstudies-fyi-capability-edges.yml
  title: SleepStudies Business Capability Map
  type: CapabilityMap
  url: capabilities/sleepstudies-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sleepstudies-fyi/agentic-access/sleepstudies-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sleepstudies-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sleepstudies-fyi/rules/sleepstudies-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/sleepstudies-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/sleepstudies-fyi/json-ld/sleepstudies-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sleepstudies-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/sleepstudies-fyi/vocabulary/sleepstudies-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sleepstudies-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sleepstudies-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sleepstudies-fyi/data-model/sleepstudies-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sleepstudies-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sleepstudies-fyi/security/sleepstudies-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sleepstudies-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sleepstudies-fyi/errors/sleepstudies-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sleepstudies-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sleepstudies-fyi/conformance/sleepstudies-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sleepstudies-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sleepstudies-fyi/llms/sleepstudies-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleepstudies-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/sleepstudies-fyi/a2a/sleepstudies-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sleepstudies-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sleepstudies-fyi/well-known/sleepstudies-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sleepstudies-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/sleepstudies-fyi/well-known/sleepstudies-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sleepstudies-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/sleepstudies-fyi/hosts/sleepstudies-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sleepstudies-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/sleepstudies-fyi/vendors/sleepstudies-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sleepstudies-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sleepstudies.fyi/terms
- group: operate
  title: ''
  type: Support
  url: https://sleepstudies.fyi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sleepstudies.fyi/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://sleepstudies.fyi/news
- group: auth
  href: https://artifacts.apis.io/sleepstudies-fyi/security/sleepstudies-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sleepstudies-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sleepstudies-fyi/security/sleepstudies-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleepstudies-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sleepstudies.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://sleepstudies.fyi/developers
created: '2026-11-16'
description: SleepStudies provides a searchable directory of over 1,300 sleep clinics across the United States, Canada, the United Kingdom, and Australia. Users can compare study types, locations, and contact details to find a suitable sleep study. The platform offers guides on sleep study procedures, costs, and insurance, aiming to simplify access to sleep health services.
image: https://sleepstudies.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: sleepstudies-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: sleepstudies-fyi-course-detail
- name: Course
  property_count: 13
  slug: sleepstudies-fyi-course
- name: ListingItem
  property_count: 15
  slug: sleepstudies-fyi-listing-item
- name: Listing
  property_count: 27
  slug: sleepstudies-fyi-listing
- name: Product
  property_count: 20
  slug: sleepstudies-fyi-product
jsonld:
- class_count: 14
  name: Sleepstudies Fyi Context
  property_count: 85
  slug: sleepstudies-fyi-context
layout: provider
modified: '2026-11-16'
name: SleepStudies
nav: Providers
network: true
overview: 'SleepStudies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Sleep, Health, Directory, Clinics, and Healthcare.


  The SleepStudies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SleepStudies'' developer surface includes support, documentation, and 22 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SleepStudies API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: sleepstudies-fyi-rules
score:
  band: developing
  composite: 41.8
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
    base: 34.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.77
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
    developer_ergonomics: 15.7
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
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
  name: SleepStudies Domain Security
  slug: sleepstudies-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SleepStudies Vulnerability Disclosure
  slug: sleepstudies-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: sleepstudies-fyi-listings-fetch
  slug: sleepstudies-fyi-listings-fetch
  url: https://artifacts.apis.io/sleepstudies-fyi/skills/sleepstudies-fyi-listings-fetch.md
slug: sleepstudies-fyi
tags:
- Sleep
- Health
- Directory
- Clinics
- Healthcare
website: https://sleepstudies.fyi
---
