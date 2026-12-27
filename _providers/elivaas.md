---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox.elivaas.com
  baseurl_source: declared
  description: Elivaas API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Elivaas API
  slug: elivaas-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/elivaas/capabilities/elivaas-capability-edges.yml
  title: Elivaas Business Capability Map
  type: CapabilityMap
  url: capabilities/elivaas-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/elivaas/plans/elivaas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elivaas-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elivaas/rules/elivaas-rules.yml
  title: ''
  type: Spectral
  url: rules/elivaas-rules.yml
- group: design
  href: https://artifacts.apis.io/elivaas/json-ld/elivaas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elivaas-context.jsonld
- group: design
  href: https://artifacts.apis.io/elivaas/vocabulary/elivaas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elivaas-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/elivaas/data-model/elivaas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elivaas-data-model.yml
- group: design
  href: https://artifacts.apis.io/elivaas/conformance/elivaas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elivaas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elivaas/llms/elivaas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elivaas-llms.txt
- group: other
  href: https://artifacts.apis.io/elivaas/a2a/elivaas-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/elivaas-a2a.yml
- group: agent
  href: https://artifacts.apis.io/elivaas/well-known/elivaas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elivaas-well-known.yml
- group: other
  href: https://artifacts.apis.io/elivaas/hosts/elivaas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elivaas-hosts.yml
- group: other
  href: https://artifacts.apis.io/elivaas/vendors/elivaas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elivaas-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elivaas.com/explore/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elivaas.com/explore/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.elivaas.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elivaas.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.elivaas.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/elivaas/security/elivaas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elivaas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elivaas.com
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.elivaas.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.elivaas.com/.well-known/skills/index.json
coverage:
  checked: '2026-12-01'
  detail: The website is a JavaScript‑rendered marketing site with no publicly accessible API documentation.
  evidence:
  - status: 200
    url: https://www.elivaas.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Elivaas provides luxury villa vacation rentals and private holiday homes across India, offering curated experiences for travelers seeking premium accommodations. The platform showcases a wide range of properties, from Delhi to the Himalayas, with personalized services, local insights, and seamless booking support.
image: https://d4b28jbnqso5g.cloudfront.net/banner_Default_New1_3ac6c0ecb2.jpg
json_schemas:
- name: GetV1PropertiesPromotionsResponse
  property_count: 2
  slug: elivaas-get-v1-properties-promotions-response
- name: GetV1PropertiesPropertyidInventoriesResponse
  property_count: 7
  slug: elivaas-get-v1-properties-propertyid-inventories-response
- name: GetV1PropertiesPropertyidPromotionsResponse
  property_count: 36
  slug: elivaas-get-v1-properties-propertyid-promotions-response
- name: GetV1PropertiesRatesResponse
  property_count: 43
  slug: elivaas-get-v1-properties-rates-response
- name: GetV1RateplansRateplanidResponse
  property_count: 13
  slug: elivaas-get-v1-rateplans-rateplanid-response
- name: GetV1RateplansResponse
  property_count: 13
  slug: elivaas-get-v1-rateplans-response
jsonld:
- class_count: 14
  name: Elivaas Context
  property_count: 106
  slug: elivaas-context
layout: provider
modified: '2026-11-30'
name: Elivaas
nav: Providers
network: true
overview: 'Elivaas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vacation Rentals, Luxury, India, and Travel.


  The Elivaas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elivaas'' developer surface includes pricing, documentation, API reference, and 18 more developer resources.'
plans:
- name: Elivaas Plans Pricing
  plan_count: 1
  slug: elivaas-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Elivaas API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: elivaas-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 30.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 22.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elivaas Domain Security
  slug: elivaas-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: elivaas
tags:
- Company
- Vacation Rentals
- Luxury
- India
- Travel
website: https://www.elivaas.com
---
