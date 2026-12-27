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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WageVitals Agentic Access
  operation_count: 4
  slug: wagevitals-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://wagevitals.com/datasets/v1
  baseurl_source: declared
  description: The California Cna Programs.json API from WageVitals, for california cna programs.json.
  name: WageVitals California Cna Programs.json API
  slug: wagevitals-com-california-cna-programs-json-api
- baseURL: https://wagevitals.com/datasets/v1
  baseurl_source: declared
  description: The Cna Rules.json API from WageVitals, for cna rules.json.
  name: WageVitals Cna Rules.json API
  slug: wagevitals-com-cna-rules-json-api
- baseURL: https://wagevitals.com/datasets/v1
  baseurl_source: declared
  description: The Index.json API from WageVitals, for index.json.
  name: WageVitals Index.json API
  slug: wagevitals-com-index-json-api
- baseURL: https://wagevitals.com/datasets/v1
  baseurl_source: declared
  description: The Wages API from WageVitals, for wages.
  name: WageVitals Wages API
  slug: wagevitals-com-wages-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/wagevitals-com/agentic-access/wagevitals-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wagevitals-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wagevitals-com/rules/wagevitals-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wagevitals-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wagevitals-com/json-ld/wagevitals-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wagevitals-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wagevitals-com/vocabulary/wagevitals-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wagevitals-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wagevitals-com/data-model/wagevitals-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wagevitals-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wagevitals-com/security/wagevitals-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wagevitals-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/wagevitals-com/errors/wagevitals-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wagevitals-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wagevitals-com/conformance/wagevitals-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wagevitals-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wagevitals-com/llms/wagevitals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wagevitals-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wagevitals-com/well-known/wagevitals-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wagevitals-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wagevitals-com/well-known/wagevitals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wagevitals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wagevitals-com/hosts/wagevitals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wagevitals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wagevitals-com/vendors/wagevitals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wagevitals-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://wagevitals.com/developers/
- group: auth
  href: https://artifacts.apis.io/wagevitals-com/security/wagevitals-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wagevitals-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wagevitals-com/security/wagevitals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wagevitals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wagevitals.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wagevitals.com/datasets/v1/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wagevitals.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wagevitals.com/terms/
created: '2026-12-02'
description: WageVitals provides free, open data on entry-level healthcare pay across the United States, sourced from the U.S. Bureau of Labor Statistics OEWS. The site offers salary information for six healthcare occupations in all 50 states and DC, as well as detailed CNA training rules and resources, all available via a public OpenAPI specification.
image: https://wagevitals.com/media/og/healthcare-pay-by-state-cna-rules.png
json_schemas:
- name: CaliforniaPrograms
  property_count: 6
  slug: wagevitals-com-california-programs
- name: CnaRules
  property_count: 3
  slug: wagevitals-com-cna-rules
- name: Index
  property_count: 6
  slug: wagevitals-com-index
- name: Wages
  property_count: 7
  slug: wagevitals-com-wages
jsonld:
- class_count: 7
  name: Wagevitals Com Context
  property_count: 48
  slug: wagevitals-com-context
layout: provider
modified: '2026-12-02'
name: WageVitals
nav: Providers
network: true
overview: 'WageVitals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including California Cna Programs.json API, Cna Rules.json API, Index.json API, and 1 more. Tagged areas include Healthcare, Data, Open Data, Salaries, and CNA.


  The WageVitals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WageVitals'' developer surface includes API reference, documentation, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: WageVitals API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: wagevitals-com-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 37.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 40.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: WageVitals Domain Security
  slug: wagevitals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WageVitals Vulnerability Disclosure
  slug: wagevitals-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wagevitals-com
tags:
- Healthcare
- Data
- Open Data
- Salaries
- CNA
website: https://wagevitals.com/
---
