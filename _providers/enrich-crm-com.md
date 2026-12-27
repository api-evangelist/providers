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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Enrich-CRM API provides enriched contact data, buying intent and firmographic details. Documentation is at the Enrich-CRM API reference page.
  name: Enrich CRM API
  slug: enrich-crm-api
- baseURL: https://gateway.enrich-crm.com
  baseurl_source: declared
  description: Enrich-CRM API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Enrich-CRM API
  slug: enrich-crm-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/enrich-crm-com/capabilities/enrich-crm-com-capability-edges.yml
  title: Enrich-CRM Business Capability Map
  type: CapabilityMap
  url: capabilities/enrich-crm-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/enrich-crm-com/plans/enrich-crm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enrich-crm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/enrich-crm-com/rules/enrich-crm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/enrich-crm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/enrich-crm-com/json-ld/enrich-crm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enrich-crm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/enrich-crm-com/vocabulary/enrich-crm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enrich-crm-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enrich-crm-com/data-model/enrich-crm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enrich-crm-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://enrich-crm.com/en/trust
- group: design
  href: https://artifacts.apis.io/enrich-crm-com/conformance/enrich-crm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enrich-crm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enrich-crm-com/llms/enrich-crm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enrich-crm-com-llms.txt
- group: other
  href: https://artifacts.apis.io/enrich-crm-com/hosts/enrich-crm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enrich-crm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/enrich-crm-com/vendors/enrich-crm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enrich-crm-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://enrich-crm.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://app.enrich-crm.com/sign-in
- group: auth
  href: https://artifacts.apis.io/enrich-crm-com/security/enrich-crm-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enrich-crm-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/enrich-crm-com/security/enrich-crm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enrich-crm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enrich-crm.com
- group: docs
  title: ''
  type: Documentation
  url: https://enrich-crm.com/en/api
- group: company
  title: ''
  type: Blog
  url: https://enrich-crm.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enrich-crm.com/privacy-policy/
created: '2026-12-08'
description: Enrich-CRM provides real‑time, GDPR‑native enrichment of CRM data, adding buying intent, job changes, and firmographic details to contacts. Their platform integrates with HubSpot, Clay, Zapier, Make, n8n and offers CSV file enrichment, helping sales and marketing teams keep records accurate and actionable.
image: https://enrich-crm.com/og-image.png
json_schemas:
- name: GetApiIngressV4ContactResponse
  property_count: 9
  slug: enrich-crm-com-get-api-ingress-v4-contact-response
- name: GetApiIngressV4FullResponse
  property_count: 4
  slug: enrich-crm-com-get-api-ingress-v4-full-response
- name: GetApiIngressV8FindemailResponse
  property_count: 4
  slug: enrich-crm-com-get-api-ingress-v8-findemail-response
- name: GetContactResponse
  property_count: 9
  slug: enrich-crm-com-get-contact-response
- name: GetTechStackResponse
  property_count: 8
  slug: enrich-crm-com-get-tech-stack-response
- name: GetWebsiteTrafficResponse
  property_count: 8
  slug: enrich-crm-com-get-website-traffic-response
jsonld:
- class_count: 14
  name: Enrich Crm Com Context
  property_count: 45
  slug: enrich-crm-com-context
layout: provider
modified: '2026-12-08'
name: Enrich-CRM
nav: Providers
network: true
overview: 'Enrich-CRM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Data Enrichment, Data, and Sales.


  The Enrich-CRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Enrich-CRM''s developer surface includes pricing, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Enrich-CRM Plans Pricing
  plan_count: 3
  slug: enrich-crm-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Enrich-CRM API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: enrich-crm-com-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 31.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 31.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enrich-CRM Domain Security
  slug: enrich-crm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Enrich-CRM Trust Center
  slug: enrich-crm-com-trust-center
  summary_line: GDPR
slug: enrich-crm-com
tags:
- Company
- CRM
- Data Enrichment
- Data
- Sales
- Marketing
website: https://enrich-crm.com
---
