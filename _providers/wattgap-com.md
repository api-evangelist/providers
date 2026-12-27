---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WattGap Agentic Access
  operation_count: 10
  slug: wattgap-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://wattgap.com/api
  baseurl_source: declared
  description: The energy API from WattGap, for energy.
  name: WattGap Energy API
  slug: wattgap-com-energy-api
- baseURL: https://wattgap.com/api
  baseurl_source: declared
  description: The meta API from WattGap, for meta.
  name: WattGap Meta API
  slug: wattgap-com-meta-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/wattgap-com/agentic-access/wattgap-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wattgap-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wattgap-com/rules/wattgap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wattgap-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wattgap-com/json-ld/wattgap-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wattgap-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wattgap-com/vocabulary/wattgap-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wattgap-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wattgap-com/data-model/wattgap-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wattgap-com-data-model.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://wattgap.com/api-versioning
- group: design
  href: https://artifacts.apis.io/wattgap-com/lifecycle/wattgap-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wattgap-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wattgap-com/errors/wattgap-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wattgap-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wattgap-com/conformance/wattgap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wattgap-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wattgap-com/llms/wattgap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wattgap-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wattgap-com/well-known/wattgap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wattgap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wattgap-com/hosts/wattgap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wattgap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wattgap-com/vendors/wattgap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wattgap-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wattgap.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://wattgap.com/status
- group: start
  title: ''
  type: SignUp
  url: https://wattgap.com/contractor/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wattgap.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://wattgap.com/developers
- group: auth
  href: https://artifacts.apis.io/wattgap-com/authentication/wattgap-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wattgap-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wattgap-com/security/wattgap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattgap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wattgap.com/
created: '2026-11-28'
description: WattGap is a home energy intelligence platform that aggregates public utility and rebate data to reveal hidden savings for U.S. homeowners. By entering an address, users receive a personalized analysis of unclaimed rebates, optimal rate plans, and financing options within seconds, all without sign‑up or sales calls. The service stitches together eight public data sources, offering transparent, data‑backed recommendations to help reduce energy costs and improve home efficiency.
image: https://wattgap.com/brand/og-home.png
json_schemas:
- name: CitationScorecardResponse
  property_count: 3
  slug: wattgap-com-citation-scorecard-response
- name: ProfileResponse
  property_count: 2
  slug: wattgap-com-profile-response
- name: ProgramStatusResponse
  property_count: 2
  slug: wattgap-com-program-status-response
- name: RatePlansResponse
  property_count: 2
  slug: wattgap-com-rate-plans-response
- name: RebatesResponse
  property_count: 2
  slug: wattgap-com-rebates-response
- name: UtilityResponse
  property_count: 2
  slug: wattgap-com-utility-response
jsonld:
- class_count: 19
  name: Wattgap Com Context
  property_count: 52
  slug: wattgap-com-context
layout: provider
modified: '2026-11-28'
name: WattGap
nav: Providers
network: true
overview: 'WattGap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Energy API and Meta API. Tagged areas include Energy, Homes, Savings, and Rebate.


  The WattGap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WattGap''s developer surface includes signup flow, API reference, authentication, and 18 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: WattGap API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 4
  slug: wattgap-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.48
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: WattGap Authentication
  slug: wattgap-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WattGap Domain Security
  slug: wattgap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wattgap-com
tags:
- Energy
- Homes
- Savings
- Rebate
website: https://wattgap.com/
---
