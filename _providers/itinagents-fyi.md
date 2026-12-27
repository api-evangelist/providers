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
    operation_distinctiveness: mostly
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
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 145
  human_in_the_loop: 17
  name: ITINAgents Agentic Access
  operation_count: 235
  slug: itinagents-fyi-agentic-access
  summary_line: 235 operations · 145 acting · 17 human-in-the-loop
api_count: 1
apis:
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Academy API from ITINAgents — 2 operation(s) for academy.
  name: ITINAgents Academy API
  slug: itinagents-fyi-academy-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Admin API from ITINAgents — 143 operation(s) for admin.
  name: ITINAgents Admin API
  slug: itinagents-fyi-admin-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Categories API from ITINAgents — 1 operation(s) for categories.
  name: ITINAgents Categories API
  slug: itinagents-fyi-categories-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Certificates API from ITINAgents — 1 operation(s) for certificates.
  name: ITINAgents Certificates API
  slug: itinagents-fyi-certificates-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from ITINAgents — 2 operation(s) for listings.
  name: ITINAgents Listings API
  slug: itinagents-fyi-listings-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Places API from ITINAgents — 1 operation(s) for places.
  name: ITINAgents Places API
  slug: itinagents-fyi-places-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Product Categories API from ITINAgents — 1 operation(s) for product categories.
  name: ITINAgents Product Categories API
  slug: itinagents-fyi-product-categories-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Products API from ITINAgents — 2 operation(s) for products.
  name: ITINAgents Products API
  slug: itinagents-fyi-products-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Sources API from ITINAgents — 1 operation(s) for sources.
  name: ITINAgents Sources API
  slug: itinagents-fyi-sources-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Sponsor API from ITINAgents — 2 operation(s) for sponsor.
  name: ITINAgents Sponsor API
  slug: itinagents-fyi-sponsor-api
- baseURL: https://itinagents.fyi/api/v1
  baseurl_source: declared
  description: The Stats API from ITINAgents — 1 operation(s) for stats.
  name: ITINAgents Stats API
  slug: itinagents-fyi-stats-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/itinagents-fyi/capabilities/itinagents-fyi-capability-edges.yml
  title: ITINAgents Business Capability Map
  type: CapabilityMap
  url: capabilities/itinagents-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/itinagents-fyi/agentic-access/itinagents-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itinagents-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/itinagents-fyi/rules/itinagents-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/itinagents-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/itinagents-fyi/json-ld/itinagents-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itinagents-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/itinagents-fyi/vocabulary/itinagents-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itinagents-fyi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/itinagents-fyi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/itinagents-fyi/data-model/itinagents-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itinagents-fyi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/itinagents-fyi/security/itinagents-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/itinagents-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/itinagents-fyi/errors/itinagents-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/itinagents-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/itinagents-fyi/conformance/itinagents-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itinagents-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itinagents-fyi/llms/itinagents-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itinagents-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/itinagents-fyi/a2a/itinagents-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/itinagents-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/itinagents-fyi/well-known/itinagents-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/itinagents-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/itinagents-fyi/well-known/itinagents-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itinagents-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/itinagents-fyi/hosts/itinagents-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itinagents-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/itinagents-fyi/vendors/itinagents-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itinagents-fyi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/itinagents-fyi/security/itinagents-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/itinagents-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/itinagents-fyi/security/itinagents-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itinagents-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itinagents.fyi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://itinagents.fyi/developers
- group: docs
  title: ''
  type: Documentation
  url: https://itinagents.fyi/guides
- group: operate
  title: ''
  type: Support
  url: https://itinagents.fyi/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itinagents.fyi/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itinagents.fyi/privacy
created: '2026-11-12'
description: ITINAgents is a directory of IRS‑approved ITIN acceptance agents. It provides searchable listings, detailed guides, and tools to help individuals apply for an Individual Taxpayer Identification Number. The site aggregates data from public IRS sources and manual updates, offering country‑specific instructions and support resources.
image: https://itinagents.fyi/og
json_schemas:
- name: Certificate
  property_count: 8
  slug: itinagents-fyi-certificate
- name: CourseDetail
  property_count: 16
  slug: itinagents-fyi-course-detail
- name: Course
  property_count: 13
  slug: itinagents-fyi-course
- name: ListingItem
  property_count: 15
  slug: itinagents-fyi-listing-item
- name: Listing
  property_count: 27
  slug: itinagents-fyi-listing
- name: Product
  property_count: 20
  slug: itinagents-fyi-product
jsonld:
- class_count: 14
  name: Itinagents Fyi Context
  property_count: 85
  slug: itinagents-fyi-context
layout: provider
modified: '2026-11-12'
name: ITINAgents
nav: Providers
network: true
overview: 'ITINAgents publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Academy API, Admin API, Categories API, and 8 more. Tagged areas include Company, Directory, Tax, IRS, and International.


  The ITINAgents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ITINAgents'' developer surface includes documentation, support, and 22 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ITINAgents API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: itinagents-fyi-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 36.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.79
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
    contract_quality: 63.4
    developer_ergonomics: 25.0
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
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
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/itinagents-fyi/itinagents-fyi-2026-12-08T221429.png
security:
- kind: domain-security
  name: ITINAgents Domain Security
  slug: itinagents-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ITINAgents Vulnerability Disclosure
  slug: itinagents-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: itinagents-fyi-list-listings
  slug: itinagents-fyi-list-listings
  url: https://artifacts.apis.io/itinagents-fyi/skills/itinagents-fyi-list-listings.md
slug: itinagents-fyi
tags:
- Company
- Directory
- Tax
- IRS
- International
website: https://itinagents.fyi/
---
