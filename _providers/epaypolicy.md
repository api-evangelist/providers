---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 1
apis:
- baseURL: https://api.epaypolicy.com:443/api/v1
  baseurl_source: declared
  description: 'ePayPolicy API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: ePayPolicy API
  slug: epaypolicy-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/epaypolicy/plans/epaypolicy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epaypolicy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/epaypolicy/rules/epaypolicy-rules.yml
  title: ''
  type: Spectral
  url: rules/epaypolicy-rules.yml
- group: design
  href: https://artifacts.apis.io/epaypolicy/json-ld/epaypolicy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/epaypolicy-context.jsonld
- group: design
  href: https://artifacts.apis.io/epaypolicy/vocabulary/epaypolicy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epaypolicy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/epaypolicy/data-model/epaypolicy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epaypolicy-data-model.yml
- group: design
  href: https://artifacts.apis.io/epaypolicy/conformance/epaypolicy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epaypolicy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epaypolicy/llms/epaypolicy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epaypolicy-llms.txt
- group: other
  href: https://artifacts.apis.io/epaypolicy/hosts/epaypolicy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epaypolicy-hosts.yml
- group: other
  href: https://artifacts.apis.io/epaypolicy/vendors/epaypolicy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epaypolicy-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.epaypolicy.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://epaypolicy.com/getting-started-faq/
- group: auth
  href: https://artifacts.apis.io/epaypolicy/security/epaypolicy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epaypolicy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epaypolicy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.epaypolicy.com/
- group: company
  title: ''
  type: Blog
  url: https://epaypolicy.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://epaypolicy.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epaypolicy.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epaypolicy.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://epaypolicy.com/sign-up-request/
- group: operate
  title: ''
  type: Support
  url: https://help.epaypolicy.com/
coverage:
  checked: '2026-11-15'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://docs.epaypolicy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: ePayPolicy provides a digital insurance payment solution, offering a customizable payment page, finance connect for premium financing, CheckMate to digitize paper checks, and tools for quotes, invoices, and vendor payables. Their platform integrates with top industry systems via a powerful API, enabling insurers, MGAs, brokers, and agencies to streamline payments, improve cash flow, and enhance customer experience.
image: https://epaypolicy.com/media/2020/01/ePayPolicy_Logo_2022.png
json_schemas:
- name: GetTokensIdResponse
  property_count: 3
  slug: epaypolicy-get-tokens-id-response
jsonld:
- class_count: 1
  name: Epaypolicy Context
  property_count: 3
  slug: epaypolicy-context
layout: provider
modified: '2026-11-15'
name: ePayPolicy
nav: Providers
network: true
overview: 'ePayPolicy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Payments, and Fintech.


  The ePayPolicy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ePayPolicy''s developer surface includes getting-started guide, documentation, engineering blog, pricing, signup flow, support, and 14 more developer resources.'
plans:
- name: ePayPolicy Plans Pricing
  plan_count: 2
  slug: epaypolicy-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ePayPolicy API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: epaypolicy-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 16.6
      score: 13.3
      weight: 0.15
    base: 34.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.59
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 33.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ePayPolicy Domain Security
  slug: epaypolicy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epaypolicy
tags:
- Company
- Insurance
- Payments
- Fintech
website: https://epaypolicy.com/
---
