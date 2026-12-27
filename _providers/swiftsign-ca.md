---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-native e-signature API providing envelope creation, signing, and webhook events.
  name: SwiftSign API
  slug: swiftsign-api
- baseURL: https://swiftsign.ca
  baseurl_source: declared
  description: Agent-native e-signature API. Sign up with one unauthenticated call, get a sandbox key, and send a sealed envelope in minutes. All endpoints except signup require a Bearer API key. Errors are RFC 9457
  name: SwiftSign API API
  slug: swiftsign-api-api
artifact_total: 14
asyncapis:
- description: ''
  name: Swiftsign Ca Webhooks
  slug: swiftsign-ca-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/swiftsign-ca/plans/swiftsign-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swiftsign-ca-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/rules/swiftsign-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/swiftsign-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/json-ld/swiftsign-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swiftsign-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/vocabulary/swiftsign-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swiftsign-ca-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/asyncapi/swiftsign-ca-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swiftsign-ca-webhooks.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/data-model/swiftsign-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swiftsign-ca-data-model.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/conventions/swiftsign-ca-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/swiftsign-ca-conventions.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/conventions/swiftsign-ca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swiftsign-ca-conventions.yml
- group: auth
  href: https://artifacts.apis.io/swiftsign-ca/authentication/swiftsign-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swiftsign-ca-authentication.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/errors/swiftsign-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swiftsign-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swiftsign-ca/conformance/swiftsign-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swiftsign-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swiftsign-ca/llms/swiftsign-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftsign-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/swiftsign-ca/well-known/swiftsign-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swiftsign-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/swiftsign-ca/hosts/swiftsign-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swiftsign-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/swiftsign-ca/vendors/swiftsign-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swiftsign-ca-vendors.yml
- group: build
  href: https://artifacts.apis.io/swiftsign-ca/packages/swiftsign-ca-packages.yml
  title: ''
  type: SDKs
  url: packages/swiftsign-ca-packages.yml
- group: build
  href: https://artifacts.apis.io/swiftsign-ca/packages/swiftsign-ca-packages.yml
  title: ''
  type: Packages
  url: packages/swiftsign-ca-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://swiftsign.ca/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swiftsign.ca/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swiftsign.ca/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://swiftsign.ca/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://swiftsign.ca/docs
- group: docs
  title: ''
  type: APIReference
  url: https://swiftsign.ca/reference
- group: auth
  href: https://artifacts.apis.io/swiftsign-ca/security/swiftsign-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftsign-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swiftsign.ca/
created: '2026-11-25'
description: SwiftSign provides AI‑native electronic signature services, allowing developers to send, track, and seal contracts directly from the terminal or via API. Built for ESIGN, UETA, and Canadian e‑sign laws, it offers a flat‑rate pricing model, free sandbox, and webhook events for envelope lifecycle. The platform emphasizes developer‑first tooling, open‑source MCP integration, and secure SHA‑256 sealed PDFs.
json_schemas:
- name: CreateTemplateBody
  property_count: 5
  slug: swiftsign-ca-create-template-body
- name: EnvelopeList
  property_count: 3
  slug: swiftsign-ca-envelope-list
- name: Envelope
  property_count: 8
  slug: swiftsign-ca-envelope
- name: SignupResult
  property_count: 8
  slug: swiftsign-ca-signup-result
- name: Template
  property_count: 5
  slug: swiftsign-ca-template
- name: UpgradeResult
  property_count: 0
  slug: swiftsign-ca-upgrade-result
jsonld:
- class_count: 30
  name: Swiftsign Ca Context
  property_count: 62
  slug: swiftsign-ca-context
layout: provider
modified: '2026-11-25'
name: SwiftSign
nav: Providers
network: true
overview: 'SwiftSign publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, E-Signature, Developer Tools, Open Source, and Canada.


  The SwiftSign catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SwiftSign''s developer surface includes authentication, pricing, getting-started guide, API reference, and 21 more developer resources.'
plans:
- name: SwiftSign Plans Pricing
  plan_count: 2
  slug: swiftsign-ca-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SwiftSign API Rules
  rule_count: 45
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 8
  slug: swiftsign-ca-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 37.2
    discoverability: 69.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SwiftSign Authentication
  slug: swiftsign-ca-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SwiftSign Domain Security
  slug: swiftsign-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftsign-ca
tags:
- Artificial Intelligence
- E-Signature
- Developer Tools
- Open Source
- Canada
website: https://swiftsign.ca/
---
