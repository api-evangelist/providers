---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: invowerk Agentic Access
  operation_count: 7
  slug: invowerk-dev-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.invowerk.dev
  baseurl_source: declared
  description: Check your plan, your remaining requests and credits, and what your plan includes. `GET /v1/me` is always free.
  name: invowerk Account API
  slug: invowerk-dev-account-api
- baseURL: https://api.invowerk.dev
  baseurl_source: declared
  description: The Generation API from invowerk — 1 operation(s) for generation.
  name: invowerk Generation API
  slug: invowerk-dev-generation-api
- baseURL: https://api.invowerk.dev
  baseurl_source: declared
  description: The Rendering API from invowerk — 1 operation(s) for rendering.
  name: invowerk Rendering API
  slug: invowerk-dev-rendering-api
- baseURL: https://api.invowerk.dev
  baseurl_source: declared
  description: The Rules API from invowerk — 1 operation(s) for rules.
  name: invowerk Rules API
  slug: invowerk-dev-rules-api
- baseURL: https://api.invowerk.dev
  baseurl_source: declared
  description: The Transform API from invowerk — 2 operation(s) for transform.
  name: invowerk Transform API
  slug: invowerk-dev-transform-api
- baseURL: https://api.invowerk.dev
  baseurl_source: declared
  description: The Validation API from invowerk — 1 operation(s) for validation.
  name: invowerk Validation API
  slug: invowerk-dev-validation-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/invowerk-dev/capabilities/invowerk-dev-capability-edges.yml
  title: invowerk Business Capability Map
  type: CapabilityMap
  url: capabilities/invowerk-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/invowerk-dev/agentic-access/invowerk-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invowerk-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invowerk-dev/plans/invowerk-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invowerk-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invowerk-dev/rules/invowerk-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/invowerk-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/invowerk-dev/json-ld/invowerk-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invowerk-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/invowerk-dev/vocabulary/invowerk-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invowerk-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/invowerk-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/invowerk-dev/data-model/invowerk-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invowerk-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/invowerk-dev/errors/invowerk-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invowerk-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invowerk-dev/conformance/invowerk-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invowerk-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invowerk-dev/llms/invowerk-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invowerk-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/invowerk-dev/well-known/invowerk-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invowerk-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/invowerk-dev/hosts/invowerk-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invowerk-dev-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://invowerk.dev/auth/register?ref=nav-signup
- group: auth
  href: https://artifacts.apis.io/invowerk-dev/authentication/invowerk-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invowerk-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/invowerk-dev/security/invowerk-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invowerk-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invowerk.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://invowerk.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://invowerk.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invowerk.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invowerk.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://invowerk.dev/support
- group: company
  title: ''
  type: About
  url: https://invowerk.dev/about
created: '2026-11-12'
description: invowerk provides a free API to validate and convert PDF invoices into e‑invoices (ZUGFeRD, Factur‑X, XRechnung, Peppol). It offers PDF upload, email submission, and direct conversion, preserving the original layout while ensuring compliance with German and EU standards. The service runs on German servers, processes invoices in memory, and discards data after use. Developed by Michael Sann, invowerk is aimed at software manufacturers and tax consultants seeking automated invoice validation and conversion.
image: https://invowerk.dev/app-static/brand/og.png
json_schemas:
- name: ConvertResponse
  property_count: 3
  slug: invowerk-dev-convert-response
- name: GenerateRequest
  property_count: 25
  slug: invowerk-dev-generate-request
- name: MeResponse
  property_count: 5
  slug: invowerk-dev-me-response
- name: ParseResponse
  property_count: 3
  slug: invowerk-dev-parse-response
- name: RenderResponse
  property_count: 4
  slug: invowerk-dev-render-response
- name: ValidationResponse
  property_count: 15
  slug: invowerk-dev-validation-response
jsonld:
- class_count: 33
  name: Invowerk Dev Context
  property_count: 130
  slug: invowerk-dev-context
layout: provider
modified: '2026-11-12'
name: invowerk
nav: Providers
network: true
overview: 'invowerk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Generation API, Rendering API, and 3 more. Tagged areas include Invoicing, E-invoice, PDF, and Germany.


  The invowerk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  invowerk''s developer surface includes signup flow, authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: invowerk Plans Pricing
  plan_count: 4
  slug: invowerk-dev-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: invowerk API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 3
  slug: invowerk-dev-rules
score:
  band: developing
  composite: 46.4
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
    base: 46.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 27.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/invowerk-dev/invowerk-dev-2026-12-08T221132.png
security:
- kind: authentication
  name: invowerk Authentication
  slug: invowerk-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: invowerk Domain Security
  slug: invowerk-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: invowerk-dev-transform-invoice
  slug: invowerk-dev-transform-invoice
  url: https://artifacts.apis.io/invowerk-dev/skills/invowerk-dev-transform-invoice.md
slug: invowerk-dev
tags:
- Invoicing
- E-invoice
- PDF
- Germany
website: https://invowerk.dev/
---
