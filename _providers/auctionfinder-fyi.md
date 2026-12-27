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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API aggregating auction listings across regions. Free, no‑key required.
  name: AuctionFinder API
  slug: auctionfinder-api
- baseURL: https://auctionfinder.fyi/api/v1
  baseurl_source: declared
  description: The read API is free, needs no key and reads only. The admin routes under /admin/ need an admin session. Every read response carries `meta.attribution` and `meta.sources`.
  name: AuctionFinder API V1 API
  slug: auctionfinder-api-v1-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/auctionfinder-fyi/rules/auctionfinder-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/auctionfinder-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/auctionfinder-fyi/json-ld/auctionfinder-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/auctionfinder-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/auctionfinder-fyi/vocabulary/auctionfinder-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/auctionfinder-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/auctionfinder-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/auctionfinder-fyi/data-model/auctionfinder-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/auctionfinder-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/auctionfinder-fyi/security/auctionfinder-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/auctionfinder-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/auctionfinder-fyi/errors/auctionfinder-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/auctionfinder-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/auctionfinder-fyi/conformance/auctionfinder-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/auctionfinder-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/auctionfinder-fyi/llms/auctionfinder-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auctionfinder-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/auctionfinder-fyi/a2a/auctionfinder-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/auctionfinder-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/auctionfinder-fyi/well-known/auctionfinder-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/auctionfinder-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/auctionfinder-fyi/well-known/auctionfinder-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auctionfinder-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/auctionfinder-fyi/hosts/auctionfinder-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auctionfinder-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/auctionfinder-fyi/vendors/auctionfinder-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auctionfinder-fyi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auctionfinder.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auctionfinder.fyi/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://auctionfinder.fyi/news
- group: auth
  href: https://artifacts.apis.io/auctionfinder-fyi/security/auctionfinder-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auctionfinder-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/auctionfinder-fyi/security/auctionfinder-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auctionfinder-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auctionfinder.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://auctionfinder.fyi/developers
- group: docs
  title: ''
  type: APIReference
  url: https://auctionfinder.fyi/api/v1/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://auctionfinder.fyi/developers
- group: operate
  title: ''
  type: Support
  url: https://auctionfinder.fyi/contact
created: '2026-11-16'
description: AuctionFinder provides a free, read‑only API that aggregates auction house and platform listings across multiple regions, offering searchable data on auctions, categories, places and more. The service helps users discover auctions, compare buyer premiums, and avoid fraud, while supplying attribution and source metadata with each response.
image: https://auctionfinder.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: auctionfinder-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: auctionfinder-fyi-course-detail
- name: Course
  property_count: 13
  slug: auctionfinder-fyi-course
- name: ListingItem
  property_count: 15
  slug: auctionfinder-fyi-listing-item
- name: Listing
  property_count: 27
  slug: auctionfinder-fyi-listing
- name: Product
  property_count: 20
  slug: auctionfinder-fyi-product
jsonld:
- class_count: 14
  name: Auctionfinder Fyi Context
  property_count: 85
  slug: auctionfinder-fyi-context
layout: provider
modified: '2026-11-16'
name: AuctionFinder
nav: Providers
network: true
overview: 'AuctionFinder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Company, Auctions, Data, and Open Data.


  The AuctionFinder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AuctionFinder''s developer surface includes documentation, API reference, support, and 21 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AuctionFinder API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: auctionfinder-fyi-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.3
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 36.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.81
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
    contract_quality: 60.3
    developer_ergonomics: 32.0
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/auctionfinder-fyi/auctionfinder-fyi-2026-12-08T193237.png
security:
- kind: domain-security
  name: AuctionFinder Domain Security
  slug: auctionfinder-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AuctionFinder Vulnerability Disclosure
  slug: auctionfinder-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getlistings
  slug: auctionfinder-fyi-getlistings
  url: https://artifacts.apis.io/auctionfinder-fyi/skills/auctionfinder-fyi-getlistings.md
slug: auctionfinder-fyi
tags:
- Company
- Auctions
- Data
- Open Data
website: https://auctionfinder.fyi
---
