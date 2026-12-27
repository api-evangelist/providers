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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: false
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: lenius-app Agentic Access
  operation_count: 9
  slug: lenius-app-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.lenius.app
  baseurl_source: declared
  description: Butiksliste og butiksdetaljer
  name: lenius-app Butikker API
  slug: lenius-app-butikker-api
- baseURL: https://api.lenius.app
  baseurl_source: declared
  description: Aktive butikskategorier
  name: lenius-app Butikskategorier API
  slug: lenius-app-butikskategorier-api
- baseURL: https://api.lenius.app
  baseurl_source: declared
  description: Worker- og database-status
  name: lenius-app System API
  slug: lenius-app-system-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/lenius-app/agentic-access/lenius-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lenius-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lenius-app/rules/lenius-app-rules.yml
  title: ''
  type: Spectral
  url: rules/lenius-app-rules.yml
- group: design
  href: https://artifacts.apis.io/lenius-app/json-ld/lenius-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lenius-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/lenius-app/vocabulary/lenius-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lenius-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lenius-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lenius-app/data-model/lenius-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lenius-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/lenius-app/errors/lenius-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lenius-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lenius-app/conformance/lenius-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lenius-app-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-opendata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-opendata-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-open-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-open-data-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-datahub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-datahub-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-data-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-apis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-apis-security.txt
- group: auth
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenius-app-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/lenius-app/well-known/lenius-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lenius-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lenius-app/hosts/lenius-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lenius-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lenius-app/vendors/lenius-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lenius-app-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lenius.app/
- group: auth
  href: https://artifacts.apis.io/lenius-app/authentication/lenius-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lenius-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lenius-app/security/lenius-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenius-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lenius.app/
created: '2026-11-15'
description: 'lenius-app is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: City
  property_count: 4
  slug: lenius-app-city
- name: DiscoverResponse
  property_count: 5
  slug: lenius-app-discover-response
- name: StoreCategory
  property_count: 6
  slug: lenius-app-store-category
- name: Store
  property_count: 30
  slug: lenius-app-store
- name: StoreSyncRequest
  property_count: 30
  slug: lenius-app-store-sync-request
- name: StoreSyncResponse
  property_count: 3
  slug: lenius-app-store-sync-response
jsonld:
- class_count: 13
  name: Lenius App Context
  property_count: 52
  slug: lenius-app-context
layout: provider
modified: '2026-11-15'
name: lenius-app
nav: Providers
network: true
overview: 'lenius-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Butikker API, Butikskategorier API, and System API. Tagged areas include Company.


  The lenius-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  lenius-app''s developer surface includes documentation, authentication, and 23 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: lenius-app API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: lenius-app-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 27.2
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lenius-app/lenius-app-2026-12-08T224413.png
security:
- kind: authentication
  name: lenius-app Authentication
  slug: lenius-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: lenius-app Domain Security
  slug: lenius-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: lenius-app-getting_started
  url: https://artifacts.apis.io/lenius-app/skills/lenius-app-getting_started.md
slug: lenius-app
tags:
- Company
website: https://lenius.app/
---
