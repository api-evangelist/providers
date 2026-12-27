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
    auth_clarity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Orbylon platform as described in the developer guide.
  name: Orbylon API
  slug: orbylon-api
- description: 'Orbylon API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Orbylon API
  slug: orbylon-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/orbylon-com/plans/orbylon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbylon-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orbylon-com/rules/orbylon-com-rules.yml
  title: ''
  type: Spectral
  url: rules/orbylon-com-rules.yml
- group: design
  href: https://artifacts.apis.io/orbylon-com/json-ld/orbylon-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orbylon-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/orbylon-com/vocabulary/orbylon-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbylon-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orbylon-com/data-model/orbylon-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orbylon-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/orbylon-com/conformance/orbylon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbylon-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbylon-com/llms/orbylon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbylon-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbylon-com/well-known/orbylon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbylon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbylon-com/hosts/orbylon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbylon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbylon-com/vendors/orbylon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbylon-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbylon.com/terms
- group: operate
  title: ''
  type: Support
  url: https://orbylon.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbylon.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://orbylon.com/pricing
- group: start
  title: ''
  type: Login
  url: https://orbylon.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://orbylon.com/guides/get-your-business-on-chatgpt
- group: auth
  href: https://artifacts.apis.io/orbylon-com/security/orbylon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbylon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbylon.com/
coverage:
  checked: '2026-11-20'
  detail: No machine‑readable API contract (OpenAPI/GraphQL/AsyncAPI) was found despite accessible documentation pages.
  evidence:
  - status: 200
    url: https://orbylon.com/guides/get-your-business-on-chatgpt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Orbylon helps businesses get recommended and paid by AI assistants like ChatGPT. It offers pricing transparency, proof of identity, and order fulfillment services, enabling AI platforms to trust and compensate businesses for their data and services. The platform emphasizes data privacy, clear pricing, and reliable payments, positioning itself as a bridge between AI assistants and business owners.
image: https://orbylon.com/opengraph-image?3eab808dbc1b2e0f
json_schemas:
- name: PostApiScanFullRequest
  property_count: 1
  slug: orbylon-com-post-api-scan-full-request
- name: PostApiScanFullResponse
  property_count: 1
  slug: orbylon-com-post-api-scan-full-response
jsonld:
- class_count: 2
  name: Orbylon Com Context
  property_count: 2
  slug: orbylon-com-context
layout: provider
modified: '2026-11-20'
name: Orbylon
nav: Providers
network: true
overview: 'Orbylon is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Business, Payments, Privacy, and Marketplace.


  The Orbylon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orbylon''s developer surface includes support, pricing, documentation, and 15 more developer resources.'
plans:
- name: Orbylon Plans Pricing
  plan_count: 4
  slug: orbylon-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Orbylon API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: orbylon-com-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 29.0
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
security:
- kind: domain-security
  name: Orbylon Domain Security
  slug: orbylon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbylon-com
tags:
- Artificial Intelligence
- Business
- Payments
- Privacy
- Marketplace
website: https://orbylon.com/
---
