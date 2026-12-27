---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    pagination_ratio: paginated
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
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sanvivo-cannabis-apotheke.de
  baseurl_source: declared
  description: 'Partner REST interface of the Sanvivo Cannabis Apotheke for doctors, manufacturers and medical service providers: GET /api/products returns the live medical-cannabis assortment (availability, price in'
  name: Sanvivo Cannabis Partner API
  slug: sanvivo-cannabis-partner-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/sanvivo/rules/sanvivo-rules.yml
  title: ''
  type: Spectral
  url: rules/sanvivo-rules.yml
- group: design
  href: https://artifacts.apis.io/sanvivo/json-ld/sanvivo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sanvivo-context.jsonld
- group: design
  href: https://artifacts.apis.io/sanvivo/vocabulary/sanvivo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sanvivo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sanvivo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sanvivo/data-model/sanvivo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sanvivo-data-model.yml
- group: design
  href: https://artifacts.apis.io/sanvivo/conventions/sanvivo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sanvivo-conventions.yml
- group: start
  href: https://artifacts.apis.io/sanvivo/sandbox/sanvivo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sanvivo-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sanvivo/authentication/sanvivo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sanvivo-authentication.yml
- group: design
  href: https://artifacts.apis.io/sanvivo/conformance/sanvivo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sanvivo-conformance.yml
- group: other
  href: https://artifacts.apis.io/sanvivo/hosts/sanvivo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sanvivo-hosts.yml
- group: build
  href: https://artifacts.apis.io/sanvivo/integrations/sanvivo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sanvivo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sanvivo/vendors/sanvivo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sanvivo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sanvivo/security/sanvivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanvivo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sanvivo.eu
- group: docs
  title: ''
  type: Documentation
  url: https://sanvivo-cannabis-apotheke.de/partner
- group: docs
  title: ''
  type: APIReference
  url: https://sanvivo-cannabis-apotheke.de/partner
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sanvivo.eu/legal/datenschutzerklarung
- group: start
  title: ''
  type: SignUp
  url: https://www.sanvivo.eu/partnerapotheke-werden
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sanvivo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/81604891/
- group: company
  title: ''
  type: Careers
  url: https://app.notion.com/p/sanvivo/Careers-at-Sanvivo-396dd34006468196bc1af9fb8b362673
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sanvivo-cannabis-apotheke.de/agb
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sanvivo.eu/legal/datenschutzerklarung
created: '2026-12-23'
description: 'Sanvivo GmbH (Weil, Bavaria; founded 2021 out of a Munich pharmacy) runs an API-driven pharmacy platform for German local pharmacies, connecting partner pharmacies to marketplaces, online shops, delivery services and e-prescription (E-Rezept / CardLink) apps, with inventory sync to the pharmacy merchandise-management system and WhatsApp ordering. Through the Sanvivo Cannabis Apotheke it publishes partner REST endpoints for doctors, manufacturers and telemedicine providers: a public product-data API for the medical-cannabis assortment and a key-authenticated prescription-submission API requiring a qualified electronic signature (QES).'
json_schemas:
- name: GetApiProductsResponse
  property_count: 11
  slug: sanvivo-get-api-products-response
- name: PostApiOrdersPartnerRequest
  property_count: 10
  slug: sanvivo-post-api-orders-partner-request
jsonld:
- class_count: 2
  name: Sanvivo Context
  property_count: 21
  slug: sanvivo-context
layout: provider
modified: '2026-12-23'
name: Sanvivo
nav: Providers
network: true
overview: 'Sanvivo is listed with 1 API on the [APIs.io](https://apis.io/) network: Cannabis Partner API. Tagged areas include Company, Pharmacy, Healthcare, E-Prescription, and Medical Cannabis.


  The Sanvivo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sanvivo''s developer surface includes sandbox, authentication, documentation, API reference, signup flow, and 18 more developer resources.'
plans:
- name: Sanvivo Plans Pricing
  plan_count: 0
  slug: sanvivo-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Sanvivo Rate Limits
  slug: sanvivo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Sanvivo API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: sanvivo-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 12.1
      score: 19.9
      weight: 0.15
    base: 28.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 36.6
    discoverability: 62.5
    operational_transparency: 4.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sanvivo Authentication
  slug: sanvivo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sanvivo Domain Security
  slug: sanvivo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: sanvivo-product-lookup
  slug: sanvivo-product-lookup
  url: https://artifacts.apis.io/sanvivo/skills/sanvivo-product-lookup.md
- name: sanvivo-submit-prescription
  slug: sanvivo-submit-prescription
  url: https://artifacts.apis.io/sanvivo/skills/sanvivo-submit-prescription.md
slug: sanvivo
tags:
- Company
- Pharmacy
- Healthcare
- E-Prescription
- Medical Cannabis
- Germany
- Telehealth
- Pharmacy Platform
website: https://www.sanvivo.eu
---
