---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Verkanto Agentic Access
  operation_count: 7
  slug: verkanto-eu-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://verkanto.eu
  baseurl_source: declared
  description: EU VAT decisions (reverse charge, local rate, small-business exemption, outside the EU) with the invoice note in the buyer language, VAT number checks against VIES, and creation of numbered invoices w
  name: Verkanto API
  slug: verkanto-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/verkanto-eu/capabilities/verkanto-eu-capability-edges.yml
  title: Verkanto Business Capability Map
  type: CapabilityMap
  url: capabilities/verkanto-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verkanto-eu/agentic-access/verkanto-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verkanto-eu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/verkanto-eu/rate-limits/verkanto-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verkanto-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/verkanto-eu/plans/verkanto-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verkanto-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verkanto-eu/rules/verkanto-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/verkanto-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/verkanto-eu/json-ld/verkanto-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verkanto-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/verkanto-eu/vocabulary/verkanto-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verkanto-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verkanto-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verkanto-eu/data-model/verkanto-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verkanto-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/verkanto-eu/conventions/verkanto-eu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/verkanto-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/verkanto-eu/conventions/verkanto-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verkanto-eu-conventions.yml
- group: design
  href: https://artifacts.apis.io/verkanto-eu/errors/verkanto-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verkanto-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verkanto-eu/conformance/verkanto-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verkanto-eu-conformance.yml
- group: other
  href: https://artifacts.apis.io/verkanto-eu/hosts/verkanto-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verkanto-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/verkanto-eu/vendors/verkanto-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verkanto-eu-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://verkanto.eu/legal/security
- group: auth
  href: https://artifacts.apis.io/verkanto-eu/authentication/verkanto-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verkanto-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verkanto-eu/security/verkanto-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verkanto-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verkanto.eu
- group: docs
  title: ''
  type: Documentation
  url: https://verkanto.eu/welcome/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://verkanto.eu/welcome/invoice-template/developer
- group: start
  title: ''
  type: Login
  url: https://verkanto.eu/login
- group: start
  title: ''
  type: SignUp
  url: https://verkanto.eu/signup?ref=generator
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verkanto.eu/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verkanto.eu/legal/tos
- group: commercial
  title: ''
  type: Pricing
  url: https://verkanto.eu/#pricing
- group: docs
  title: ''
  type: APIReference
  url: https://verkanto.eu/welcome/api/openapi.yaml
created: '2026-11-27'
description: Verkanto is a VAT-aware invoicing app for EU freelancers that applies reverse charge on cross-border B2B, the right local rate otherwise, validates VAT numbers against VIES and produces localized PDF invoices. Its REST API returns EU VAT decisions (VAT type, rate and the legal invoice note), checks VAT numbers and creates numbered invoices with PDFs in a Verkanto account; it is available during the Pro trial and on the paid Pro plan.
image: https://verkanto.eu/welcome/logo.png
json_schemas:
- name: ApiInvoiceRequest
  property_count: 7
  slug: verkanto-eu-api-invoice-request
- name: ApiInvoiceView
  property_count: 19
  slug: verkanto-eu-api-invoice-view
- name: ValidateRequest
  property_count: 2
  slug: verkanto-eu-validate-request
- name: ValidateResponse
  property_count: 7
  slug: verkanto-eu-validate-response
- name: VatDecisionRequest
  property_count: 5
  slug: verkanto-eu-vat-decision-request
- name: VatDecisionResponse
  property_count: 12
  slug: verkanto-eu-vat-decision-response
jsonld:
- class_count: 14
  name: Verkanto Eu Context
  property_count: 58
  slug: verkanto-eu-context
layout: provider
modified: '2026-11-27'
name: Verkanto
nav: Providers
network: true
overview: 'Verkanto publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invoicing, VAT, Tax, and EU.


  The Verkanto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verkanto''s developer surface includes authentication, documentation, signup flow, pricing, API reference, and 22 more developer resources.'
plans:
- name: Verkanto Plans Pricing
  plan_count: 2
  slug: verkanto-eu-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 6
  name: Verkanto Rate Limits
  slug: verkanto-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Verkanto API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: verkanto-eu-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.16
  coverage:
    artifact_dirs: 22
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 39.0
    discoverability: 66.1
    operational_transparency: 38.1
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
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Verkanto Authentication
  slug: verkanto-eu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Verkanto Domain Security
  slug: verkanto-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-vat-invoice
  slug: verkanto-eu-create-vat-invoice
  url: https://artifacts.apis.io/verkanto-eu/skills/verkanto-eu-create-vat-invoice.md
slug: verkanto-eu
tags:
- Company
- Invoicing
- VAT
- Tax
- EU
- Freelancers
- Billing
website: https://verkanto.eu
---
