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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mainnet-rpc.sign.global/api
  baseurl_source: declared
  description: Sign Formerly Ethsign API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Sign Formerly Ethsign API
  slug: sign-formerly-ethsign-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/sign-formerly-ethsign/rules/sign-formerly-ethsign-rules.yml
  title: ''
  type: Spectral
  url: rules/sign-formerly-ethsign-rules.yml
- group: design
  href: https://artifacts.apis.io/sign-formerly-ethsign/json-ld/sign-formerly-ethsign-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sign-formerly-ethsign-context.jsonld
- group: design
  href: https://artifacts.apis.io/sign-formerly-ethsign/vocabulary/sign-formerly-ethsign-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sign-formerly-ethsign-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sign-formerly-ethsign/data-model/sign-formerly-ethsign-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sign-formerly-ethsign-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sign-formerly-ethsign/changelog/sign-formerly-ethsign-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sign-formerly-ethsign-changelog.yml
- group: design
  href: https://artifacts.apis.io/sign-formerly-ethsign/conformance/sign-formerly-ethsign-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sign-formerly-ethsign-conformance.yml
- group: other
  href: https://artifacts.apis.io/sign-formerly-ethsign/hosts/sign-formerly-ethsign-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sign-formerly-ethsign-hosts.yml
- group: other
  href: https://artifacts.apis.io/sign-formerly-ethsign/vendors/sign-formerly-ethsign-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sign-formerly-ethsign-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sign.global/developers/quickstart/
- group: auth
  href: https://artifacts.apis.io/sign-formerly-ethsign/security/sign-formerly-ethsign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sign-formerly-ethsign-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sign.global
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sign.global
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sign.global/privacy_policy
coverage:
  checked: '2026-12-17'
  detail: Documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://docs.sign.global/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Sign (formerly Ethsign) provides a blockchain-based platform enabling sovereign digital identity, programmable money, and tokenized real‑world assets for governments and enterprises. The Sign Foundation offers APIs for digital signatures, e‑signing, and document workflow, targeting enterprise and public‑sector use cases. It emphasizes compliance, security, and integration with blockchain networks, delivering services such as Sign Protocol, SignScan, and Orange Dynasty app.
json_schemas:
- name: GetIndexAttestationsIdResponse
  property_count: 4
  slug: sign-formerly-ethsign-get-index-attestations-id-response
- name: GetIndexAttestationsResponse
  property_count: 4
  slug: sign-formerly-ethsign-get-index-attestations-response
- name: GetScanAttestationsIdResponse
  property_count: 4
  slug: sign-formerly-ethsign-get-scan-attestations-id-response
- name: GetScanAttestationsResponse
  property_count: 4
  slug: sign-formerly-ethsign-get-scan-attestations-response
- name: GetScanLatestAttestationsResponse
  property_count: 4
  slug: sign-formerly-ethsign-get-scan-latest-attestations-response
- name: PostGraphqlRequest
  property_count: 1
  slug: sign-formerly-ethsign-post-graphql-request
jsonld:
- class_count: 18
  name: Sign Formerly Ethsign Context
  property_count: 5
  slug: sign-formerly-ethsign-context
layout: provider
modified: '2026-12-17'
name: Sign Formerly Ethsign
nav: Providers
network: true
overview: 'Sign Formerly Ethsign is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Signature, and Software-as-a-Service.


  The Sign Formerly Ethsign catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sign Formerly Ethsign''s developer surface includes changelog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Sign Formerly Ethsign API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: sign-formerly-ethsign-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 22.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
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
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sign Formerly Ethsign Domain Security
  slug: sign-formerly-ethsign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sign-formerly-ethsign
tags:
- Company
- E-Signature
- Software-as-a-Service
website: https://sign.global
---
