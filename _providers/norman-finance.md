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
    operation_distinctiveness: na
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Norman bookkeeping platform, documented at the developer portal.
  name: Norman API
  slug: norman-api
- baseURL: https://api.norman.finance/api/v1
  baseurl_source: declared
  description: 'Norman API as documented publicly: 96 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Norman API
  slug: norman-finance-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/norman-finance/capabilities/norman-finance-capability-edges.yml
  title: Norman Business Capability Map
  type: CapabilityMap
  url: capabilities/norman-finance-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/norman-finance/plans/norman-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/norman-finance-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/norman-finance/rules/norman-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/norman-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/norman-finance/json-ld/norman-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/norman-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/norman-finance/vocabulary/norman-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/norman-finance-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/norman-finance/data-model/norman-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/norman-finance-data-model.yml
- group: design
  href: https://artifacts.apis.io/norman-finance/conventions/norman-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/norman-finance-conventions.yml
- group: auth
  href: https://artifacts.apis.io/norman-finance/authentication/norman-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/norman-finance-authentication.yml
- group: design
  href: https://artifacts.apis.io/norman-finance/conformance/norman-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/norman-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/norman-finance/llms/norman-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/norman-finance-llms.txt
- group: other
  href: https://artifacts.apis.io/norman-finance/hosts/norman-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/norman-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/norman-finance/vendors/norman-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/norman-finance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://norman.finance/de/en/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://norman.finance/de/en/help-center
- group: operate
  title: ''
  type: Roadmap
  url: https://norman.finance/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://norman.finance/de/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://norman.finance/de/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://norman.finance/de/ru/vychety/media
- group: start
  title: ''
  type: DeveloperPortal
  url: https://norman.finance/de/en/developers
- group: company
  title: ''
  type: Blog
  url: https://norman.finance/de/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://norman.finance/de/en/solutions
- group: auth
  href: https://artifacts.apis.io/norman-finance/security/norman-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/norman-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://norman.finance/
coverage:
  checked: '2026-11-19'
  detail: Developer portal pages are HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://norman.finance/de/en/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Norman provides AI‑powered bookkeeping and accounting automation for businesses in Germany and Poland. The platform handles receipt capture, bank feed reconciliation, VAT returns, invoicing and payroll, allowing users to review and sign off on financial statements. It targets entrepreneurs, freelancers, GmbH and UG companies, offering a self‑service portal and mobile apps for iOS and Android.
image: https://norman.finance/api/og?v=2&l=en&m=DE
json_schemas:
- name: GetApiV1CompaniesGetResponse
  property_count: 4
  slug: norman-finance-get-api-v1-companies-get-response
- name: GetApiV1CompaniesPublicidRetrieveResponse
  property_count: 67
  slug: norman-finance-get-api-v1-companies-publicid-retrieve-response
jsonld:
- class_count: 2
  name: Norman Finance Context
  property_count: 71
  slug: norman-finance-context
layout: provider
modified: '2026-11-19'
name: Norman
nav: Providers
network: true
overview: 'Norman is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Bookkeeping, Accounting, Tax, Artificial Intelligence, and Invoicing.


  The Norman catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Norman''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Norman Plans Pricing
  plan_count: 5
  slug: norman-finance-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Norman API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: norman-finance-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Norman Authentication
  slug: norman-finance-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Norman Domain Security
  slug: norman-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: norman-finance
tags:
- Bookkeeping
- Accounting
- Tax
- Artificial Intelligence
- Invoicing
- Germany
- Poland
website: https://norman.finance/
---
