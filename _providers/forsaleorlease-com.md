---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://forsaleorlease.com
  baseurl_source: declared
  description: ForSaleOrLease.com API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: ForSaleOrLease.com API
  slug: forsaleorlease-com-api
- description: A2A 1.0 agent (JSON-RPC and HTTP+JSON bindings, A2A 0.3 clients also accepted) exposing three skills, search-listings, get-listing and submit-listing, over approved US commercial real estate listings.
  name: ForSaleOrLease.com A2A Agent
  slug: forsaleorlease-com-a2a-agent
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/forsaleorlease-com/plans/forsaleorlease-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forsaleorlease-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forsaleorlease-com/rules/forsaleorlease-com-rules.yml
  title: ''
  type: Spectral
  url: rules/forsaleorlease-com-rules.yml
- group: design
  href: https://artifacts.apis.io/forsaleorlease-com/json-ld/forsaleorlease-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forsaleorlease-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/forsaleorlease-com/vocabulary/forsaleorlease-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forsaleorlease-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/forsaleorlease-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/forsaleorlease-com/data-model/forsaleorlease-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forsaleorlease-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/forsaleorlease-com/conventions/forsaleorlease-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forsaleorlease-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/forsaleorlease-com/authentication/forsaleorlease-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forsaleorlease-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/forsaleorlease-com/lifecycle/forsaleorlease-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forsaleorlease-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forsaleorlease-com/conformance/forsaleorlease-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forsaleorlease-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/forsaleorlease-com/a2a/forsaleorlease-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/forsaleorlease-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/forsaleorlease-com/hosts/forsaleorlease-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/forsaleorlease-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/forsaleorlease-com/vendors/forsaleorlease-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/forsaleorlease-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/forsaleorlease-com/security/forsaleorlease-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forsaleorlease-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forsaleorlease.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://forsaleorlease.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://forsaleorlease.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forsaleorlease.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forsaleorlease.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://forsaleorlease.com/contact
- group: start
  title: ''
  type: Login
  url: https://forsaleorlease.com/auth
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://forsaleorlease.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://forsaleorlease.com/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://forsaleorlease.com/photo-copyright-removal
created: '2026-12-23'
description: ForSaleOrLease.com operates a marketplace that lists commercial real‑estate properties for sale or lease across the United States. It serves property owners, brokers, buyers, and tenants who can browse listings, view details such as price and square footage, and submit listings for free.
image: https://forsaleorlease.com/og-image.png
json_schemas:
- name: GetApiV1ListingsResponse
  property_count: 1
  slug: forsaleorlease-com-get-api-v1-listings-response
- name: PostA2AV1Request
  property_count: 4
  slug: forsaleorlease-com-post-a2-av1-request
- name: PostA2AV1Response
  property_count: 1
  slug: forsaleorlease-com-post-a2-av1-response
- name: PostApiV1ListingsRequest
  property_count: 4
  slug: forsaleorlease-com-post-api-v1-listings-request
jsonld:
- class_count: 4
  name: Forsaleorlease Com Context
  property_count: 6
  slug: forsaleorlease-com-context
layout: provider
modified: '2026-12-23'
name: ForSaleOrLease.com
nav: Providers
network: true
overview: 'ForSaleOrLease.com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Real Estate, Marketplace, Listings, Property Sale, and Property Lease.


  The ForSaleOrLease.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ForSaleOrLease.com''s developer surface includes authentication, documentation, support, and 21 more developer resources.'
plans:
- name: ForSaleOrLease.com Plans Pricing
  plan_count: 1
  slug: forsaleorlease-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: ForSaleOrLease.com Rate Limits
  slug: forsaleorlease-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ForSaleOrLease.com API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: forsaleorlease-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    base: 31.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.74
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ForSaleOrLease.com Authentication
  slug: forsaleorlease-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ForSaleOrLease.com Domain Security
  slug: forsaleorlease-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: search-commercial-listings
  slug: forsaleorlease-com-search-listings
  url: https://artifacts.apis.io/forsaleorlease-com/skills/forsaleorlease-com-search-listings.md
- name: submit-commercial-listing
  slug: forsaleorlease-com-submit-listing
  url: https://artifacts.apis.io/forsaleorlease-com/skills/forsaleorlease-com-submit-listing.md
slug: forsaleorlease-com
tags:
- Commercial Real Estate
- Marketplace
- Listings
- Property Sale
- Property Lease
- Brokerage
- Buyers
- Tenants
website: https://forsaleorlease.com/
---
