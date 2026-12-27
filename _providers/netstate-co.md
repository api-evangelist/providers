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
    pagination_ratio: paginated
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.netstate.co
  baseurl_source: declared
  description: 'Netstate API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Netstate API
  slug: netstate-co-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/netstate-co/plans/netstate-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netstate-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netstate-co/rules/netstate-co-rules.yml
  title: ''
  type: Spectral
  url: rules/netstate-co-rules.yml
- group: design
  href: https://artifacts.apis.io/netstate-co/json-ld/netstate-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netstate-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/netstate-co/vocabulary/netstate-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netstate-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/netstate-co/data-model/netstate-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netstate-co-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://netstate.co/security
- group: design
  href: https://artifacts.apis.io/netstate-co/conformance/netstate-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netstate-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netstate-co/llms/netstate-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netstate-co-llms.txt
- group: other
  href: https://artifacts.apis.io/netstate-co/hosts/netstate-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netstate-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/netstate-co/vendors/netstate-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netstate-co-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://netstate.co/security
- group: auth
  href: https://artifacts.apis.io/netstate-co/security/netstate-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netstate-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netstate-co/security/netstate-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netstate-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netstate-co/security/netstate-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netstate-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netstate.co/
- group: docs
  title: ''
  type: Documentation
  url: https://netstate.co/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://netstate.co/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://netstate.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://netstate.co/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netstate.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netstate.co/privacy
coverage:
  checked: '2026-11-19'
  detail: The provider's API reference page lists a base URL but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://netstate.co/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Netstate provides real-time business verification and KYB data for U.S. companies, aggregating Secretary of State filings, liens, permits, court and IRS records across 128M+ entities. Their API enables AI agents and applications to search, retrieve, and enrich company profiles with compliance, risk, and financial insights, supporting use cases like onboarding, underwriting, procurement, and market research.
json_schemas:
- name: GetV1BusinessesIdFederalResponse
  property_count: 4
  slug: netstate-co-get-v1-businesses-id-federal-response
- name: GetV1BusinessesIdLicensesResponse
  property_count: 4
  slug: netstate-co-get-v1-businesses-id-licenses-response
- name: GetV1BusinessesIdLiensResponse
  property_count: 6
  slug: netstate-co-get-v1-businesses-id-liens-response
- name: GetV1BusinessesIdResponse
  property_count: 9
  slug: netstate-co-get-v1-businesses-id-response
- name: GetV1JurisdictionsResponse
  property_count: 4
  slug: netstate-co-get-v1-jurisdictions-response
- name: GetV1PeopleResponse
  property_count: 4
  slug: netstate-co-get-v1-people-response
jsonld:
- class_count: 7
  name: Netstate Co Context
  property_count: 16
  slug: netstate-co-context
layout: provider
modified: '2026-11-19'
name: Netstate
nav: Providers
network: true
overview: 'Netstate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Data, KYB, and Verification.


  The Netstate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Netstate''s developer surface includes documentation, API reference, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Netstate Plans Pricing
  plan_count: 3
  slug: netstate-co-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Netstate API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: netstate-co-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 36.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.12
  coverage:
    artifact_dirs: 17
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 38.1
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
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netstate Domain Security
  slug: netstate-co-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Netstate Vulnerability Disclosure
  slug: netstate-co-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Netstate Trust Center
  slug: netstate-co-trust-center
  summary_line: SOC 2, ISO 27001
slug: netstate-co
tags:
- Business
- Data
- KYB
- Verification
website: https://netstate.co/
---
