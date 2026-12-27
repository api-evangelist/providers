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
- description: Finago provides a REST API for accounting, payroll, invoicing and related operations as described on the developer portal.
  name: Finago REST API
  slug: finago-rest-api
- description: 'Finago API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Finago API
  slug: 24sevenoffice-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/24sevenoffice/capabilities/24sevenoffice-capability-edges.yml
  title: Finago Business Capability Map
  type: CapabilityMap
  url: capabilities/24sevenoffice-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/24sevenoffice/rules/24sevenoffice-rules.yml
  title: ''
  type: Spectral
  url: rules/24sevenoffice-rules.yml
- group: design
  href: https://artifacts.apis.io/24sevenoffice/json-ld/24sevenoffice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/24sevenoffice-context.jsonld
- group: design
  href: https://artifacts.apis.io/24sevenoffice/vocabulary/24sevenoffice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/24sevenoffice-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/24sevenoffice/data-model/24sevenoffice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/24sevenoffice-data-model.yml
- group: auth
  href: https://artifacts.apis.io/24sevenoffice/authentication/24sevenoffice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/24sevenoffice-authentication.yml
- group: design
  href: https://artifacts.apis.io/24sevenoffice/conformance/24sevenoffice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/24sevenoffice-conformance.yml
- group: other
  href: https://artifacts.apis.io/24sevenoffice/hosts/24sevenoffice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/24sevenoffice-hosts.yml
- group: other
  href: https://artifacts.apis.io/24sevenoffice/vendors/24sevenoffice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/24sevenoffice-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://finago.no/trust-center/compliance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finago.no/developer/terms-conditions?hsLang=en
- group: operate
  title: ''
  type: Support
  url: https://finago.no/sv/support/kom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finago.no/trust-center/personvern?hsLang=no
- group: start
  title: ''
  type: DeveloperPortal
  url: https://finago.no/developer/news?hsLang=en
- group: auth
  href: https://artifacts.apis.io/24sevenoffice/security/24sevenoffice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/24sevenoffice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finago.no/
coverage:
  checked: '2026-11-17'
  detail: Developer portal pages render via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://finago.no/developer/rest-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Finago provides cloud‑based accounting, payroll, time‑tracking and business management solutions for companies in Norway, Sweden and Finland. Their platform integrates bookkeeping, payroll, invoicing and project management, aiming to free users to focus on growth. Finago emphasizes a partner approach, offering scalable, secure services backed by a team of over 1,000 employees across multiple offices.
json_schemas:
- name: GetAccountbalancesResponse
  property_count: 2
  slug: 24sevenoffice-get-accountbalances-response
- name: GetCustomersResponse
  property_count: 3
  slug: 24sevenoffice-get-customers-response
- name: GetV1AccountbalancesResponse
  property_count: 2
  slug: 24sevenoffice-get-v1-accountbalances-response
jsonld:
- class_count: 3
  name: 24Sevenoffice Context
  property_count: 5
  slug: 24sevenoffice-context
layout: provider
modified: '2026-11-16'
name: Finago
nav: Providers
network: true
overview: 'Finago is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Payroll, Business Management, Norway, and Sweden.


  The Finago catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finago''s developer surface includes authentication, support, and 14 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Finago API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: 24sevenoffice-rules
scopes:
- name: Finago Scopes
  scope_count: 0
  slug: 24sevenoffice-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 18.8
      score: 33.7
      weight: 0.15
    base: 23.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    - norway
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 25.6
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
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/24sevenoffice/24sevenoffice-2026-12-08T090438.png
security:
- kind: authentication
  name: Finago Authentication
  slug: 24sevenoffice-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Finago Domain Security
  slug: 24sevenoffice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 24sevenoffice
tags:
- Accounting
- Payroll
- Business Management
- Norway
- Sweden
- Finland
website: https://finago.no/
---
