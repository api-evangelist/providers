---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: derived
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
  score: 13.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://pluraluat.v2.pinepg.in/api/pay/v1
  baseurl_source: declared
  description: 'Pine Labs API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Pine Labs API
  slug: pinelabs-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/pinelabs-com/rules/pinelabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pinelabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pinelabs-com/json-ld/pinelabs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pinelabs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pinelabs-com/vocabulary/pinelabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pinelabs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pinelabs-com/data-model/pinelabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pinelabs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pinelabs-com/conventions/pinelabs-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pinelabs-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinelabs-com/conventions/pinelabs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinelabs-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pinelabs-com/conformance/pinelabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinelabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinelabs-com/llms/pinelabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinelabs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pinelabs-com/hosts/pinelabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinelabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinelabs-com/vendors/pinelabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinelabs-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pinelabs.com/docs/online-payments/ai/mcp-server/setup-guide-api-execution
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pinelabs.com/
- group: auth
  href: https://artifacts.apis.io/pinelabs-com/security/pinelabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinelabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinelabs.com/
created: '2026-11-21'
description: Pine Labs is a leading fintech company providing end‑to‑end payment solutions, including POS machines, online payment gateways, and embedded finance products for merchants, banks, and consumers across India and international markets. Their platform offers APIs for transaction processing, tokenisation, payouts, and financial services integration, enabling businesses to scale and innovate in digital commerce.
json_schemas:
- name: PostApiAuthV1TokenRequest
  property_count: 3
  slug: pinelabs-com-post-api-auth-v1-token-request
- name: PostApiAuthV1TokenResponse
  property_count: 3
  slug: pinelabs-com-post-api-auth-v1-token-response
- name: PutSubscriptionsPlansPlanXyzRequest
  property_count: 1
  slug: pinelabs-com-put-subscriptions-plans-plan-xyz-request
jsonld:
- class_count: 3
  name: Pinelabs Com Context
  property_count: 7
  slug: pinelabs-com-context
layout: provider
modified: '2026-11-21'
name: Pine Labs
nav: Providers
network: true
overview: 'Pine Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Point-of-Sale, and India.


  The Pine Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pine Labs'' developer surface includes getting-started guide, documentation, and 12 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Pine Labs API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 4
  slug: pinelabs-com-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    base: 18.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.56
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 20.9
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pine Labs Domain Security
  slug: pinelabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinelabs-com
tags:
- Fintech
- Payments
- Point-of-Sale
- India
website: https://pinelabs.com/
---
