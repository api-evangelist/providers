---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.brazid.com
  baseurl_source: declared
  description: 'BrazID API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: BrazID API
  slug: brazid-com-api
artifact_total: 11
asyncapis:
- description: ''
  name: Brazid Com Webhooks
  slug: brazid-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/brazid-com/rate-limits/brazid-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brazid-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brazid-com/plans/brazid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brazid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brazid-com/rules/brazid-com-rules.yml
  title: ''
  type: Spectral
  url: rules/brazid-com-rules.yml
- group: design
  href: https://artifacts.apis.io/brazid-com/json-ld/brazid-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brazid-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/brazid-com/vocabulary/brazid-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brazid-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brazid-com/asyncapi/brazid-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/brazid-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/brazid-com/data-model/brazid-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brazid-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/brazid-com/authentication/brazid-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brazid-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/brazid-com/conformance/brazid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brazid-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/brazid-com/hosts/brazid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brazid-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/brazid-com/vendors/brazid-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brazid-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brazid.com/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brazid.com/politica-de-privacidade
- group: start
  title: ''
  type: GettingStarted
  url: https://brazid.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/brazid-com/security/brazid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brazid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brazid.com
- group: docs
  title: ''
  type: Documentation
  url: https://brazid.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://brazid.com/precos
- group: company
  title: ''
  type: About
  url: https://brazid.com/sobre-nos
coverage:
  checked: '2026-11-16'
  detail: The provider's documentation is HTML pages without a published OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://brazid.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: BrazID provides real‑time validation of Brazilian CPF (individual taxpayer registry) and CNPJ (company registry) numbers by querying official federal data sources. The service offers simple REST endpoints for single and batch lookups, returning detailed registration status, name, birthdate for individuals, and company information for businesses. It includes free tier limits, paid plans, and a sandbox for testing, with documentation in Portuguese and English. The platform emphasizes data privacy, TLS encryption, and compliance with Brazilian regulations.
image: https://brazid.com/og/og-pt.png
json_schemas:
- name: GetV1MeResponse
  property_count: 1
  slug: brazid-com-get-v1-me-response
- name: PostV1ComplianceCpfRequest
  property_count: 4
  slug: brazid-com-post-v1-compliance-cpf-request
- name: PostV1CpfLiveRequest
  property_count: 2
  slug: brazid-com-post-v1-cpf-live-request
jsonld:
- class_count: 3
  name: Brazid Com Context
  property_count: 5
  slug: brazid-com-context
layout: provider
modified: '2026-11-16'
name: BrazID
nav: Providers
network: true
overview: 'BrazID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CPF, CNPJ, Brazil, and Validation.


  The BrazID catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BrazID''s developer surface includes authentication, getting-started guide, documentation, pricing, and 15 more developer resources.'
plans:
- name: BrazID Plans Pricing
  plan_count: 5
  slug: brazid-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: BrazID Rate Limits
  slug: brazid-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: BrazID API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: brazid-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.53
  coverage:
    artifact_dirs: 18
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BrazID Authentication
  slug: brazid-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BrazID Domain Security
  slug: brazid-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brazid-com
tags:
- Company
- CPF
- CNPJ
- Brazil
- Validation
website: https://brazid.com
---
