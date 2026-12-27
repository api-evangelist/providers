---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: InvoiceBloom API provides invoicing capabilities via a developer portal.
  name: InvoiceBloom API
  slug: invoicebloom-api
- description: 'InvoiceBloom API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: InvoiceBloom API
  slug: invoicebloom-io-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/invoicebloom-io/capabilities/invoicebloom-io-capability-edges.yml
  title: InvoiceBloom Business Capability Map
  type: CapabilityMap
  url: capabilities/invoicebloom-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/invoicebloom-io/plans/invoicebloom-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicebloom-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invoicebloom-io/rules/invoicebloom-io-rules.yml
  title: ''
  type: Spectral
  url: rules/invoicebloom-io-rules.yml
- group: design
  href: https://artifacts.apis.io/invoicebloom-io/json-ld/invoicebloom-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invoicebloom-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/invoicebloom-io/vocabulary/invoicebloom-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invoicebloom-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/invoicebloom-io/data-model/invoicebloom-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invoicebloom-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/invoicebloom-io/conformance/invoicebloom-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoicebloom-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invoicebloom-io/llms/invoicebloom-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoicebloom-io-llms.txt
- group: other
  href: https://artifacts.apis.io/invoicebloom-io/hosts/invoicebloom-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invoicebloom-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invoicebloom.io/terms
- group: operate
  title: ''
  type: Support
  url: https://invoicebloom.io/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invoicebloom.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://invoicebloom.io/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://invoicebloom.io/developers
- group: company
  title: ''
  type: Blog
  url: https://invoicebloom.io/blog
- group: auth
  href: https://artifacts.apis.io/invoicebloom-io/security/invoicebloom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicebloom-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invoicebloom.io/
created: '2026-11-12'
description: InvoiceBloom provides a free, unlimited invoicing platform for freelancers and small businesses. It offers professional invoice creation, integrated payment processing with optional 0.5% fee, client management, and real‑time payment tracking. The service is fully free, with no credit‑card requirement, and aims to simplify billing so users can focus on their work.
image: https://invoicebloom.io/assets/main-014ac352.png
json_schemas:
- name: PostApiV1InvoicesRequest
  property_count: 1
  slug: invoicebloom-io-post-api-v1-invoices-request
- name: PostInvoicesRequest
  property_count: 1
  slug: invoicebloom-io-post-invoices-request
jsonld:
- class_count: 2
  name: Invoicebloom Io Context
  property_count: 1
  slug: invoicebloom-io-context
layout: provider
modified: '2026-11-12'
name: InvoiceBloom
nav: Providers
network: true
overview: 'InvoiceBloom is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, Freelancers, Small Business, Free SaaS, and Payments.


  The InvoiceBloom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InvoiceBloom''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: InvoiceBloom Plans Pricing
  plan_count: 1
  slug: invoicebloom-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: InvoiceBloom API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: invoicebloom-io-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 26.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 25.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invoicebloom-io/invoicebloom-io-2026-12-08T221119.png
security:
- kind: domain-security
  name: InvoiceBloom Domain Security
  slug: invoicebloom-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: invoicebloom-io
tags:
- Invoicing
- Freelancers
- Small Business
- Free SaaS
- Payments
website: https://invoicebloom.io/
---
