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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: HLR Lookup Agentic Access
  operation_count: 4
  slug: hlr-lookup-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.hlrlookup.com
  baseurl_source: declared
  description: Account-level queries that do not consume credits.
  name: HLR Lookup Account API
  slug: hlr-lookup-account-api
- baseURL: https://api.hlrlookup.com
  baseurl_source: declared
  description: Live network lookups that may consume credits.
  name: HLR Lookup Lookup API
  slug: hlr-lookup-lookup-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/hlr-lookup/agentic-access/hlr-lookup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hlr-lookup-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hlr-lookup/rules/hlr-lookup-rules.yml
  title: ''
  type: Spectral
  url: rules/hlr-lookup-rules.yml
- group: design
  href: https://artifacts.apis.io/hlr-lookup/json-ld/hlr-lookup-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hlr-lookup-context.jsonld
- group: design
  href: https://artifacts.apis.io/hlr-lookup/vocabulary/hlr-lookup-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hlr-lookup-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hlr-lookup/data-model/hlr-lookup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hlr-lookup-data-model.yml
- group: design
  href: https://artifacts.apis.io/hlr-lookup/errors/hlr-lookup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hlr-lookup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hlr-lookup/conformance/hlr-lookup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hlr-lookup-conformance.yml
- group: other
  href: https://artifacts.apis.io/hlr-lookup/hosts/hlr-lookup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hlr-lookup-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hlr-lookup/security/hlr-lookup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hlr-lookup-domain-security.yml
created: '2026-11-29'
description: HLR Lookup provides real‑time global mobile number status information directly from network operators. Founded in 2005 by David Morris, the service supports telecom, finance, marketing and other industries needing reliable HLR data. It offers a web portal, API and documentation for developers to query phone number reachability, roaming, and carrier details at scale.
json_schemas:
- name: BalanceRequest
  property_count: 2
  slug: hlr-lookup-balance-request
- name: BalanceResponse
  property_count: 2
  slug: hlr-lookup-balance-response
- name: HlrResponse
  property_count: 1
  slug: hlr-lookup-hlr-response
- name: LookupRequest
  property_count: 0
  slug: hlr-lookup-lookup-request
- name: ValidateResponse
  property_count: 1
  slug: hlr-lookup-validate-response
jsonld:
- class_count: 19
  name: Hlr Lookup Context
  property_count: 44
  slug: hlr-lookup-context
layout: provider
modified: '2026-11-29'
name: HLR Lookup
nav: Providers
network: true
overview: 'HLR Lookup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Lookup API. Tagged areas include Company, Telecommunications, Phone Validation, and Data Services.


  The HLR Lookup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: HLR Lookup API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: hlr-lookup-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 20.4
      score: 6.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: HLR Lookup Domain Security
  slug: hlr-lookup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hlr-lookup
tags:
- Company
- Telecommunications
- Phone Validation
- Data Services
---
