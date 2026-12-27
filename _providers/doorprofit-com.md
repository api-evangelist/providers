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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for DoorProfit providing crime and offender data.
  name: DoorProfit API
  slug: doorprofit-api
- description: 'doorprofit-com API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-05); not the provider''s own document.'
  name: doorprofit-com API
  slug: doorprofit-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/doorprofit-com/capabilities/doorprofit-com-capability-edges.yml
  title: doorprofit-com Business Capability Map
  type: CapabilityMap
  url: capabilities/doorprofit-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/doorprofit-com/plans/doorprofit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doorprofit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/doorprofit-com/rules/doorprofit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/doorprofit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/doorprofit-com/json-ld/doorprofit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doorprofit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/doorprofit-com/vocabulary/doorprofit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doorprofit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/doorprofit-com/data-model/doorprofit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doorprofit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/doorprofit-com/conventions/doorprofit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doorprofit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/doorprofit-com/authentication/doorprofit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doorprofit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/doorprofit-com/conformance/doorprofit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doorprofit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doorprofit-com/llms/doorprofit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doorprofit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/doorprofit-com/well-known/doorprofit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doorprofit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/doorprofit-com/hosts/doorprofit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doorprofit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/doorprofit-com/vendors/doorprofit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doorprofit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doorprofit.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.doorprofit.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.doorprofit.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://api.doorprofit.com/docs/
- group: start
  title: ''
  type: SignUp
  url: https://api.doorprofit.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://api.doorprofit.com/docs
- group: auth
  href: https://artifacts.apis.io/doorprofit-com/security/doorprofit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doorprofit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doorprofit.com/
coverage:
  checked: '2026-11-05'
  detail: API requires an API key obtained via signup, blocking public access to contract.
  evidence:
  - status: 200
    url: https://api.doorprofit.com/signup/
  reason: auth-required
  state: gated
created: '2026-11-05'
description: DoorProfit offers interactive crime maps and neighborhood safety scores that grade U.S. locations from A+ to F using FBI Uniform Crime Reporting and NIBRS data. The platform includes a registered‑offender search and a real‑estate deal analyzer that integrates crime scores for investors, families, renters, and property managers. It is available via web, iOS, and Android applications.
image: https://www.doorprofit.com/assets/images/doorprofit-og.png
json_schemas:
- name: GetCrimeResponse
  property_count: 8
  slug: doorprofit-com-get-crime-response
- name: GetV1CrimeResponse
  property_count: 2
  slug: doorprofit-com-get-v1-crime-response
- name: GetV1NeighborhoodResponse
  property_count: 2
  slug: doorprofit-com-get-v1-neighborhood-response
- name: GetV1OffendersResponse
  property_count: 2
  slug: doorprofit-com-get-v1-offenders-response
- name: GetV1UsageResponse
  property_count: 3
  slug: doorprofit-com-get-v1-usage-response
jsonld:
- class_count: 5
  name: Doorprofit Com Context
  property_count: 12
  slug: doorprofit-com-context
layout: provider
modified: '2026-11-05'
name: doorprofit-com
nav: Providers
network: true
overview: 'doorprofit-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Crime, Neighborhood Safety, Registered Offender Search, Mobile App, and Real Estate Investment.


  The doorprofit-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  doorprofit-com''s developer surface includes authentication, support, documentation, signup flow, getting-started guide, and 16 more developer resources.'
plans:
- name: doorprofit-com Plans Pricing
  plan_count: 4
  slug: doorprofit-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: doorprofit-com API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: doorprofit-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 34.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.87
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: doorprofit-com Authentication
  slug: doorprofit-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: doorprofit-com Domain Security
  slug: doorprofit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doorprofit-com
tags:
- Crime
- Neighborhood Safety
- Registered Offender Search
- Mobile App
- Real Estate Investment
website: https://doorprofit.com/
---
