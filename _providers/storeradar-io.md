---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: StoreRadar Agentic Access
  operation_count: 10
  slug: storeradar-io-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.storeradar.io/api/v1
  baseurl_source: declared
  description: Search, count and list filter values.
  name: StoreRadar Discovery API
  slug: storeradar-io-discovery-api
- baseURL: https://www.storeradar.io/api/v1
  baseurl_source: declared
  description: Look up one store by domain.
  name: StoreRadar Enrichment API
  slug: storeradar-io-enrichment-api
- baseURL: https://www.storeradar.io/api/v1
  baseurl_source: declared
  description: Bulk CSV delivery. Requires a general API token.
  name: StoreRadar Exports API
  slug: storeradar-io-exports-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/storeradar-io/capabilities/storeradar-io-capability-edges.yml
  title: StoreRadar Business Capability Map
  type: CapabilityMap
  url: capabilities/storeradar-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/storeradar-io/agentic-access/storeradar-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/storeradar-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/storeradar-io/plans/storeradar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storeradar-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storeradar-io/rules/storeradar-io-rules.yml
  title: ''
  type: Spectral
  url: rules/storeradar-io-rules.yml
- group: design
  href: https://artifacts.apis.io/storeradar-io/json-ld/storeradar-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/storeradar-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/storeradar-io/vocabulary/storeradar-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/storeradar-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/storeradar-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/storeradar-io/data-model/storeradar-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storeradar-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/storeradar-io/authentication/storeradar-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storeradar-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/storeradar-io/errors/storeradar-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/storeradar-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/storeradar-io/conformance/storeradar-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storeradar-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/storeradar-io/llms/storeradar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storeradar-io-llms.txt
- group: other
  href: https://artifacts.apis.io/storeradar-io/a2a/storeradar-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/storeradar-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/storeradar-io/well-known/storeradar-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storeradar-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/storeradar-io/hosts/storeradar-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/storeradar-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/storeradar-io/vendors/storeradar-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/storeradar-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.storeradar.io/shopify-stores/industry/media
- group: start
  title: ''
  type: Login
  url: https://www.storeradar.io/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jromainkrupa
- group: docs
  title: ''
  type: Documentation
  url: https://www.storeradar.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.storeradar.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/storeradar-io/security/storeradar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storeradar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storeradar.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.storeradar.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.storeradar.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storeradar.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.storeradar.io/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.storeradar.io/contact-us
created: '2026-11-26'
description: StoreRadar provides a one‑time CSV download of every Shopify store (3.6M stores, 2M verified emails, 313K phones) with rich enrichment data such as domain, store name, country, category, theme, installed apps, tech stack and timestamps. The service replaces a former SaaS dashboard with a simple $149 purchase, targeting freelancers, small agencies and developers needing bulk Shopify leads without recurring subscriptions.
image: https://www.storeradar.io/assets/og/home-d85b640b.jpg
json_schemas:
- name: CountResult
  property_count: 9
  slug: storeradar-io-count-result
- name: Export
  property_count: 8
  slug: storeradar-io-export
- name: SearchResult
  property_count: 13
  slug: storeradar-io-search-result
- name: SegmentDescription
  property_count: 21
  slug: storeradar-io-segment-description
- name: Store
  property_count: 32
  slug: storeradar-io-store
jsonld:
- class_count: 7
  name: Storeradar Io Context
  property_count: 82
  slug: storeradar-io-context
layout: provider
modified: '2026-11-26'
name: StoreRadar
nav: Providers
network: true
overview: 'StoreRadar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Enrichment API, and Exports API. Tagged areas include Company, Shopify, Leads, Data, and CSV.


  The StoreRadar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StoreRadar''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: StoreRadar Plans Pricing
  plan_count: 4
  slug: storeradar-io-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: StoreRadar API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: storeradar-io-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.01
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 36.5
    discoverability: 85.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StoreRadar Authentication
  slug: storeradar-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: StoreRadar Domain Security
  slug: storeradar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: search-stores
  slug: storeradar-io-search-stores
  url: https://artifacts.apis.io/storeradar-io/skills/storeradar-io-search-stores.md
slug: storeradar-io
tags:
- Company
- Shopify
- Leads
- Data
- CSV
website: https://storeradar.io/
---
