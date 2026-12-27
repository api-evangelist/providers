---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Foundry IMS Agentic Access
  operation_count: 18
  slug: foundryims-com-agentic-access
  summary_line: 18 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.foundryims.com/api/v1/storefront
  baseurl_source: declared
  description: The storefront API from Foundry IMS — 16 operation(s) for storefront.
  name: Foundry IMS Storefront API
  slug: foundryims-com-storefront-api
artifact_total: 14
asyncapis:
- description: ''
  name: Foundryims Com Webhooks
  slug: foundryims-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/foundryims-com/capabilities/foundryims-com-capability-edges.yml
  title: Foundry IMS Business Capability Map
  type: CapabilityMap
  url: capabilities/foundryims-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/foundryims-com/agentic-access/foundryims-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foundryims-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foundryims-com/rules/foundryims-com-rules.yml
  title: ''
  type: Spectral
  url: rules/foundryims-com-rules.yml
- group: design
  href: https://artifacts.apis.io/foundryims-com/json-ld/foundryims-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foundryims-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/foundryims-com/vocabulary/foundryims-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foundryims-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/foundryims-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foundryims-com/asyncapi/foundryims-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/foundryims-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/foundryims-com/data-model/foundryims-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foundryims-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/foundryims-com/conventions/foundryims-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/foundryims-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/foundryims-com/conventions/foundryims-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foundryims-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/foundryims-com/authentication/foundryims-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foundryims-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/foundryims-com/conformance/foundryims-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foundryims-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/foundryims-com/hosts/foundryims-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundryims-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundryims-com/vendors/foundryims-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundryims-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://foundryims.com/signup/
- group: commercial
  title: ''
  type: Pricing
  url: https://foundryims.com/guides/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.foundryims.com/changelog
- group: auth
  href: https://artifacts.apis.io/foundryims-com/security/foundryims-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundryims-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foundryims.com/
- group: docs
  title: ''
  type: Documentation
  url: https://foundryims.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://foundryims.com/docs/storefront-api/
- group: docs
  title: ''
  type: APIReference
  url: https://foundryims.com/docs/partner-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://foundryims.com/demo/
- group: operate
  title: ''
  type: Support
  url: https://foundryims.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundryims.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundryims.com/terms/
created: '2026-11-08'
description: Foundry IMS provides a unified inventory management platform for multi‑channel commerce, enabling retailers and brands to synchronize stock across suppliers and sales channels. It features intelligent SKU mapping, AI‑powered product enrichment, and real‑time stock sync, helping businesses reduce overselling and improve product data quality. The solution offers a free tier and demo options for new customers, positioning itself as a scalable tool for modern e‑commerce operations.
image: https://foundryims.com/foundry-logo.png
json_schemas:
- name: StorefrontBrandDetailDto
  property_count: 8
  slug: foundryims-com-storefront-brand-detail-dto
- name: StorefrontCategoryDetailDto
  property_count: 9
  slug: foundryims-com-storefront-category-detail-dto
- name: StorefrontCategoryNodeDto
  property_count: 11
  slug: foundryims-com-storefront-category-node-dto
- name: StorefrontNavNodeDto
  property_count: 9
  slug: foundryims-com-storefront-nav-node-dto
- name: StorefrontProductDetailDto
  property_count: 26
  slug: foundryims-com-storefront-product-detail-dto
- name: StorefrontVariantResolvedDto
  property_count: 21
  slug: foundryims-com-storefront-variant-resolved-dto
jsonld:
- class_count: 40
  name: Foundryims Com Context
  property_count: 115
  slug: foundryims-com-context
layout: provider
modified: '2026-11-08'
name: Foundry IMS
nav: Providers
network: true
overview: 'Foundry IMS publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Storefront API. Tagged areas include Company, Inventory, E-Commerce, Software-as-a-Service, and Integration.


  The Foundry IMS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Foundry IMS''s developer surface includes authentication, signup flow, pricing, changelog, documentation, API reference, getting-started guide, and 19 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Foundry IMS API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: foundryims-com-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/foundryims-com/foundryims-com-2026-12-08T210606.png
security:
- kind: authentication
  name: Foundry IMS Authentication
  slug: foundryims-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Foundry IMS Domain Security
  slug: foundryims-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: foundryims-com-browse-storefront
  slug: foundryims-com-browse-storefront
  url: https://artifacts.apis.io/foundryims-com/skills/foundryims-com-browse-storefront.md
slug: foundryims-com
tags:
- Company
- Inventory
- E-Commerce
- Software-as-a-Service
- Integration
website: https://foundryims.com/
---
