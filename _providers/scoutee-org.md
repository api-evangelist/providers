---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Scoutee provides a public procurement data API documented at the Guides page.
  name: Scoutee API
  slug: scoutee-api
- description: 'Scoutee API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Scoutee API
  slug: scoutee-org-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/scoutee-org/capabilities/scoutee-org-capability-edges.yml
  title: Scoutee Business Capability Map
  type: CapabilityMap
  url: capabilities/scoutee-org-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/scoutee-org/plans/scoutee-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scoutee-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scoutee-org/rules/scoutee-org-rules.yml
  title: ''
  type: Spectral
  url: rules/scoutee-org-rules.yml
- group: design
  href: https://artifacts.apis.io/scoutee-org/json-ld/scoutee-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scoutee-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/scoutee-org/vocabulary/scoutee-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scoutee-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scoutee-org/data-model/scoutee-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scoutee-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/scoutee-org/conformance/scoutee-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scoutee-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scoutee-org/well-known/scoutee-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scoutee-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/scoutee-org/hosts/scoutee-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scoutee-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/scoutee-org/vendors/scoutee-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scoutee-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scoutee.org/en/terms
- group: operate
  title: ''
  type: Support
  url: https://scoutee.org/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scoutee.org/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scoutee.org/en/pricing
- group: start
  title: ''
  type: Login
  url: https://scoutee.org/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://scoutee.org/en/guides
- group: company
  title: ''
  type: Blog
  url: https://blog.scoutee.org/
- group: auth
  href: https://artifacts.apis.io/scoutee-org/security/scoutee-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scoutee-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scoutee.org/
coverage:
  checked: '2026-11-24'
  detail: Guides page provides documentation but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://scoutee.org/en/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Scoutee is a SaaS platform that aggregates public procurement tenders across Europe and beyond, delivering them to businesses via a searchable marketplace. Users can filter tenders by sector, location, budget, and keywords, receive alerts, and access detailed analyses of tender documents to streamline bid preparation. The service includes educational resources, a learning academy, and tools for managing certifications and previous bids, aiming to simplify the public contract acquisition process for companies of all sizes.
image: https://scoutee.org/brand/scoutee-social.png
json_schemas:
- name: GetPublicClassificationsCpvCatalogueResponse
  property_count: 4
  slug: scoutee-org-get-public-classifications-cpv-catalogue-response
- name: GetPublicClassificationsCpvResponse
  property_count: 4
  slug: scoutee-org-get-public-classifications-cpv-response
- name: GetTendersIdResponse
  property_count: 23
  slug: scoutee-org-get-tenders-id-response
- name: GetTendersResponse
  property_count: 7
  slug: scoutee-org-get-tenders-response
jsonld:
- class_count: 4
  name: Scoutee Org Context
  property_count: 33
  slug: scoutee-org-context
layout: provider
modified: '2026-11-23'
name: Scoutee
nav: Providers
network: true
overview: 'Scoutee is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Procurement, Marketplace, Europe, and Public Contracts.


  The Scoutee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scoutee''s developer surface includes support, pricing, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Scoutee Plans Pricing
  plan_count: 2
  slug: scoutee-org-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Scoutee API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: scoutee-org-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scoutee Domain Security
  slug: scoutee-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scoutee-org
tags:
- Software-as-a-Service
- Procurement
- Marketplace
- Europe
- Public Contracts
website: https://scoutee.org/
---
